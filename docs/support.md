# Which VST plugins and DAWs work with VSTudio MCPs?

[中文](support.zh-CN.md) · [Searchable data](support.json) · [All aliases](catalog.md) · [Upstream references](research/tool-sources.tsv) · [Contribution guide](../CONTRIBUTING.md)

Run `uv run vstudio support serum` to check one product. The first table measures sound on one Apple Silicon Mac. The following tables describe independent servers and adapters. They require separate setup.

## Installed VST3 and Audio Unit builds

A pass means the tested settings produced measurably distinct audio across two fresh passes. [Method and known limitations](compatibility.md).

| Plugin and version | Format | Result | Tested control or limitation | Reproduce |
|---|---|---|---|---|
| [Bombo](../src/vstudio/cards/bombo.json) 1.0.1 | VST3 | Distinct audio | Listen for the kick tail settling at a different pitch. | `vstudio play bombo` |
| [Dexed](../src/vstudio/cards/dexed.json) 1.1.1 | VST3 | Distinct audio | Compare high harmonics across the same FM phrase. | `vstudio play dexed` |
| [GATE-12](../src/vstudio/cards/gate-12.json) 1.3.3 | VST3 | Distinct audio | Compare the depth of rhythmic gaps as the wet signal increases. | `vstudio play gate-12` |
| [Gen VST](../src/vstudio/cards/gen-vst.json) 0.3.4 | VST3 | Distinct audio | Compare the harmonic texture of FM and SQ on identical notes. | `vstudio play gen-vst` |
| [Native Instruments Guitar Rig 6](../src/vstudio/cards/guitar-rig-6.json) 6.2.4+3 | VST3 | Distinct audio | Rack input gate at −52 / −34 / −21 dB. No amp presets loaded. | `vstudio play guitar-rig-6` |
| [REEV-R](../src/vstudio/cards/reev-r.json) 1.4.0 | VST3 | Distinct audio | Compare drum reverb tails at 44% and 100% wet. Repeats vary. | `vstudio play reev-r` |
| [Surge XT Effects](../src/vstudio/cards/surge-xt-effects.json) 1.4.2 | VST3 | Distinct audio | Listen for delayed drum hits at 47% and 100% wet with feedback disabled. | `vstudio play surge-xt-effects` |
| [TIME-12](../src/vstudio/cards/time-12.json) 1.2.3 | VST3 | Distinct audio | Compare timing changes on drums with audio triggering and free rate. | `vstudio play time-12` |
| [Xfer Records OTT](../src/vstudio/cards/ott-au.json) 1.3.7 | AU | Distinct audio | Depth 15 / 60%. AU enumeration failed in a restricted context; retested in the normal host. | `vstudio play ott-au` |
| [Xfer Records OTT](../src/vstudio/cards/ott.json) 1.3.1 | VST3 | Distinct audio | Depth 12 / 40 / 85%. Small changes between identical renders. | `vstudio play ott` |
| [Xfer Records Serum 2](../src/vstudio/cards/serum-2.json) 2.0.16 | VST3 | Distinct audio | Oscillator A unison 1 / 4 / 7. Select the Serum 2 instrument member. Allow time on cold load. | `vstudio play serum-2` |
| [YMCK Magical 8bit Plug 2](../src/vstudio/cards/magical-8bit-au.json) 1.1.0 | AU | Distinct audio | MIDI pulse width at 12.5 / 25 / 50%. | `vstudio play magical-8bit-au` |
| [YMCK Magical 8bit Plug 2](../src/vstudio/cards/magical-8bit.json) 1.1.0 | VST3 | Distinct audio | MIDI attack 0 / 18 / 65 ms. | `vstudio play magical-8bit` |
| [ZL Compressor](../src/vstudio/cards/zl-compressor.json) 0.6.1 | VST3 | Distinct audio | Compare drum transients at a fixed 6 to 1 ratio. | `vstudio play zl-compressor` |
| [ZL Equalizer 2](../src/vstudio/cards/zl-equalizer-2.json) 1.4.2 | VST3 | Distinct audio | Listen for changes in the body of the lead near 600 Hz. | `vstudio play zl-equalizer-2` |
| [ZL Splitter](../src/vstudio/cards/zl-splitter.json) 0.4.0 | VST3 | Distinct audio | Listen for low end separation at three crossover frequencies on the stereo return. | `vstudio play zl-splitter` |
| [iZotope Neutron 4](../src/vstudio/cards/neutron-4-strip.json) 4.5.0 | VST3 | Distinct audio | Full channel strip, EQ band 2 at −7 / +1.5 / +6 dB. | `vstudio play neutron-4-strip` |
| [iZotope Neutron 4 Compressor](../src/vstudio/cards/neutron-4-compressor-modern.json) 4.5.0 | VST3 | Distinct audio | Modern mode, attack 1 / 15 / 55 ms. Threshold −24 dB. Auto gain off. | `vstudio play neutron-4-compressor-modern` |
| [iZotope Neutron 4 Equalizer](../src/vstudio/cards/neutron-4-equalizer.json) 4.5.0 | VST3 | Distinct audio | Band 2 near 500 Hz, gain −8 / −3 / +4 dB. | `vstudio play neutron-4-equalizer` |
| [iZotope Neutron 4 Exciter](../src/vstudio/cards/neutron-4-exciter.json) 4.5.0 | VST3 | Distinct audio | Band 1 drive 2 / 6 / 11 on a kick and bass loop. | `vstudio play neutron-4-exciter` |
| [iZotope Neutron 4 Gate](../src/vstudio/cards/neutron-4-gate.json) 4.5.0 | VST3 | Distinct audio | Gate open threshold −38 / −24 / −16 dB on drums. | `vstudio play neutron-4-gate` |
| [iZotope Neutron 4 Sculptor](../src/vstudio/cards/neutron-4-sculptor.json) 4.5.0 | VST3 | Distinct audio | Synth Lead target, amount 12 / 46 / 84. | `vstudio play neutron-4-sculptor` |
| [iZotope Neutron 4 Transient Shaper](../src/vstudio/cards/neutron-4-transient-shaper.json) 4.5.0 | VST3 | Distinct audio | Attack −9 / −4 / +4 with −6 dB fixed output trim. | `vstudio play neutron-4-transient-shaper` |
| [iZotope RX 10 De-click](../src/vstudio/cards/rx-10-de-click.json) 10.3.0 | VST3 | Distinct audio | Sensitivity 1 / 5 / 9 on synthetic clicks. | `vstudio play rx-10-de-click` |
| [iZotope RX 10 De-clip](../src/vstudio/cards/rx-10-de-clip.json) 10.3.0 | VST3 | Distinct audio | Threshold −10 / −15 / −21 dB on synthetic clipping. | `vstudio play rx-10-de-clip` |
| [iZotope RX 10 De-crackle](../src/vstudio/cards/rx-10-de-crackle.json) 10.3.0 | VST3 | Distinct audio | Strength 1.5 / 5 / 9 on a short crackle burst. | `vstudio play rx-10-de-crackle` |
| [iZotope RX 10 De-ess](../src/vstudio/cards/rx-10-de-ess.json) 10.3.0 | VST3 | Distinct audio | 3.8 kHz cutoff, threshold −8 / −21 / −40 dB on synthetic hiss. | `vstudio play rx-10-de-ess` |
| [iZotope RX 10 De-plosive](../src/vstudio/cards/rx-10-de-plosive.json) 10.3.0 | VST3 | Distinct audio | Strength 1 / 5 / 9 at sensitivity 8 on synthetic pulses. | `vstudio play rx-10-de-plosive` |
| [iZotope RX 10 Spectral De-noise](../src/vstudio/cards/rx-10-spectral-de-noise.json) 10.3.0 | VST3 | Distinct audio | Adaptive learning, linked reduction 3 / 11 / 19 dB. | `vstudio play rx-10-spectral-de-noise` |
| [iZotope RX 10 Voice De-noise](../src/vstudio/cards/rx-10-voice-de-noise.json) 10.3.0 | VST3 | Distinct audio | Adaptive mode, reduction 3 / 10 / 18 dB on a noisy tone. | `vstudio play rx-10-voice-de-noise` |
| [iZotope VocalSynth 2](../src/vstudio/cards/vocalsynth-2.json) 2.6.1 | VST3 | Distinct audio | Vocoder on, mix 12 / 45 / 85% on a pitched synth line. | `vstudio play vocalsynth-2` |
| [js80p](../src/vstudio/cards/js80p.json) 4.1.1 | VST3 | Distinct audio | Compare the onset and sustain of Blank, Bright Organ and Chariots. | `vstudio play js80p` |
| Fire 2.1.1 | VST3 | Timed out | Parameter probe timed out after 40 s. Render worker timed out at 25 s. | — |
| Native Instruments Guitar Rig 6 6.2.4+3 | AU | Worker exited | FX member exited the worker during the rack gate check. | — |
| Nicky Romero Kickstart 1.0.9 | AU | Load failed | AU could not be loaded on this host. | — |
| Nicky Romero Kickstart 2 2.0 | AU | Worker exited | Worker exited during parameter inspection. | — |
| Nicky Romero Kickstart 2 2.0 | VST3 | Silent | Mix control exposed. The latest three processed versions were silent. | — |
| RipplerX 1.5.20 | VST3 | Inconclusive | String vs Marimba did not exceed repeat variation. | — |
| SpectrumWorx 3.0.0 | VST3 | Inconclusive | No distinct output from FFT sizes 512 and 4096 in the default rack. | — |
| Surge XT 1.4.2 | VST3 | Inconclusive | Pan and octave sweeps did not reliably exceed repeat variation. Plugins-only build. | — |
| Xfer Records Serum 1 1.334 | AU | Inconclusive | Oscillator A octave −1 / 0 / +1 with random phase set to zero. Repeat variation exceeded setting differences. | — |
| Xfer Records Serum 2 2.0.16 | AU | Inconclusive | Instrument member. High repeat variation with unison and octave sweeps. | — |
| Xfer Records Serum 2 FX 2.0.16 | AU | Inconclusive | Default rack, first FX parameter slot unconfirmed. No custom patch loaded. | — |
| Xfer Records Serum 2 FX 2.0.16 | VST3 | Inconclusive | Default rack, first FX parameter slot unconfirmed. No custom patch loaded. | — |
| Xfer Records SerumFX 1.334 | AU | Inconclusive | FX filter cutoff 240 / 950 / 4200 Hz did not give repeatably distinct outputs. | — |
| iZotope Nectar 4 Delay 4.0.1 | VST3 | Timed out | No response to the 24 s probe. | — |
| iZotope Nectar 4 Reverb 4.0.1 | VST3 | Timed out | No response to the 24 s probe. | — |
| iZotope Nectar 4 Saturation 4.0.1 | VST3 | Timed out | 18 s parameter probe timed out. | — |
| iZotope Neutron 4 Compressor 4.5.0 | VST3 | Inconclusive | Three attack values with default Punch processing produced matching audio. See the separate Modern check. | — |
| iZotope Ozone 11 Equalizer 11.0.0 | VST3 | Timed out | Timed out during the load and parameter probe. | — |
| iZotope Ozone 11 Maximizer 11.0.0 | VST3 | Timed out | 18 s parameter probe timed out. | — |
| iZotope RX 10 Breath Control 10.3.0 | VST3 | Inconclusive | Sensitivity 20 / 60 / 97 fell below the difference criterion on a noise burst. | — |
| iZotope RX 10 De-hum 10.3.0 | VST3 | Inconclusive | 50 Hz vs 60 Hz modes at Q 48 produced matching audio. | — |
| iZotope RX 10 De-reverb 10.3.0 | VST3 | Inconclusive | Reduction 2 / 9 / 17 dB fell below the difference criterion on the synthetic probe. | — |
| iZotope RX 10 Guitar De-noise 10.3.0 | VST3 | Inconclusive | Pick reduction 1 / 5 / 9 showed no difference on synthetic impulses. | — |
| iZotope RX 10 Mouth De-click 10.3.0 | VST3 | Inconclusive | Sensitivity 1 / 5 / 9 fell below the difference criterion on synthetic clicks. | — |
| reFX NEXUS 4 4.5.13 | VST3 | Inconclusive | Main filter on. Cutoff 30 / 66 / 108 produced matching audio. | — |

## What was run through the external providers?

Read the exact local result. A provider can advertise tools when its DAW is closed. ALS and FLP file reads are a separate [offline workflow](arrange.md).

Profile | Check | Observed result
---|---|---
[`ableton`](https://github.com/ahujasid/ableton-mcp) | Listed tools | MCP 1.5.0 listed tools. Live offline. Clip adapter tested on fixtures
[`ableton-plus`](https://github.com/glassdimly/ableton-mcp) | Listed tools | PR 212 advertised all 21 allowlisted reads. Selection tested with simulated Live objects
[`fl`](https://github.com/DylanCop/fl-studio-mcp) | Fixture only | Piano-roll note conversion tested on fixtures. No live connection
[`cubase`](https://github.com/johannhartmann/cubase-mcp) | Fixture only | Parts and muted-note conversion tested on fixtures. No live connection
[`muser`](https://github.com/muser-audio/muser) | WAV received | Synth audition and WAV import with muser 0.10.2
[`hph`](https://github.com/cyrillsemenov/headless-plugin-host) | WAV received | Headless Plugin Host 0.2.0 rendered OTT at 48 kHz
[`serum`](https://github.com/skitse/serum-mcp) | Data read | Factory preset search in the Serum MCP fork. Direct VST3 render tested separately
[`vital`](https://github.com/mard4/vital-mcp) | Data read | Detected LFO changes in synthetic presets on the PR 2 + 3 build. No Vital audio test
[`surge`](https://github.com/RandyNorthrup/surge-xt-mcp) | Data read | The offline cutoff query returned six entries. Live OSC effects access was blocked in isolation.
[`uhe`](https://github.com/Fannon/u-he-preset-randomizer) | Listed tools | The u-he server responded to discovery. No synth library detected in the isolated environment.
[`pazo`](https://github.com/valongo-audio/pazo) | Data read | Read the Arturia catalog selectors and parameter definitions for 20 Arturia models, Vital and Surge XT. No vendor audio test.
[`logic-pro-files`](https://github.com/rosasynthesiz/logic-pro-mcp) | Listed tools | Logic Pro inspection mode listed the schemas. Host operations were disabled.
[`bitwig-grid`](https://github.com/BANANASJIM/bitwig-agent) | Listed tools | Read-only Bitwig Agent returned help topics. No Bitwig connection.
[`fl-mac`](https://github.com/purahmanian/flstudio-mcp-mac) | Data read | Created and parsed a MIDI file with the standalone writer. The FL bridge was in mock mode.
[`maxmsp`](https://github.com/pawelknorps/maxmsp-mcp) | Listed tools | Max tools listed. OSC initialization blocked by offline isolation. No patch edited.
[`rpr-daemon`](https://github.com/wretcher207/reaper-daemon) | Listed tools | REAPER Daemon listed its JSON-RPC tools. No live Lua session.
[`reaper-files`](https://github.com/dschuler36/reaper-mcp-server) | Data read | Parsed a generated 128 BPM RPP with the expected track name. No running REAPER required.
[`sonare`](https://github.com/libraz/libsonare-mcp) | Data read | Measured loudness on a 440 Hz signal and on a WAV from MIDI Composer.
[`lmms-arrange`](https://github.com/SarutobiSasuke8/lmms-mcp) | Data read | Read the drum kit and composer profile catalogs. No LMMS host render.
[`midi-composer`](https://github.com/voho/midi-composer-mcp) | WAV received | Resolved an F minor chord, wrote MIDI and rendered WAV. Also rendered another provider’s MIDI.
[`strudel`](https://github.com/takeachangs/strudel-mcp) | Data read | Returned the F minor scale. This build also prints a startup banner on stdio.
[`vse`](https://github.com/mcp-tool-shop-org/vocal-synth-engine) | WAV received | Rendered a synthetic note with the default preset. Decoded the 48 kHz mono WAV from JSON.
[`audio-dsp`](https://github.com/mshark1/audio-mcp) | Data read | Reported the sample rate and duration of a generated WAV.
[`rx-stats`](https://github.com/elarmuzik1993/Audio-Analyser-MCP) | Data read | Read waveform statistics and stereo data from a test WAV. Mono width requests correctly failed.
[`fluidsynth`](https://github.com/userchang/fluidsynth-mcp) | Data read | General MIDI search returned eight piano programs. Native SoundFont rendering untested.
[`musicxml`](https://github.com/Proxy-alt/musicxml-mcp) | Data read | Queried keyboard instruments and pitch ranges. No notation app required.
[`xml-transpose`](https://github.com/CyrilGhanem/musicxml-transposer-mcp) | Data read | Read a locally generated MusicXML score, its title and part count.
[`guitar-pro`](https://github.com/wegitor/guitar-pro-mcp) | Data read | Created an in-memory Guitar Pro song, then read the title and track list.
[`pazo-vital`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 96 control definitions for Vital. No plugin loaded.
[`pazo-surge`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 86 control definitions for Surge XT. No plugin loaded.
[`arturia-mini-v4`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 29 control definitions for Mini V4. No plugin loaded.
[`arturia-jun-6-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 27 control definitions for Jun-6 V. No plugin loaded.
[`arturia-prophet-5-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 33 control definitions for Prophet-5 V. No plugin loaded.
[`arturia-jup-8-v4`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 32 control definitions for Jup-8 V4. No plugin loaded.
[`arturia-op-xa-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 28 control definitions for OP-Xa V. No plugin loaded.
[`arturia-cs-80-v4`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 45 control definitions for CS-80 V4. No plugin loaded.
[`arturia-korg-ms-20-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 28 control definitions for KORG MS-20 V. No plugin loaded.
[`arturia-acid-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 23 control definitions for Acid V. No plugin loaded.
[`arturia-sem-v3`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 35 control definitions for SEM V3. No plugin loaded.
[`arturia-minifreak-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 26 control definitions for MiniFreak V. No plugin loaded.
[`arturia-solina-v2`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 40 control definitions for Solina V2. No plugin loaded.
[`arturia-minibrute-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 43 control definitions for MiniBrute V. No plugin loaded.
[`arturia-memory-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 52 control definitions for Memory V. No plugin loaded.
[`arturia-synthx-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 41 control definitions for Synthx V. No plugin loaded.
[`arturia-jup-8000-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 65 control definitions for Jup-8000 V. No plugin loaded.
[`arturia-sq80-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 50 control definitions for SQ80 V. No plugin loaded.
[`arturia-prophet-vs-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 43 control definitions for Prophet-VS V. No plugin loaded.
[`arturia-cz-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 46 control definitions for CZ V. No plugin loaded.
[`arturia-dx7-v`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 44 control definitions for DX7 V. No plugin loaded.
[`arturia-matrix-12-v2`](https://github.com/valongo-audio/pazo) | Data read | Pazo returned 39 control definitions for Matrix-12 V2. No plugin loaded.
[`surge-docs`](https://github.com/rithulkamesh/surgext-mcp) | Data read | Four tools listed. Read Classic oscillator and Filter Cutoff sections from the bundled manual index.

[Provider versions](modules.md) · [Ableton and Vital PR tests](upstream.md) · [DAW adapter setup](daws.md)

## Where can I connect a DAW, synth, effect or specialist MCP?

268 profiles use 240 backend IDs. 247 profiles have 881 named mappings in total. The other 21 are discovery templates. Multiple rows can share one backend or one repository. A mapping gives you a tool name to check on your installation. It grants no permissions.

Follow a product link for the upstream project. Use `uv run vstudio config ID` to print a template, review your local executable and allowlist, then use `uv run vstudio probe ID`. Click a family below or search within this page.

[VST3, Audio Unit and CLAP hosts (20)](#family-host) · [Synths, instruments and presets (70)](#family-synth) · [Effects, EQ and guitar tones (7)](#family-fx) · [DAWs, editors and project bridges (86)](#family-daw) · [Audio analysis and stems (15)](#family-analysis) · [Vocals, tuning and voice synthesizers (18)](#family-vocal) · [MIDI, hardware and parts (39)](#family-midi) · [Sample management (5)](#family-samples) · [Plugin development, search and audio routing (4)](#family-tools) · [DJ sets (4)](#family-dj)

<a id="family-host"></a>

### VST3, Audio Unit and CLAP hosts

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[AgentAudio VST3](https://github.com/joshuapointer/vst3-mcp) | `vst3` | Discovery only | —
[Artists in DSP Amorph Instrument, FX and MIDI](https://github.com/Artists-in-DSP/amorph-for-agents) | `amorph` | Name mapped | `@status`, `@measure`
[AudioPlugInMCP](https://github.com/Vybecode-LTD/AudioPlugInMCP) | `audioplugin` | Name mapped | `@render`, `@plugins`, `@compare`
[Carla](https://github.com/agrathwohl/carla-mcp-server) | `carla` | Name mapped | `@plugins`, `@inspect`
[DAW Agent MCP plugin shell for Logic Pro](https://github.com/Jest-Test-Team/DAW-Plugin-MCP) | `daw-agent` | Discovery only | —
[Headless Plugin Host](https://github.com/cyrillsemenov/headless-plugin-host) | `hph` | WAV received | `@render`, `@inspect`, `@plugins`, `@sweep`
[Kabelsalat live audio and MIDI wiring](https://github.com/ssalentin/kabelsalat) | `kabelsalat` | Name mapped | `@listen`
[midiflow pro • MIDI to VST3 and AU on Mac](https://www.midiflow.pro/) | `midiflow` | Discovery only | —
[muser](https://github.com/muser-audio/muser) | `muser` | WAV received | `@render`, `@instruments`, `@effects`, `@params`, `@inspect`
[PluginBridge wrapper (check instance port)](https://github.com/MadeByAdi/pluginbridge) | `pluginbridge` | Name mapped | `@plugins`, `@instances`, `@search`, `@params`, `@measure`
[PlugProbe](https://github.com/lucianodato/plugprobe) | `plugprobe` | Name mapped | `@inspect`, `@render`
[PlugShell](https://github.com/enkerewpo/plugshell) | `plugshell` | Name mapped | `@inspect`, `@params`, `@render`
[PowerWave macOS vocal chain and mixer](https://github.com/kitze/powerwave) | `powerwave` | Discovery only | —
[Rackwright offline VST3 effects (paid, Windows)](https://tavlas.xyz/rackwright) | `rackwright` | Name mapped | `@status`, `@plugins`, `@params`, `@measure`, `@compare`, `@render`
[Sidechain VST3 AU](https://github.com/blackwell-systems/mcp-vst-sidechain) | `sidechain` | Name mapped | `@measure`, `@tune`
[Simply Nexus VST3 CLAP](https://github.com/simply-audio/nexus) | `nexus` | Name mapped | `@render`, `@plugins`, `@params`
[SnappySnap snapshots and hosted plugin control](https://electricsmudge.com/mcp-guide) | `snappysnap` | Name mapped | `@inspect`, `@snapshots`
[Soniq Max for Live VST wrapper](https://github.com/enkerewpo/soniq) | `soniq` | Name mapped | `@inspect`, `@params`
[VST View native plugin editors](https://github.com/TLBtianhu/vst-view) | `vst-view` | Name mapped | `@plugins`, `@effects`, `@render`
[VST3 parameter snapshots](https://github.com/zapadiot/vstXpresets-mcp) | `vst-presets` | Name mapped | `@params`

<a id="family-synth"></a>

### Synths, instruments and presets

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[Acid Circuit standalone app only (requires MCP 2026-07-28)](https://github.com/Shuichi346/Techno-music-plugins) | `acid-circuit` | Discovery only | —
[Arturia Acid V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-acid-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia CS-80 V4 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-cs-80-v4` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia CZ V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-cz-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia DX7 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-dx7-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia Jun-6 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-jun-6-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia Jup-8 V4 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-jup-8-v4` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia Jup-8000 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-jup-8000-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia KORG MS-20 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-korg-ms-20-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia Matrix-12 V2 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-matrix-12-v2` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia Memory V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-memory-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia Mini V4 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-mini-v4` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia MiniBrute V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-minibrute-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia MiniFreak V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-minifreak-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia OP-Xa V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-op-xa-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia Prophet-5 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-prophet-5-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia Prophet-VS V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-prophet-vs-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia SEM V3 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-sem-v3` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia Solina V2 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-solina-v2` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia SQ80 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-sq80-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Arturia Synthx V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-synthx-v` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@export`
[Bespoke Synth patch and plugin inspection](https://github.com/adamribaudo/bespoke-mcp) | `bespoke` | Name mapped | `@status`, `@inspect`, `@devices`, `@plugins`, `@params`
[CanWeSynth instrument files](https://github.com/Zacxxx/canwesynth) | `canwesynth` | Name mapped | `@instruments`, `@inspect`, `@check`
[Cardinal modular via OSC](https://github.com/akx/cardinal-mcp) | `cardinal-osc` | Name mapped | `@catalog`, `@devices`, `@inputs`, `@outputs`
[Cardinal VCV Rack](https://github.com/minimaltek/cardinal-mcp-server) | `cardinal` | Name mapped | `@inspect`
[ErraSynth](https://github.com/Erraticer/errasynth) | `erra` | Name mapped | `@instruments`
[FluidSynth MCP • General MIDI and SF2 presets](https://github.com/userchang/fluidsynth-mcp) | `fluidsynth` | Data read | `@instruments`, `@banks`, `@presets`, `@midi`, `@render`
[Image-Line Toxic Biohazard in FL Studio](https://github.com/BetterInc/mcp-bridge-toxic-biohazard) | `fl-toxic` → `betterfl` | Name mapped | `@presets`, `@inspect`
[KoniSynth VST3 and CLAP](https://github.com/k0n1m4k1/KoniSynth) | `konisynth` | Name mapped | `@instances`, `@params`, `@presets`, `@status`
[MAP Audio PAM](https://map.audio/developers) | `pam` | Discovery only | —
[Max/MSP and Max for Live • patchers and DSP](https://github.com/pawelknorps/maxmsp-mcp) | `maxmsp` | Listed tools | `@catalog`, `@patchers`, `@status`, `@dsp`, `@inspect`, `@connections`
[Max/MSP/Jitter • project objects and documentation](https://github.com/tiianhk/MaxMSP-MCP-Server) | `max-jitter` | Name mapped | `@objects`, `@inspect`, `@devices`, `@selection`
[MCP Synth Controller for JUCE and OSC](https://github.com/TYLERSFOSTER/MCPSynthController) | `juce-osc` | Discovery only | —
[McpSynth VST3 and CLAP](https://github.com/MomoPewpew/McpSynth) | `mcpsynth` | Name mapped | `@presets`, `@validate`, `@render`, `@match`
[MidiMCP • Serum 2 and FL Studio](https://github.com/vladvrx/MidiMCP) | `midimcp` | Name mapped | `@inspect`, `@notes`, `@compare`
[Native Instruments Kontakt • KSP and Komplete Script diagnostics](https://github.com/NativeInstruments/claude) | `kontakt-dev` | Name mapped | `@instrument`, `@tool`
[Native Instruments Playbox in FL Studio](https://github.com/BetterInc/mcp-bridge-playbox) | `fl-playbox` → `betterfl` | Name mapped | `@search`, `@chords`, `@inspect`
[Noryn synth and drum kits](https://github.com/stevenmcsorley/noryn) | `noryn` | Name mapped | `@drums`, `@studio`
[Pazo • Arturia catalog (including Pigments), Vital, Surge XT, Trado, Reza and Casal](https://github.com/valongo-audio/pazo) | `pazo` | Data read | `@catalog`, `@instruments`, `@presets`, `@params`, `@inspect`, `@compare`, `@midi`
[Planetary air VST3 • Windows companion](https://air.planetary.music/manual) | `air` | Name mapped | `@instances`
[Presetwright Serum 1 (paid, Windows)](https://tavlas.xyz/serum-1) | `pw-serum-1` | Name mapped | `@status`, `@params`, `@inspect`, `@search`, `@tables`, `@render`
[Presetwright Serum 2 (paid, Windows)](https://tavlas.xyz/) | `pw-serum-2` | Name mapped | `@status`, `@params`, `@inspect`, `@search`, `@tables`, `@render`
[Presetwright Vital (paid, Windows)](https://tavlas.xyz/vital) | `pw-vital` | Name mapped | `@status`, `@params`, `@inspect`, `@search`, `@compare`, `@render`
[Serum 2](https://github.com/skitse/serum-mcp) | `serum` | Data read | `@render`, `@search`, `@inspect`
[Serum 2 editor](https://github.com/Celian-mrc/serum-mcp) | `serum-core` | Name mapped | `@search`, `@inspect`
[Shadow SoundFont Renderer • requires FluidSynth and a GeneralUser bank](https://github.com/shadowroommusic/soundfont-renderer) | `sf-render` | Name mapped | `@instruments`, `@notes`, `@render`
[SilverWave live coding and patterns](https://github.com/jxoesneon/silverwave) | `silverwave` | Name mapped | `@check`, `@inspect`
[Smelter VST3 and CLAP](https://github.com/smeltersynth/smelter) | `smelter` | Discovery only | —
[Sonic Pi via OSC](https://github.com/abhishekjairath/sonic-pi-mcp) | `sonic-pi` | Name mapped | `@note`
[Soundbed ambient synthesis](https://github.com/shimco/soundbed) | `soundbed` | Name mapped | `@presets`, `@inspect`, `@render`
[Space Dust Synthesizer](https://github.com/jwang47/Space_Dust_Synthesizer_MCP) | `space-dust` | Name mapped | `@params`, `@presets`, `@inspect`, `@current`
[Spectrasonics Omnisphere 2 in FL Studio](https://github.com/BetterInc/mcp-bridge-omnisphere) | `fl-omnisphere` → `betterfl` | Name mapped | `@search`, `@params`, `@inspect`
[Strudel • patterns, chords, scales and voicings](https://github.com/takeachangs/strudel-mcp) | `strudel` | Data read | `@pattern`, `@explain`, `@scales`, `@scale`, `@chord`, `@sounds`
[SuperCollider • Claude Collider live session](https://github.com/jeremyruppel/claude-collider) | `sc-collider` | Name mapped | `@status`, `@effects`, `@midi`
[Surge XT headless render and VST presets](https://github.com/redsquidleader/surge-xt-mcp) | `surge-print` | Name mapped | `@params`, `@inspect`, `@info`, `@cc`, `@render`, `@chord`
[Surge XT • manual search and parameter documentation](https://github.com/rithulkamesh/surgext-mcp) | `surge-docs` | Data read | `@search`, `@section`, `@sections`, `@params`
[Surge XT • OSC, effects and offline parameter catalog](https://github.com/RandyNorthrup/surge-xt-mcp) | `surge` | Data read | `@inspect`, `@presets`, `@params`, `@effects`, `@catalog`, `@render`
[Surge XT • Pazo patch files](https://github.com/valongo-audio/pazo) | `pazo-surge` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@presets`, `@tables`
[SynthLab modular patches](https://github.com/j0KZ/synthlab-mcp-server) | `synthlab` | Name mapped | `@inspect`, `@catalog`
[TidalCycles and Strudel • live pattern state and sample banks](https://github.com/Benedict/tidal-cycles-mcp-server) | `tidal` | Name mapped | `@status`, `@samples`, `@state`, `@history`, `@strudel`
[u-he Diva, Repro, Bazille and Zebra preset libraries](https://github.com/Fannon/u-he-preset-randomizer) | `uhe` | Listed tools | `@instruments`, `@presets`, `@search`, `@inspect`
[Valis virtual analog editor](https://github.com/danja/valis) | `valis` | Discovery only | —
[VCV Rack 2 live](https://github.com/kevleyski/vcv-rack-plugin-mcp-server) | `vcv-live` | Discovery only | —
[VCV Rack 2 patch cards](https://github.com/sandraschi/vcv-rack-mcp) | `vcv` | Name mapped | `@inspect`, `@catalog`
[VCV Rack MCP live models and patches](https://github.com/ColonelKernel/vcv-rack-mcp) | `vcv-models` | Name mapped | `@instances`, `@status`, `@catalog`, `@inspect`
[Vital](https://github.com/mard4/vital-mcp) | `vital` | Data read | `@render`, `@presets`, `@inspect`, `@params`, `@compare`
[Vital source build and patch search](https://github.com/romanbelaire/vital-synth-harness) | `vital-harness` | Name mapped | `@inspect`, `@params`, `@render`, `@search`
[Vital • Pazo preset files](https://github.com/valongo-audio/pazo) | `pazo-vital` → `pazo` | Data read | `@params`, `@inspect`, `@create`, `@presets`
[Xfer Serum 2 in FL Studio](https://github.com/BetterInc/mcp-bridge-serum2) | `fl-serum` → `betterfl` | Name mapped | `@params`, `@presets`, `@inspect`, `@recipes`
[Zederia wavetable synth](https://github.com/LesToqz/zederia) | `zederia` | Discovery only | —

<a id="family-fx"></a>

### Effects, EQ and guitar tones

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[Chroma Audio catalog](https://github.com/haidood/chroma-audio-mcp) | `chroma` | Name mapped | `@search`, `@inspect`
[CLEARING EQ for Logic Pro AU](https://github.com/robcawley/clearing) | `clearing` | Name mapped | `@tracks`, `@roles`, `@suggestions`
[FabFilter Micro, One, Pro-C 2, Pro-DS, Pro-G, Pro-L 2, Pro-MB, Pro-Q 3/4, Pro-R / Pro-R 2, Saturn 2, Simplon, Timeless 3, Twin 2/3 and Volcano 3 in FL Studio](https://github.com/BetterInc/mcp-bridge-fabfilter2) | `fl-fabfilter` → `betterfl` | Name mapped | `@plugins`, `@params`, `@presets`, `@inspect`, `@set`
[MAP Audio MFX](https://map.audio/developers) | `mfx` | Discovery only | —
[Pedaleira guitar tones](https://github.com/TheIcarusWings/pedaleira) | `pedaleira` | Name mapped | `@catalog`, `@render`
[Soundcraft • offline audio processing and file conversion](https://github.com/jhonsu01/soundcraft-mcp-server) | `soundcraft` | Name mapped | `@status`, `@info`, `@catalog`, `@process`, `@convert`
[SuperDuper DSP](https://github.com/fortunto2/superduper-dsp) | `superduper` | Name mapped | `@tracks`, `@spectrum`, `@params`

<a id="family-daw"></a>

### DAWs, editors and project bridges

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[Ableton Agent • Live set snapshots](https://github.com/ju5tinz/ableton-mcp-server) | `ableton-agent` | Name mapped | `@song`
[Ableton Live](https://github.com/ahujasid/ableton-mcp) | `ableton` | Listed tools | `@song`, `@tracks`, `@notes`, `@params`, `@arrangement`, `@version`
[Ableton Live + Vital](https://github.com/ok2ju/ableton-mcp) | `live-vital` | Name mapped | `@song`, `@notes`, `@params`, `@samples`
[Ableton Live Cavi](https://github.com/cavi-ai/ableton-mcp) | `cavi` | Name mapped | `@song`, `@overview`
[Ableton Live Ear](https://github.com/buntec/live-mcp) | `live-ear` | Name mapped | `@song`, `@notes`, `@params`, `@measure`
[Ableton Live Extended](https://github.com/staminna/ableton-mcp-extended) | `live-extended` | Name mapped | `@tracks`, `@mixer`, `@version`
[Ableton Live Extension](https://github.com/ulm0/ableton-live-mcp) | `live-extension` | Name mapped | `@tracks`, `@render`
[Ableton Live Max for Live Producer Pal](https://github.com/adamjmurray/producer-pal) | `producer-pal` | Discovery only | —
[Ableton Live notation and A/B](https://github.com/wstierhout/ableton-live-mcp) | `live-notation` | Name mapped | `@notes`, `@compare`, `@measure`
[Ableton Live project and workflow checks](https://github.com/jterratsdev/ableton-live-mcp) | `live-jt` | Name mapped | `@status`, `@song`, `@risk`, `@plans`
[Ableton Live selection and envelopes (PR 212)](https://github.com/glassdimly/ableton-mcp) | `ableton-plus` | Listed tools | `@song`, `@status`, `@tracks`, `@focus`, `@clip`, `@notes`, `@params`, `@envelope`, `@warp`, `@sidechain`, `@devices`, `@automation`, `@mixer`, `@meters`, `@path`, `@undo_state`, `@grooves`, `@takes`, `@rack`, `@settings`, `@scenes`
[Ableton Mind](https://github.com/Pantani/ableton-mind) | `live-mind` | Name mapped | `@song`, `@compare`
[Ableton Studio](https://github.com/cedrati/ableton-studio-mcp) | `live-studio` | Name mapped | `@song`, `@snapshot`, `@tracks`
[Ardour](https://github.com/raibid-entertainment/ardour-mcp) | `ardour` | Discovery only | —
[Audacity 4](https://github.com/xDarkzx/Audacity4-MCP) | `audacity` | Name mapped | `@presets`
[Audacity • analysis and mastering workflows](https://github.com/xDarkzx/Audacity-MCP) | `audacity-workflow` | Name mapped | `@measure`, `@status`, `@master`
[AURA headless DAW](https://github.com/knobo/aura-daw) | `aura` | Name mapped | `@song`, `@meters`, `@status`
[Avid Pro Tools](https://github.com/BlueElevatorProductions/protools-mcp) | `pro-tools` | Name mapped | `@song`, `@tracks`, `@markers`, `@clips`
[BandLab cloud](https://github.com/BerkantACUN/bandlab-mcp) | `bandlab` | Name mapped | `@mixer`
[Batuta for Ableton Live • transport, macros and metering](https://github.com/paulpwo/batuta-mcp) | `batuta` | Name mapped | `@status`, `@song`, `@transport`, `@macros`
[BetterFL MCP Bridge + plugin extensions](https://github.com/BetterInc/mcp-bridge-serum2) | `betterfl` | Name mapped | `@extensions`
[Bitwig Agent • The Grid and arrangement (read only)](https://github.com/BANANASJIM/bitwig-agent) | `bitwig-grid` | Listed tools | `@status`, `@tracks`, `@grid`
[Bitwig Studio 6](https://github.com/LogicCuteGuy/bitwig-mcp) | `bitwig` | Name mapped | `@song`, `@catalog`
[Bitwig Studio 6 agent bridge](https://github.com/zkyron-de/agent-bridge-for-bitwig) | `bitwig-agent` | Name mapped | `@status`, `@notes`, `@search`
[Bitwig Studio • batch device automation and clip notes](https://github.com/maxdahl/bitwig-mcp) | `bitwig-batch` | Name mapped | `@song`, `@tracks`, `@devices`, `@params`, `@notes`, `@set`
[Cakewalk Next](https://github.com/x7-u/cakewalk-next-mcp) | `cakewalk` | Name mapped | `@projects`, `@song`, `@ports`
[Cubase 16 Project Plug-in](https://github.com/johannhartmann/cubase-mcp) | `cubase` | Fixture only | `@song`, `@tracks`, `@notes`, `@params`, `@chords`, `@devices`, `@plugins`
[Cubase and Live MIDI Remote](https://github.com/yokadeeds-dev/yoka-cubase-mcp) | `cubase-mcu` | Name mapped | `@song`, `@tracks`, `@plugins`
[Cubase Complete MCP • Cubase 15 on Windows](https://github.com/muhwagwa0112/cubase-complete-mcp) | `cubase-complete` | Name mapped | `@status`, `@search`, `@plugin`, `@project`, `@mixer`
[Cubase Pro 15](https://github.com/XDSK-Phase/cubase-mcp) | `cubase-15` | Name mapped | `@song`, `@arrangement`, `@search`
[Dada Vibe Connector (commercial native companion)](https://github.com/dadavibe/dada-vibe-connector) | `dada-vibe` | Discovery only | —
[DaVinci Resolve timeline](https://github.com/au-yong/davinci-resolve-mcp) | `resolve` | Name mapped | `@status`, `@projects`, `@tracks`, `@timeline`
[FaderRelay for Logic Pro • transport and tempo](https://github.com/thehamsti/faderrelay) | `faderrelay` | Name mapped | `@transport`, `@tempo`
[Fender Studio Pro](https://github.com/dev-universe/fender-studio-pro-mcp) | `fender` | Name mapped | `@song`, `@tracks`, `@catalog`
[FL Native Bridge • version-specific capabilities](https://github.com/Tayhirro/fl-native-bridge) | `fl-native` | Name mapped | `@status`
[FL Studio Community • mixer snapshots and instrument score rendering on Windows](https://github.com/justConf1ict/fl-studio-mcp-community) | `fl-community` | Name mapped | `@status`, `@song`, `@mixer`, `@meters`, `@compare`, `@instruments`, `@render`
[FL Studio controller and audio](https://github.com/Rtur2003/FL-MCP) | `fl-mcp` | Name mapped | `@status`, `@catalog`, `@audio`
[FL Studio FLP offline + live](https://github.com/dawhubapp/flstudio-mcp) | `fl-files` | Name mapped | `@offline`, `@live`
[FL Studio live](https://github.com/DylanCop/fl-studio-mcp) | `fl` | Fixture only | `@song`, `@tracks`, `@mixer`, `@plugins`, `@params`, `@notes`, `@channels`, `@patterns`
[FL Studio macOS • standalone MIDI writer and CoreMIDI bridge](https://github.com/purahmanian/flstudio-mcp-mac) | `fl-mac` | Data read | `@status`, `@tracks`, `@channels`, `@midi`
[FL Studio mix diagnostics](https://github.com/rosasynthesiz/flstudio-mcp) | `fl-mix` | Name mapped | `@tempo`, `@song`, `@mixer`
[FL Studio PostFader • configure its MIDI endpoint](https://github.com/synopsys0/postfader-fl-studio-mcp) | `postfader` | Name mapped | `@status`, `@song`, `@tracks`, `@plugins`, `@params`, `@notes`
[FL Studio • Karl Andres MIDI and mixer bridge](https://github.com/karl-andres/fl-studio-mcp) | `fl-andres` | Name mapped | `@status`, `@transport`, `@mixer`, `@params`
[FL Studio • Zierax plugin parameters and patterns](https://github.com/Zierax/fl-studio-mcp) | `fl-zierax` | Name mapped | `@status`, `@mixer`, `@plugins`, `@params`, `@tempo`
[Gabriel Worm Ableton MCP Server for Windows](https://github.com/ntworm/ableton-mcp-server) | `live-worm` | Name mapped | `@song`, `@tracks`, `@devices`, `@params`, `@notes`
[GarageBand macOS](https://github.com/garageband-mcp/garageband-mcp) | `garageband` | Name mapped | `@projects`, `@inspect`
[LiveBridge for Ableton Live](https://github.com/valentijnh/livebridge-ableton-mcp) | `livebridge` | Name mapped | `@status`, `@catalog`, `@params`, `@presets`
[LivePilot • Ableton Live racks and audio capture](https://github.com/dreamrec/LivePilot) | `livepilot` | Name mapped | `@rack`, `@measure`, `@capture`
[LiveWire for Ableton Live • Max for Live measurement](https://github.com/pnomolos/live-wire) | `live-wire` | Name mapped | `@measure`
[LMMS](https://github.com/ZipseLu/lmms-mcp) | `lmms` | Name mapped | `@song`, `@tracks`, `@notes`, `@plugins`, `@presets`
[LMMS • offline arrangements, kits and stem export](https://github.com/SarutobiSasuke8/lmms-mcp) | `lmms-arrange` | Data read | `@catalog`, `@kits`, `@presets`, `@instruments`, `@effects`, `@render`, `@stems`
[Logic Pro](https://github.com/koltyj/logic-pro-mcp) | `logic-pro` | Name mapped | `@tracks`
[Logic Pro Conductor](https://github.com/ion-cascade/conductor) | `logic` | Name mapped | `@presets`
[Logic Pro project and plug-in inspector](https://github.com/MongLong0214/logic-pro-mcp) | `logic-bridge` | Name mapped | `@plugins`
[Logic Pro • project, plug-ins, meter and offline inspector](https://github.com/rosasynthesiz/logic-pro-mcp) | `logic-pro-files` | Listed tools | `@song`, `@tracks`, `@plugins`, `@notes`, `@meter`, `@files`, `@transport`
[Logician for Logic Pro • health check creates MIDI ports](https://github.com/BanneBanning/logician-mcp) | `logician` | Discovery only | —
[MAGDA ComposerBench](https://github.com/newmattock/ComposerBench) | `magda` | Name mapped | `@status`, `@capabilities`, `@inspect`, `@plugins`, `@presets`
[Medit local editor • projects, snapshots and grouped edits](https://github.com/8cheh/dsh-medit) | `medit` | Name mapped | `@song`, `@compare`, `@batch`
[Music Production Toolkit • Studio Pro 8](https://github.com/erodriguez-studio/music-production-mcp) | `band-studio` | Name mapped | `@notes`
[Orpheus for REAPER • chords and timeline snapshots](https://github.com/mal0ware/Orpheus) | `orpheus` | Name mapped | `@status`, `@arrangement`, `@chords`
[PreSonus Studio One](https://github.com/NeanderthalMan/studio-one-mcp) | `studio-one` | Name mapped | `@status`, `@projects`, `@song`
[PX Audio • Bitwig Studio or Ableton Live clip batches](https://github.com/ptaczek/daw-mcp) | `daw-px` | Name mapped | `@hosts`, `@song`, `@tracks`, `@notes`, `@clips`, `@inspect`
[REAPER](https://github.com/shiehn/total-reaper-mcp) | `reaper` | Name mapped | `@song`, `@notes`, `@plugins`, `@devices`
[REAPER Daemon • FX discovery and mix analysis](https://github.com/wretcher207/reaper-daemon) | `rpr-daemon` | Listed tools | `@song`, `@plugins`, `@params`, `@routing`, `@measure`, `@compare`
[REAPER FX](https://github.com/T-Rzeznik/reaper-mcp) | `reaper-fx` | Name mapped | `@status`, `@plugins`
[REAPER mixing](https://github.com/mthines/reaper-mcp) | `reaper-mix` | Name mapped | `@catalog`
[REAPER offline projects and live mixing](https://github.com/SarutobiSasuke8/reaper-mcp) | `reaper-ab` | Name mapped | `@catalog`, `@inspect`, `@measure`
[REAPER offline RPP reader and audio analysis](https://github.com/dschuler36/reaper-mcp-server) | `reaper-files` | Data read | `@projects`, `@song`, `@plugins`, `@measure`
[REAPER plugin inventory](https://github.com/xDarkzx/Reaper-MCP) | `reaper-plugins` | Name mapped | `@song`, `@plugins`, `@instruments`
[REAPER Scythe guitar tone and FX](https://github.com/Sezergumus/scythe-mcp) | `scythe` | Name mapped | `@status`, `@song`, `@devices`, `@params`, `@measure`
[Renoise OSC](https://github.com/zakhap/renoise-mcp) | `renoise` | Name mapped | `@write`, `@tempo`
[Resonant • Windows project and voice tools](https://github.com/calesthio/Resonant) | `resonant` | Name mapped | `@status`, `@projects`, `@voices`
[Simply Droplets](https://github.com/simply-audio/droplets) | `droplets` | Name mapped | `@song`, `@transport`, `@instruments`
[Steinberg Nuendo 13 • MIDI Remote and mixer](https://github.com/remygui/nuendo-mcp) | `nuendo` | Name mapped | `@song`, `@mixer`, `@sends`, `@devices`, `@plugins`, `@params`, `@automation`
[Studio One and Fender Studio Pro command bridge](https://github.com/pajdarova/FenderStudioProMCP) | `studio-mcu` | Name mapped | `@catalog`
[Studio Pro 8 and Studio One snapshot bridge](https://github.com/luvdoping/studio-pro-mcp) | `studio-pro` | Name mapped | `@song`, `@compare`
[SyncFL for FL Studio](https://github.com/ALX-CODE/SyncFL-MCP) | `syncfl` | Name mapped | `@status`, `@song`, `@tempo`
[Synkopa • local project inspection](https://github.com/miskibin/synkopa) | `synkopa` | Name mapped | `@song`
[Talkback for Ableton Live • device library and spectral snapshots](https://github.com/jmedure/talkback-mcp) | `live-talkback` | Name mapped | `@status`, `@song`, `@tracks`, `@plugins`, `@spectrum`, `@measure`
[Tracktion Waveform 13](https://github.com/jarmstrong158/waveform-MCP) | `waveform` | Name mapped | `@inspect`, `@clips`
[Trackwright FLP inspector (paid, Windows)](https://tavlas.xyz/trackwright) | `fl-tw` | Name mapped | `@status`, `@song`, `@mixer`, `@arrangement`, `@notes`
[Trackwright MIDI Remote for Cubase 15+](https://github.com/impalah/trackwright) | `cubase-tw` | Name mapped | `@status`, `@song`, `@tracks`, `@focus`, `@plugins`, `@params`
[TSOV](https://github.com/luolianst/tsov) | `tsov` | Name mapped | `@song`
[TwelveTake REAPER • groups and stem rendering](https://github.com/TwelveTake-Studios/reaper-mcp) | `reaper-twelve` | Name mapped | `@song`, `@tracks`, `@params`, `@presets`, `@meter`, `@render`
[Ultimate Ableton MCP • Serum 2 and racks](https://github.com/nafianjaaay/ultimate-ableton-mcp) | `live-rack` | Name mapped | `@search`, `@inspect`
[UniDAW Linux VST3 and LV2](https://github.com/unihad/unidaw) | `unidaw` | Name mapped | `@catalog`

<a id="family-analysis"></a>

### Audio analysis and stems

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[Ableton audio monitor](https://github.com/hongye489/ableton-audio-monitor-mcp) | `live-monitor` | Name mapped | `@status`
[AI Audio Analyzer VST3](https://github.com/DebuNeko233/AI-Audio-Analyzer.vst3) | `analyzer` | Name mapped | `@status`, `@tracks`, `@references`, `@compare`
[Audial • cloud audio, stems and MIDI (account required)](https://github.com/AudialAI/audial-mcp) | `audial` | Name mapped | `@status`, `@tags`, `@midi`, `@jobs`, `@results`
[Audio Analyser • RX-style statistics on exported files](https://github.com/elarmuzik1993/Audio-Analyser-MCP) | `rx-stats` | Data read | `@statistics`, `@spectrum`, `@stereo`, `@compare`, `@export`
[Audio MCP • loudness, stereo, spectrograms and batch DSP](https://github.com/mshark1/audio-mcp) | `audio-dsp` | Data read | `@info`, `@measure`, `@timeline`, `@compare`, `@pitch`, `@process`
[HTDemucs stems](https://github.com/sandraschi/stems-mcp) | `stems` | Name mapped | `@separate`
[libsonare and libcantus • loudness, repair, mastering and MIDI](https://github.com/libraz/libsonare-mcp) | `sonare` | Data read | `@status`, `@catalog`, `@measure`, `@loudness`, `@master`, `@render`, `@notes`, `@chords`
[Live Ears for Max for Live](https://github.com/o0509daiki-jpg/live-ears) | `live-ears` | Name mapped | `@catalog`
[MixBridge VST3 in Bitwig and Ableton](https://github.com/rkkmkkfx/MixBridge) | `mixbridge` | Discovery only | —
[OpenMixing • DJ library and track comparison](https://github.com/CouraLabs/OpenMixing) | `openmixing` | Name mapped | `@tracks`, `@search`, `@measure`, `@compare`, `@cues`
[Phantom mixing](https://github.com/fadelabs/phantom) | `phantom` | Name mapped | `@spectrum`, `@loudness`, `@stereo`, `@masking`
[Plugin Analyzer VST3 AU AAX](https://github.com/Hikari-Tsai/plugin-analyzer) | `analyzer-cli` | Name mapped | `@measure`
[Plugin Dyno](https://github.com/asterix-sh/plugindyno) | `plugindyno` | Name mapped | `@plugins`, `@inspect`, `@report`
[Rust Audio Analyzer • rhythm, harmony and timbre](https://github.com/JuzzyDee/audio-analyzer-rs) | `audio-analyzer-rs` | Name mapped | `@info`, `@spectrum`, `@chords`, `@rhythm`, `@measure`
[Single-instrument audio to MIDI](https://github.com/erodriguez-studio/music-production-mcp) | `band-analyze` | Name mapped | `@measure`

<a id="family-vocal"></a>

### Vocals, tuning and voice synthesizers

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[AKDAgent for Synthesizer V](https://github.com/littleclock2/AKDAgent-Plugin) | `sv-akd` | Name mapped | `@status`, `@skill`, `@reference`
[Berry vocal plugin companion](https://github.com/ottiwroteit/berry-plugin) | `berry` | Name mapped | `@song`, `@library`
[Better Vocaloid Workflow Assistant • score tools](https://github.com/Transilent/Better-Vocaloid-Workflow-Assistant) | `vwa` | Name mapped | `@status`, `@projects`, `@song`
[Image-Line Newtone in FL Studio](https://github.com/BetterInc/mcp-bridge-newtone) | `fl-newtone` → `betterfl` | Name mapped | `@notes`, `@inspect`, `@render`
[LHai Synthesizer V live Lua bridge](https://github.com/ppzbr/lh-synthv-mcp) | `sv-lhai` | Name mapped | `@status`, `@version`, `@song`
[Meierduo Tune (Windows VST3 capture or Cubase ARA)](https://github.com/meierduo1/Meierduo-Tune) | `meierduo` | Name mapped | `@instances`, `@clips`, `@notes`, `@pitch`, `@status`
[Piapro Studio V4X VSQX (archived experiment)](https://github.com/Parumezatizu/piapro-v4x-mcp) | `piapro` | Name mapped | `@instruments`, `@presets`, `@voices`, `@render`
[SVCopilot • local Lua execution, review scripts first](https://github.com/Criogaid/SVCopilot) | `sv-copilot` | Discovery only | —
[SVIXAGENT for Synthesizer V and Instrument X](https://github.com/Akunda123/SVIXAGENT) | `svix` | Name mapped | `@score`
[Synthesizer V 1 bridge](https://github.com/alichicken/sv1-agent-bridge) | `synth-v1` | Discovery only | —
[Synthesizer V 2 Pro tuning assistant](https://github.com/blockshy/synthv-assistant) | `sv-assistant` | Name mapped | `@status`, `@song`, `@focus`, `@params`
[Synthesizer V Sharp • SVP files](https://github.com/HertaTeam/Synthesizer-V-Sharp-MCP) | `sv-sharp` | Name mapped | `@voices`, `@song`, `@status`
[Synthesizer V Studio 2](https://github.com/shotarokawade/SV-MCP) | `synth-v` | Name mapped | `@status`, `@song`, `@tracks`, `@notes`, `@phonemes`
[Synthesizer V Studio 2 Lua bridge](https://github.com/MetaMikuAI/SynthV-MCP) | `synthv-pipe` | Name mapped | `@status`, `@song`, `@tracks`, `@notes`
[Synthesizer V Studio 2 Pro macOS Lua server](https://github.com/miyabisun/synthv-server) | `sv-mac` | Name mapped | `@status`, `@song`, `@tracks`, `@notes`, `@params`
[Synthesizer V Studio Agent Bridge](https://github.com/SynthVCopilot/synthv-agent-bridge) | `synthv-copilot` | Discovery only | —
[Vocal Synth Engine • phoneme score renderer](https://github.com/mcp-tool-shop-org/vocal-synth-engine) | `vse` | WAV received | `@presets`, `@inspect`, `@check`, `@render`
[VocalSynth with DiffSinger and RVC](https://github.com/edukmx/vocal-synth) | `vocalsynth` | Name mapped | `@status`, `@voices`

<a id="family-midi"></a>

### MIDI, hardware and parts

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[AI Jam Sessions • piano and guitar](https://github.com/mcp-tool-shop-org/ai-jam-sessions) | `jam` | Name mapped | `@measure`, `@songs`, `@presets`, `@inspect`
[Audio2Score • Basic Pitch to MIDI and MusicXML](https://github.com/David7ce/audio2score-mcp) | `audio2score` | Name mapped | `@transcribe`, `@score`, `@notes`
[Bassist • EZbass and bass instrument ranges](https://github.com/erodriguez-studio/music-production-mcp) | `band-bass` | Name mapped | `@map`
[BOSS SY-300 guitar synthesizer • device and patch comparison](https://github.com/cafeTechne/sy300-mcp) | `sy300` | Name mapped | `@status`, `@presets`, `@inspect`, `@compare`
[Digitakt Digitone](https://github.com/jamiew/digitakt-digitone-mcp) | `elektron` | Name mapped | `@patterns`, `@params`, `@samples`
[Drummer • EZdrummer 3 or GM](https://github.com/erodriguez-studio/music-production-mcp) | `band-drums` | Name mapped | `@map`
[FM-1 Workbench hardware editor](https://github.com/thegiantsnail/fm1-workbench-public) | `fm1-lab` | Name mapped | `@status`, `@inspect`, `@preset`
[GhostWrite drum sequencer](https://github.com/DimosAndronoudis/GhostWrite) | `ghostwrite` | Name mapped | `@song`, `@styles`, `@grid`
[GP Bridge • Guitar Pro or MusicXML to Kontakt and VST MIDI](https://github.com/WTdusk/GP-Bridge) | `gp-bridge` | Name mapped | `@inspect`, `@presets`, `@convert`, `@split`
[Groovewright for Serum and Vital (paid, Windows)](https://tavlas.xyz/groovewright) | `groovewright` | Name mapped | `@status`, `@notes`, `@song`, `@search`
[Guitar Pro 8 • desktop bridge, cursor, effects and audio](https://github.com/cfanzx/guitarpro8-mcp) | `gp8` | Name mapped | `@status`, `@song`, `@focus`, `@bars`, `@sounds`, `@render`
[Guitar Pro files • PyGuitarPro and MIDI export](https://github.com/wegitor/guitar-pro-mcp) | `guitar-pro` | Data read | `@song`, `@tracks`, `@notes`, `@midi`
[Guitarist • tunings and tab](https://github.com/erodriguez-studio/music-production-mcp) | `band-guitar` | Name mapped | `@map`
[Keyboardist • EZkeys and piano parts](https://github.com/erodriguez-studio/music-production-mcp) | `band-keys` | Name mapped | `@map`, `@perform`
[M-VAVE FM-1](https://github.com/elyal2/synthfm1-mcp) | `fm1` | Name mapped | `@ports`
[MCP Muse](https://github.com/alextrzyna/mcp-muse) | `muse` | Name mapped | `@patterns`, `@presets`
[MCP Score • score generation and rendering](https://github.com/tskovlund/mcp-score) | `mcp-score` | Name mapped | `@score`, `@render`
[MCP42 • chords, diatonic harmony and voice leading (local build)](https://github.com/jackjakarta/mcp42) | `mcp42` | Name mapped | `@chord`, `@scale`, `@key`, `@progression`, `@voices`
[MIDI Composer • harmony, drum programming and WAV rendering](https://github.com/voho/midi-composer-mcp) | `midi-composer` | WAV received | `@scales`, `@chord`, `@progression`, `@arrange`, `@midi`, `@chords`, `@drums`, `@render`
[MIDI control](https://github.com/TheAndrewStaker/mcp-midi-control) | `midi-control` | Name mapped | `@ports`, `@inspect`
[MIDI MCP Server • chords and MIDI creation](https://github.com/tubone24/midi-mcp-server) | `midi-build` | Name mapped | `@midi`, `@chord`
[MIDI MCP • hardware outputs and playback](https://github.com/thias42/midi-mcp) | `midi-ports` | Name mapped | `@ports`, `@notes`, `@chords`, `@play`
[MuseScore Studio • open score and voice contents](https://github.com/ghchen99/mcp-musescore) | `musescore` | Name mapped | `@instances`, `@score`, `@info`, `@voice`
[MuseScore • notation and bar editing with Bun](https://github.com/nukeop/musescore-mcp) | `musescore-bun` | Name mapped | `@score`, `@bars`
[music21 harmony](https://github.com/SimonsonM/music21-mcp) | `music21` | Name mapped | `@key`, `@chords`, `@inspect`, `@render`
[MusicXML MCP • score editing, preview and export](https://github.com/Proxy-alt/musicxml-mcp) | `musicxml` | Data read | `@instruments`, `@scores`, `@inspect`, `@check`, `@render`, `@export`
[MusicXML Transposer • wind instruments and vocal clefs](https://github.com/CyrilGhanem/musicxml-transposer-mcp) | `xml-transpose` | Data read | `@inspect`, `@transpose`, `@instruments`
[Native Instruments Maschine+ • on-device MCP over local network](https://github.com/NativeInstruments/claude) | `maschine-plus` | Name mapped | `@status`, `@song`, `@transport`, `@groups`, `@sounds`, `@patterns`, `@notes`, `@scenes`, `@sections`, `@devices`, `@instruments`, `@params`, `@automation`, `@set`
[Open Sound Control • OSC endpoints and message history](https://github.com/noodledostuff/osc-mcp-server) | `osc` | Name mapped | `@status`, `@messages`
[Roland SE-02 • hardware synth patch readback](https://github.com/cafeTechne/se02-mcp) | `se02` | Name mapped | `@inspect`, `@listen`
[Scoreproof • notation conversion and MIDI preservation checks](https://github.com/asampat3090/scoreproof) | `scoreproof` | Name mapped | `@formats`, `@inspect`, `@check`, `@compare`, `@convert`
[Smooth Synth Operator • Hawk-800 hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-hawk-800` | Name mapped | `@inspect`, `@presets`, `@sound`
[Smooth Synth Operator • Kiwi-3P hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-kiwi-3p` | Name mapped | `@inspect`, `@presets`, `@sound`
[Smooth Synth Operator • KiwiSix hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-kiwisix` | Name mapped | `@inspect`, `@presets`, `@sound`
[Sonicake Pocket Master • guitar effects over MIDI](https://github.com/voronkovd/pocket-master-mcp) | `pocket-master` | Name mapped | `@ports`, `@status`, `@models`, `@presets`
[Teenage Engineering EP-133 K.O. II • pads and pattern export](https://github.com/benjaminr/mcp-koii) | `ko-ii` | Name mapped | `@kit`, `@ports`, `@samples`, `@midi`, `@notation`
[Thiri • voicing and harmonic analysis (API key)](https://github.com/BluesPrince/thiri-mcp) | `thiri` | Name mapped | `@chord`, `@resolve`, `@voices`
[Vocalist • harmony and vocal melody parts](https://github.com/erodriguez-studio/music-production-mcp) | `band-vocals` | Name mapped | `@map`
[Yamaha SEQTRAK • device parameters and ports](https://github.com/epicsagas/seqtrak-agent) | `seqtrak` | Name mapped | `@ports`, `@inspect`

<a id="family-samples"></a>

### Sample management

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[Digr sample library](https://github.com/sentinel-protocol-lab/digr) | `digr` | Name mapped | `@search`, `@tempo`, `@libraries`, `@inspect`
[Freesound • creator libraries and pack browsing (API key)](https://github.com/timjrobinson/FreesoundMCPServer) | `freesound-library` | Name mapped | `@search`, `@similar`, `@analysis`, `@users`, `@pack`
[Freesound • pack search, similarity and credit generation (API key)](https://github.com/MuShan-bit/freesound-mcp) | `freesound` | Name mapped | `@search`, `@similar`, `@info`, `@pack`, `@analysis`, `@credits`
[SFX MCP • sound-effect search](https://github.com/sandraschi/sfx-mcp) | `sfx` | Name mapped | `@search`
[ToneLoom • SF2, SFZ, audio, MIDI and Ableton file tools](https://github.com/cafeTechne/toneloom) | `toneloom` | Name mapped | `@library`, `@duplicates`, `@audio`, `@midi`, `@sf2`, `@sfz`

<a id="family-tools"></a>

### Plugin development, search and audio routing

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[Audio plugin development and validation](https://github.com/sgm-audio/apc-mcp) | `apc` | Discovery only | —
[Audio Plugin Soko-kun VST3, CLAP, LV2 and AU search](https://github.com/AllegroMoltoV/audio-plugin-soko-kun) | `soko` | Name mapped | `@search`, `@inspect`
[AudioRouter for Windows • local client permissions](https://github.com/MrDesjardins/audiorouter) | `audiorouter` | Name mapped | `@sessions`, `@devices`
[Soon Link Pro routing for Windows](https://github.com/akamstsu/Soon-Link-Pro) | `soon-link` | Name mapped | `@routing`

<a id="family-dj"></a>

### DJ sets

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[Ableton DJ MCP • Live sets, clips and DJ workflow](https://github.com/gpulga/ableton-dj-mcp) | `live-dj` | Name mapped | `@song`, `@tracks`, `@clip`, `@scene`
[MCP DJ • rekordbox key matching and set planning](https://github.com/varad-tc/mcp-dj) | `dj-set` | Name mapped | `@search`, `@next`, `@compatible`, `@plan`
[rekordbox 7 DJ Setbox](https://github.com/tgf-between-your-legs/dj-setbox) | `rekordbox` | Name mapped | `@tracks`, `@inspect`, `@playlists`, `@grid`
[rekordbox • playlist, history and session analysis](https://github.com/psiyer7/rekordbox-mcp) | `rekordbox-sessions` | Name mapped | `@search`, `@stats`, `@playlists`, `@history`

Missing your tool? [Search other candidates](research/README.md) or [contribute a reproducible check](../CONTRIBUTING.md).
