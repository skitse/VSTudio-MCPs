"""Read-only additions for a separately staged Ableton Remote Script.

This module runs in Live's Python interpreter. Keep it stdlib only.
"""

import uuid


def extend_view(surface, original):
    result = dict(original)
    if getattr(surface, "_vstudio_song", None) is not surface._song:
        surface._vstudio_song = surface._song
        surface._vstudio_session = uuid.uuid4().hex
    result["vstudio_session"] = surface._vstudio_session
    try:
        parameter = getattr(surface._song.view, "selected_parameter", None)
        if parameter is not None:
            result["selected_parameter"] = surface._target_record(
                parameter, value=float(parameter.value)
            )
    except (AttributeError, RuntimeError, TypeError, ValueError):
        pass
    for flag in ("mute", "solo"):
        try:
            result["track_" + flag] = bool(getattr(surface._song.view.selected_track, flag))
        except (AttributeError, RuntimeError):
            pass
    app = surface.application().view
    result["focused_document_view"] = getattr(app, "focused_document_view", None)
    clip = getattr(surface._song.view, "detail_clip", None)
    if clip is None:
        result["focus_clip"] = None
        return result

    info = surface._clip_record(clip)
    result["focus_clip"] = info
    info["selection"] = None
    if not info["is_midi_clip"]:
        return result
    info.update(surface._clip_type_info(clip))
    if info.get("notes_may_not_match_ui"):
        return result
    getter = getattr(clip, "get_selected_notes_extended", None)
    if not callable(getter):
        info["selection_error"] = "get_selected_notes_extended unavailable"
        return result
    try:
        notes = getter()
        if len(notes) > 10000:
            info["selection_error"] = "Selection exceeds 10000 notes"
            return result
        info["selection"] = [surface._native_note_dict(note) for note in notes]
    except (AttributeError, RuntimeError, TypeError, ValueError) as error:
        info["selection_error"] = str(error)
    return result


def adapted(base):
    class VStudioSurface(base):
        def _cmd_get_view(self, params):
            original = super()._cmd_get_view(params)
            try:
                return extend_view(self, original)
            except (AttributeError, RuntimeError, TypeError, ValueError) as error:
                original["focus_error"] = str(error)
                return original

    return VStudioSurface
