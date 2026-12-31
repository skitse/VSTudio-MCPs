# Which VST plugins and DAWs work with VSTudio MCPs?

[中文](support.zh-CN.md) · [Searchable data](support.json) · [All aliases](catalog.md) · [Upstream references](research/tool-sources.tsv) · [Contribution guide](../CONTRIBUTING.md)

Run `uv run vstudio support serum` to check one product. The first table measures sound on one Apple Silicon Mac. The following tables describe independent servers and adapters. They require separate setup.

## Installed VST3 and Audio Unit builds

A pass means the tested settings produced measurably distinct audio across two fresh passes. [Method and known limitations](compatibility.md).

| Plugin and version | Format | Result | Tested control or limitation | Reproduce |
|---|---|---|---|---|
| [Xfer Records OTT](../src/vstudio/cards/ott-au.json) 1.3.7 | AU | Distinct audio | Depth 15 / 60%. AU enumeration failed in a restricted context; retested in the normal host. | `vstudio play ott-au` |
| [Xfer Records OTT](../src/vstudio/cards/ott.json) 1.3.1 | VST3 | Distinct audio | Depth 12 / 40 / 85%. Small changes between identical renders. | `vstudio play ott` |
| [Xfer Records Serum 2](../src/vstudio/cards/serum-2.json) 2.0.16 | VST3 | Distinct audio | Oscillator A unison 1 / 4 / 7. Select the Serum 2 instrument member. Allow time on cold load. | `vstudio play serum-2` |
| [YMCK Magical 8bit Plug 2](../src/vstudio/cards/magical-8bit.json) 1.1.0 | VST3 | Distinct audio | MIDI attack 0 / 18 / 65 ms. | `vstudio play magical-8bit` |
| [iZotope Neutron 4 Equalizer](../src/vstudio/cards/neutron-4-equalizer.json) 4.5.0 | VST3 | Distinct audio | Band 2 near 500 Hz, gain −8 / −3 / +4 dB. | `vstudio play neutron-4-equalizer` |
| [iZotope Neutron 4 Exciter](../src/vstudio/cards/neutron-4-exciter.json) 4.5.0 | VST3 | Distinct audio | Band 1 drive 2 / 6 / 11 on a kick and bass loop. | `vstudio play neutron-4-exciter` |
| [iZotope Neutron 4 Gate](../src/vstudio/cards/neutron-4-gate.json) 4.5.0 | VST3 | Distinct audio | Gate open threshold −38 / −24 / −16 dB on drums. | `vstudio play neutron-4-gate` |
| [iZotope Neutron 4 Transient Shaper](../src/vstudio/cards/neutron-4-transient-shaper.json) 4.5.0 | VST3 | Distinct audio | Attack −9 / −4 / +4 with −6 dB fixed output trim. | `vstudio play neutron-4-transient-shaper` |
| Nicky Romero Kickstart 2 2.0 | VST3 | Silent | Mix control exposed. The latest three processed versions were silent. | — |
| iZotope Nectar 4 Delay 4.0.1 | VST3 | Timed out | No response to the 24 s probe. | — |
| iZotope Nectar 4 Reverb 4.0.1 | VST3 | Timed out | No response to the 24 s probe. | — |
| iZotope Neutron 4 Compressor 4.5.0 | VST3 | Inconclusive | Attack readback changed. Three attack settings produced matching output. | — |
| iZotope Ozone 11 Equalizer 11.0.0 | VST3 | Timed out | Timed out during the load and parameter probe. | — |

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

[Provider versions](modules.md) · [Ableton and Vital PR tests](upstream.md) · [DAW adapter setup](daws.md)

## Where can I connect a DAW, synth, effect or specialist MCP?

173 profiles use 167 backend IDs. 152 profiles have 479 named mappings in total. The other 21 are discovery templates. Multiple rows can share one backend or one repository. A mapping gives you a tool name to check on your installation. It grants no permissions.

Follow a product link for the upstream project. Use `uv run vstudio config ID` to print a template, review your local executable and allowlist, then use `uv run vstudio probe ID`. Click a family below or search within this page.

[VST3, Audio Unit and CLAP hosts (20)](#family-host) · [Synths, instruments and presets (38)](#family-synth) · [Effects, EQ and guitar tones (6)](#family-fx) · [DAWs, editors and project bridges (60)](#family-daw) · [Audio analysis and stems (9)](#family-analysis) · [Vocals, tuning and voice synthesizers (17)](#family-vocal) · [MIDI, hardware and parts (17)](#family-midi) · [Sample management (1)](#family-samples) · [Plugin development, search and audio routing (4)](#family-tools) · [DJ sets (1)](#family-dj)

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
[Bespoke Synth patch and plugin inspection](https://github.com/adamribaudo/bespoke-mcp) | `bespoke` | Name mapped | `@status`, `@inspect`, `@devices`, `@plugins`, `@params`
[CanWeSynth instrument files](https://github.com/Zacxxx/canwesynth) | `canwesynth` | Name mapped | `@instruments`, `@inspect`, `@check`
[Cardinal modular via OSC](https://github.com/akx/cardinal-mcp) | `cardinal-osc` | Name mapped | `@catalog`, `@devices`, `@inputs`, `@outputs`
[Cardinal VCV Rack](https://github.com/minimaltek/cardinal-mcp-server) | `cardinal` | Name mapped | `@inspect`
[ErraSynth](https://github.com/Erraticer/errasynth) | `erra` | Name mapped | `@instruments`
[Image-Line Toxic Biohazard in FL Studio](https://github.com/BetterInc/mcp-bridge-toxic-biohazard) | `fl-toxic` → `betterfl` | Name mapped | `@presets`, `@inspect`
[KoniSynth VST3 and CLAP](https://github.com/k0n1m4k1/KoniSynth) | `konisynth` | Name mapped | `@instances`, `@params`, `@presets`, `@status`
[MAP Audio PAM](https://map.audio/developers) | `pam` | Discovery only | —
[MCP Synth Controller for JUCE and OSC](https://github.com/TYLERSFOSTER/MCPSynthController) | `juce-osc` | Discovery only | —
[McpSynth VST3 and CLAP](https://github.com/MomoPewpew/McpSynth) | `mcpsynth` | Name mapped | `@presets`, `@validate`, `@render`, `@match`
[MidiMCP • Serum 2 and FL Studio](https://github.com/vladvrx/MidiMCP) | `midimcp` | Name mapped | `@inspect`, `@notes`, `@compare`
[Native Instruments Playbox in FL Studio](https://github.com/BetterInc/mcp-bridge-playbox) | `fl-playbox` → `betterfl` | Name mapped | `@search`, `@chords`, `@inspect`
[Noryn synth and drum kits](https://github.com/stevenmcsorley/noryn) | `noryn` | Name mapped | `@drums`, `@studio`
[Pazo • Arturia instruments, Vital, Surge XT, Trado, Reza, Casal](https://github.com/valongo-audio/pazo) | `pazo` | Name mapped | `@catalog`, `@instruments`, `@presets`, `@params`, `@inspect`, `@compare`
[Planetary air VST3 • Windows companion](https://air.planetary.music/manual) | `air` | Name mapped | `@instances`
[Presetwright Serum 1 (paid, Windows)](https://tavlas.xyz/serum-1) | `pw-serum-1` | Name mapped | `@status`, `@params`, `@inspect`, `@search`, `@tables`, `@render`
[Presetwright Serum 2 (paid, Windows)](https://tavlas.xyz/) | `pw-serum-2` | Name mapped | `@status`, `@params`, `@inspect`, `@search`, `@tables`, `@render`
[Presetwright Vital (paid, Windows)](https://tavlas.xyz/vital) | `pw-vital` | Name mapped | `@status`, `@params`, `@inspect`, `@search`, `@compare`, `@render`
[Serum 2](https://github.com/skitse/serum-mcp) | `serum` | Data read | `@render`, `@search`, `@inspect`
[Serum 2 editor](https://github.com/Celian-mrc/serum-mcp) | `serum-core` | Name mapped | `@search`, `@inspect`
[SilverWave live coding and patterns](https://github.com/jxoesneon/silverwave) | `silverwave` | Name mapped | `@check`, `@inspect`
[Smelter VST3 and CLAP](https://github.com/smeltersynth/smelter) | `smelter` | Discovery only | —
[Soundbed ambient synthesis](https://github.com/shimco/soundbed) | `soundbed` | Name mapped | `@presets`, `@inspect`, `@render`
[Space Dust Synthesizer](https://github.com/jwang47/Space_Dust_Synthesizer_MCP) | `space-dust` | Name mapped | `@params`, `@presets`, `@inspect`, `@current`
[Spectrasonics Omnisphere 2 in FL Studio](https://github.com/BetterInc/mcp-bridge-omnisphere) | `fl-omnisphere` → `betterfl` | Name mapped | `@search`, `@params`, `@inspect`
[Surge XT](https://github.com/RandyNorthrup/surge-xt-mcp) | `surge` | Name mapped | `@inspect`, `@presets`, `@params`, `@effects`
[Surge XT headless render and VST presets](https://github.com/redsquidleader/surge-xt-mcp) | `surge-print` | Name mapped | `@params`, `@inspect`, `@info`, `@cc`, `@render`, `@chord`
[SynthLab modular patches](https://github.com/j0KZ/synthlab-mcp-server) | `synthlab` | Name mapped | `@inspect`, `@catalog`
[u-he Diva, Repro, Bazille and Zebra preset libraries](https://github.com/Fannon/u-he-preset-randomizer) | `uhe` | Name mapped | `@instruments`, `@presets`, `@search`, `@inspect`
[Valis virtual analog editor](https://github.com/danja/valis) | `valis` | Discovery only | —
[VCV Rack 2 live](https://github.com/kevleyski/vcv-rack-plugin-mcp-server) | `vcv-live` | Discovery only | —
[VCV Rack 2 patch cards](https://github.com/sandraschi/vcv-rack-mcp) | `vcv` | Name mapped | `@inspect`, `@catalog`
[VCV Rack MCP live models and patches](https://github.com/ColonelKernel/vcv-rack-mcp) | `vcv-models` | Name mapped | `@instances`, `@status`, `@catalog`, `@inspect`
[Vital](https://github.com/mard4/vital-mcp) | `vital` | Data read | `@render`, `@presets`, `@inspect`, `@params`, `@compare`
[Vital source build and patch search](https://github.com/romanbelaire/vital-synth-harness) | `vital-harness` | Name mapped | `@inspect`, `@params`, `@render`, `@search`
[Xfer Serum 2 in FL Studio](https://github.com/BetterInc/mcp-bridge-serum2) | `fl-serum` → `betterfl` | Name mapped | `@params`, `@presets`, `@inspect`, `@recipes`
[Zederia wavetable synth](https://github.com/LesToqz/zederia) | `zederia` | Discovery only | —

<a id="family-fx"></a>

### Effects, EQ and guitar tones

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[Chroma Audio catalog](https://github.com/haidood/chroma-audio-mcp) | `chroma` | Name mapped | `@search`, `@inspect`
[CLEARING EQ for Logic Pro AU](https://github.com/robcawley/clearing) | `clearing` | Name mapped | `@tracks`, `@roles`, `@suggestions`
[FabFilter Pro-Q 3/4, Pro-C 2, Pro-L 2, Pro-R, Pro-MB, Pro-DS, Pro-G, Saturn 2, Timeless 3, Volcano 3, Twin in FL Studio](https://github.com/BetterInc/mcp-bridge-fabfilter2) | `fl-fabfilter` → `betterfl` | Name mapped | `@plugins`, `@params`, `@presets`, `@inspect`
[MAP Audio MFX](https://map.audio/developers) | `mfx` | Discovery only | —
[Pedaleira guitar tones](https://github.com/TheIcarusWings/pedaleira) | `pedaleira` | Name mapped | `@catalog`, `@render`
[SuperDuper DSP](https://github.com/fortunto2/superduper-dsp) | `superduper` | Name mapped | `@tracks`, `@spectrum`, `@params`

<a id="family-daw"></a>

### DAWs, editors and project bridges

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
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
[AURA headless DAW](https://github.com/knobo/aura-daw) | `aura` | Name mapped | `@song`, `@meters`, `@status`
[Avid Pro Tools](https://github.com/BlueElevatorProductions/protools-mcp) | `pro-tools` | Name mapped | `@song`, `@tracks`, `@markers`, `@clips`
[BandLab cloud](https://github.com/BerkantACUN/bandlab-mcp) | `bandlab` | Name mapped | `@mixer`
[BetterFL MCP Bridge + plugin extensions](https://github.com/BetterInc/mcp-bridge-serum2) | `betterfl` | Name mapped | `@extensions`
[Bitwig Studio 6](https://github.com/LogicCuteGuy/bitwig-mcp) | `bitwig` | Name mapped | `@song`, `@catalog`
[Bitwig Studio 6 agent bridge](https://github.com/zkyron-de/agent-bridge-for-bitwig) | `bitwig-agent` | Name mapped | `@status`, `@notes`, `@search`
[Cakewalk Next](https://github.com/x7-u/cakewalk-next-mcp) | `cakewalk` | Name mapped | `@projects`, `@song`, `@ports`
[Cubase 16 Project Plug-in](https://github.com/johannhartmann/cubase-mcp) | `cubase` | Fixture only | `@song`, `@tracks`, `@notes`, `@params`, `@chords`, `@devices`, `@plugins`
[Cubase and Live MIDI Remote](https://github.com/yokadeeds-dev/yoka-cubase-mcp) | `cubase-mcu` | Name mapped | `@song`, `@tracks`, `@plugins`
[Cubase Pro 15](https://github.com/XDSK-Phase/cubase-mcp) | `cubase-15` | Name mapped | `@song`, `@arrangement`, `@search`
[Dada Vibe Connector (commercial native companion)](https://github.com/dadavibe/dada-vibe-connector) | `dada-vibe` | Discovery only | —
[DaVinci Resolve timeline](https://github.com/au-yong/davinci-resolve-mcp) | `resolve` | Name mapped | `@status`, `@projects`, `@tracks`, `@timeline`
[Fender Studio Pro](https://github.com/dev-universe/fender-studio-pro-mcp) | `fender` | Name mapped | `@song`, `@tracks`, `@catalog`
[FL Studio controller and audio](https://github.com/Rtur2003/FL-MCP) | `fl-mcp` | Name mapped | `@status`, `@catalog`, `@audio`
[FL Studio FLP offline + live](https://github.com/dawhubapp/flstudio-mcp) | `fl-files` | Name mapped | `@offline`, `@live`
[FL Studio live](https://github.com/DylanCop/fl-studio-mcp) | `fl` | Fixture only | `@song`, `@tracks`, `@mixer`, `@plugins`, `@params`, `@notes`, `@channels`, `@patterns`
[FL Studio mix diagnostics](https://github.com/rosasynthesiz/flstudio-mcp) | `fl-mix` | Name mapped | `@tempo`, `@song`, `@mixer`
[FL Studio PostFader • configure its MIDI endpoint](https://github.com/synopsys0/postfader-fl-studio-mcp) | `postfader` | Name mapped | `@status`, `@song`, `@tracks`, `@plugins`, `@params`, `@notes`
[Gabriel Worm Ableton MCP Server for Windows](https://github.com/ntworm/ableton-mcp-server) | `live-worm` | Name mapped | `@song`, `@tracks`, `@devices`, `@params`, `@notes`
[GarageBand macOS](https://github.com/garageband-mcp/garageband-mcp) | `garageband` | Name mapped | `@projects`, `@inspect`
[LiveBridge for Ableton Live](https://github.com/valentijnh/livebridge-ableton-mcp) | `livebridge` | Name mapped | `@status`, `@catalog`, `@params`, `@presets`
[LMMS](https://github.com/ZipseLu/lmms-mcp) | `lmms` | Name mapped | `@song`, `@tracks`, `@notes`, `@plugins`, `@presets`
[Logic Pro](https://github.com/koltyj/logic-pro-mcp) | `logic-pro` | Name mapped | `@tracks`
[Logic Pro Conductor](https://github.com/ion-cascade/conductor) | `logic` | Name mapped | `@presets`
[Logic Pro project and plug-in inspector](https://github.com/MongLong0214/logic-pro-mcp) | `logic-bridge` | Name mapped | `@plugins`
[Logician for Logic Pro • health check creates MIDI ports](https://github.com/BanneBanning/logician-mcp) | `logician` | Discovery only | —
[MAGDA ComposerBench](https://github.com/newmattock/ComposerBench) | `magda` | Name mapped | `@status`, `@capabilities`, `@inspect`, `@plugins`, `@presets`
[Music Production Toolkit • Studio Pro 8](https://github.com/erodriguez-studio/music-production-mcp) | `band-studio` | Name mapped | `@notes`
[PreSonus Studio One](https://github.com/NeanderthalMan/studio-one-mcp) | `studio-one` | Name mapped | `@status`, `@projects`, `@song`
[REAPER](https://github.com/shiehn/total-reaper-mcp) | `reaper` | Name mapped | `@song`, `@notes`, `@plugins`, `@devices`
[REAPER FX](https://github.com/T-Rzeznik/reaper-mcp) | `reaper-fx` | Name mapped | `@status`, `@plugins`
[REAPER mixing](https://github.com/mthines/reaper-mcp) | `reaper-mix` | Name mapped | `@catalog`
[REAPER offline projects and live mixing](https://github.com/SarutobiSasuke8/reaper-mcp) | `reaper-ab` | Name mapped | `@catalog`, `@inspect`, `@measure`
[REAPER plugin inventory](https://github.com/xDarkzx/Reaper-MCP) | `reaper-plugins` | Name mapped | `@song`, `@plugins`, `@instruments`
[REAPER Scythe guitar tone and FX](https://github.com/Sezergumus/scythe-mcp) | `scythe` | Name mapped | `@status`, `@song`, `@devices`, `@params`, `@measure`
[Renoise OSC](https://github.com/zakhap/renoise-mcp) | `renoise` | Name mapped | `@write`, `@tempo`
[Simply Droplets](https://github.com/simply-audio/droplets) | `droplets` | Name mapped | `@song`, `@transport`, `@instruments`
[Studio Pro 8 and Studio One snapshot bridge](https://github.com/luvdoping/studio-pro-mcp) | `studio-pro` | Name mapped | `@song`, `@compare`
[SyncFL for FL Studio](https://github.com/ALX-CODE/SyncFL-MCP) | `syncfl` | Name mapped | `@status`, `@song`, `@tempo`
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
[HTDemucs stems](https://github.com/sandraschi/stems-mcp) | `stems` | Name mapped | `@separate`
[Live Ears for Max for Live](https://github.com/o0509daiki-jpg/live-ears) | `live-ears` | Name mapped | `@catalog`
[MixBridge VST3 in Bitwig and Ableton](https://github.com/rkkmkkfx/MixBridge) | `mixbridge` | Discovery only | —
[Phantom mixing](https://github.com/fadelabs/phantom) | `phantom` | Name mapped | `@spectrum`, `@loudness`, `@stereo`, `@masking`
[Plugin Analyzer VST3 AU AAX](https://github.com/Hikari-Tsai/plugin-analyzer) | `analyzer-cli` | Name mapped | `@measure`
[Plugin Dyno](https://github.com/asterix-sh/plugindyno) | `plugindyno` | Name mapped | `@plugins`, `@inspect`, `@report`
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
[VocalSynth with DiffSinger and RVC](https://github.com/edukmx/vocal-synth) | `vocalsynth` | Name mapped | `@status`, `@voices`

<a id="family-midi"></a>

### MIDI, hardware and parts

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[AI Jam Sessions • piano and guitar](https://github.com/mcp-tool-shop-org/ai-jam-sessions) | `jam` | Name mapped | `@measure`, `@songs`, `@presets`, `@inspect`
[Bassist • EZbass and bass instrument ranges](https://github.com/erodriguez-studio/music-production-mcp) | `band-bass` | Name mapped | `@map`
[Digitakt Digitone](https://github.com/jamiew/digitakt-digitone-mcp) | `elektron` | Name mapped | `@patterns`, `@params`, `@samples`
[Drummer • EZdrummer 3 or GM](https://github.com/erodriguez-studio/music-production-mcp) | `band-drums` | Name mapped | `@map`
[FM-1 Workbench hardware editor](https://github.com/thegiantsnail/fm1-workbench-public) | `fm1-lab` | Name mapped | `@status`, `@inspect`, `@preset`
[GhostWrite drum sequencer](https://github.com/DimosAndronoudis/GhostWrite) | `ghostwrite` | Name mapped | `@song`, `@styles`, `@grid`
[Groovewright for Serum and Vital (paid, Windows)](https://tavlas.xyz/groovewright) | `groovewright` | Name mapped | `@status`, `@notes`, `@song`, `@search`
[Guitarist • tunings and tab](https://github.com/erodriguez-studio/music-production-mcp) | `band-guitar` | Name mapped | `@map`
[Keyboardist • EZkeys and piano parts](https://github.com/erodriguez-studio/music-production-mcp) | `band-keys` | Name mapped | `@map`, `@perform`
[M-VAVE FM-1](https://github.com/elyal2/synthfm1-mcp) | `fm1` | Name mapped | `@ports`
[MCP Muse](https://github.com/alextrzyna/mcp-muse) | `muse` | Name mapped | `@patterns`, `@presets`
[MIDI control](https://github.com/TheAndrewStaker/mcp-midi-control) | `midi-control` | Name mapped | `@ports`, `@inspect`
[music21 harmony](https://github.com/SimonsonM/music21-mcp) | `music21` | Name mapped | `@key`, `@chords`, `@inspect`, `@render`
[Smooth Synth Operator • Hawk-800 hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-hawk-800` | Name mapped | `@inspect`, `@presets`, `@sound`
[Smooth Synth Operator • Kiwi-3P hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-kiwi-3p` | Name mapped | `@inspect`, `@presets`, `@sound`
[Smooth Synth Operator • KiwiSix hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-kiwisix` | Name mapped | `@inspect`, `@presets`, `@sound`
[Vocalist • harmony and vocal melody parts](https://github.com/erodriguez-studio/music-production-mcp) | `band-vocals` | Name mapped | `@map`

<a id="family-samples"></a>

### Sample management

Product and upstream | Profile | Local evidence | Capabilities
---|---|---|---
[Digr sample library](https://github.com/sentinel-protocol-lab/digr) | `digr` | Name mapped | `@search`, `@tempo`, `@libraries`, `@inspect`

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
[rekordbox 7 DJ Setbox](https://github.com/tgf-between-your-legs/dj-setbox) | `rekordbox` | Name mapped | `@tracks`, `@inspect`, `@playlists`, `@grid`

Missing your tool? [Search other candidates](research/README.md) or [contribute a reproducible check](../CONTRIBUTING.md).
