# Which plugins can I try?

VSTudio MCPs uses [Pedalboard](https://github.com/spotify/pedalboard) for installed VST3
instruments and effects, plus Audio Units on macOS. Try `discover` even if a plugin has no
card. Inspect the exact installed name and its automatable parameter names. The native
host starts from default state. A card adds a recipe. A [helper](modules.md) can reach
additional features such as proprietary preset formats.

## Listening checks on macOS arm64

Python 3.12, Pedalboard 0.9.26. Local checks use short generated clips. Each playable
recipe below produced the indicated number of distinct, non-silent takes in one run.
This is a small compatibility sample, not an endorsement or a test of every control.

| Recipe | Local result | Reproduce |
|---|---|---|
| [Built-in delay](../src/vstudio/cards/echo.json) | 5 including dry, no external plugin | `uv run vstudio play echo` |
| [Xfer OTT VST3](../src/vstudio/cards/ott.json) | 4 including dry, depth 12/40/85%. Some rerenders differed at identical settings | `uv run vstudio play ott` |
| [Xfer OTT Audio Unit](../src/vstudio/cards/ott-au.json) | 3 including dry | `uv run vstudio play ott-au` |
| [Magical 8bit Plug 2](../src/vstudio/cards/magical-8bit.json) | 3 MIDI attacks | `uv run vstudio play magical-8bit` |
| [Serum 2 VST3](../src/vstudio/cards/serum-2.json) | 3 unison settings. Use the Serum 2 instrument member, not FX | `uv run vstudio play serum-2` |

Neutron 4 Compressor VST3 exposed controls and produced audio on a short test.
[Kickstart 2 VST3](../examples/unverified/kickstart-2.json) exposed controls but a subsequent
offline test returned silence. Ozone 11 Equalizer timed out during separate host probing.
No cause established. Please [share your results](https://github.com/skitse/vstudio-mcps/issues/new?template=plugin.yml)
with the exact version, platform, format and signal. Do not share license or preset files.

For each new card, compare a dry control when possible. Require audible output and distinct
signals. If all variants collapse or a control resets, report that before inferring a preference.
