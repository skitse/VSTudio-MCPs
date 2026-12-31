"""Small, lazy MCP connection pool. One task owns each transport's entire lifetime."""

import asyncio
from collections import OrderedDict
from contextlib import asynccontextmanager
from contextvars import ContextVar

from .config import settings


class Connection:
    def __init__(self, connect, cfg):
        self.cfg = cfg
        self.done = asyncio.Event()
        self.ready = asyncio.get_running_loop().create_future()
        self.timer = None
        self.busy = False
        self.task = asyncio.create_task(self._serve(connect))

    async def _serve(self, connect):
        # Exit the MCP client's AnyIO cancel scope on the same task that entered it.
        try:
            async with connect(self.cfg) as session:
                self.ready.set_result(session)
                await self.done.wait()
        except Exception as exc:
            if not self.ready.done():
                self.ready.set_exception(exc)
        finally:
            self.done.set()

    def disarm(self):
        if self.timer:
            self.timer.cancel()
            self.timer = None

    async def close(self):
        self.disarm()
        self.done.set()
        if not self.ready.done():
            self.task.cancel()
        await asyncio.gather(self.task, return_exceptions=True)
        if self.ready.done() and not self.ready.cancelled():
            self.ready.exception()


class ProviderPool:
    def __init__(self, capacity):
        if not 1 <= capacity <= 32:
            raise ValueError("Set provider_slots to 1..32")
        self.capacity = capacity
        self.slots = asyncio.Semaphore(capacity)
        self.connections = OrderedDict()
        self.locks = {}
        self.resources = {}
        self.registry_lock = asyncio.Lock()

    @asynccontextmanager
    async def acquire(self, name, cfg, connect):
        lock = self.locks.setdefault(name, asyncio.Lock())
        timeout = float(cfg.get("idle_seconds", 90))
        if not 0 <= timeout <= 3600:
            raise ValueError("Provider idle_seconds must be in 0..3600")
        async with lock, self.slots:
            async with self.registry_lock:
                connection = self.connections.pop(name, None)
                if connection and (connection.done.is_set() or connection.cfg != cfg):
                    await connection.close()
                    connection = None
                if not connection:
                    if len(self.connections) >= self.capacity:
                        key = next(k for k, c in self.connections.items() if not c.busy)
                        await self.connections.pop(key).close()
                    connection = Connection(connect, cfg)
                connection.disarm()
                self.connections[name] = connection
                connection.busy = True
            try:
                yield await asyncio.shield(connection.ready)
            except BaseException:
                # An edit may already have been applied. Never replay on disconnect.
                self.connections.pop(name, None)
                await connection.close()
                raise
            else:
                if timeout:
                    connection.timer = asyncio.get_running_loop().call_later(
                        timeout, connection.done.set
                    )
                else:
                    self.connections.pop(name, None)
                    await connection.close()
            finally:
                connection.busy = False

    async def close(self):
        await asyncio.gather(*(c.close() for c in self.connections.values()))
        self.connections.clear()


CURRENT = ContextVar("provider_pool", default=None)


@asynccontextmanager
async def lifespan(_server=None):
    pool = ProviderPool(int(settings().get("provider_slots", 3)))
    token = CURRENT.set(pool)
    try:
        yield pool
    finally:
        CURRENT.reset(token)
        await pool.close()


def transport(name, cfg, connect):
    pool = CURRENT.get()
    return pool.acquire(name, cfg, connect) if pool else connect(cfg)


@asynccontextmanager
async def ordered(resource):
    """Serialize all callers addressing the same project, even across MCP requests."""
    pool = CURRENT.get()
    if pool is None:
        yield
    else:
        async with pool.resources.setdefault(resource, asyncio.Lock()):
            yield
