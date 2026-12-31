# DAW and plugin MCP directory

Search with `vstudio catalog cubase` or `vstudio catalog 'synth presets'`. Generate a local configuration with `vstudio config ID`. Use upstream installation instructions, review the real executable and allow selected tools. Then run `vstudio probe ID`. Use `@song`, `@tracks` and other aliases inside module calls. Arguments retain upstream units and names.

**These are integration profiles, not bundled servers or a list of passed tests.** LOCAL in the registry means supply the executable or interpreter yourself. Rows sharing a provider reuse one connection. Check which extensions are installed. An empty mapping means discovery only. Check [support levels](support.md), [tool name sources](research/tool-sources.tsv), [local testing](modules.md) and [DAW setup](daws.md). No profile grants access.

Module | Target and upstream | Type | Provider | Capability → tool
---|---|---|---|---
`ableton` | [Ableton Live](https://github.com/ahujasid/ableton-mcp) | daw | `ableton` | `@song` → `get_session_info`, `@tracks` → `get_track_info`, `@notes` → `get_clip_notes`, `@params` → `get_device_parameters`, `@arrangement` → `get_arrangement_clips`, `@version` → `get_remote_script_info`
`ableton-plus` | [Ableton Live selection and envelopes (PR 212)](https://github.com/glassdimly/ableton-mcp) | daw | `ableton-plus` | `@song` → `get_session_info`, `@status` → `get_remote_script_info`, `@tracks` → `get_tracks_overview`, `@focus` → `get_view`, `@clip` → `get_clip_info`, `@notes` → `get_notes`, `@params` → `get_device_parameters`, `@envelope` → `get_clip_envelope`, `@warp` → `get_warp_markers`, `@sidechain` → `get_device_routing`, `@devices` → `get_device_chain`, `@automation` → `get_automation_overrides`, `@mixer` → `get_mixer_state`, `@meters` → `get_track_meters`, `@path` → `get_signal_path`, `@undo_state` → `get_undo_state`, `@grooves` → `get_grooves`, `@takes` → `get_take_lanes`, `@rack` → `get_rack`, `@settings` → `get_transport`, `@scenes` → `get_scenes`
`live-ear` | [Ableton Live Ear](https://github.com/buntec/live-mcp) | daw | `live-ear` | `@song` → `session`, `@notes` → `read_clip`, `@params` → `device_parameters`, `@measure` → `analyze_file`
`live-extension` | [Ableton Live Extension](https://github.com/ulm0/ableton-live-mcp) | daw | `live-extension` | `@tracks` → `track_get`, `@render` → `render_track_audio`
`live-vital` | [Ableton Live + Vital](https://github.com/ok2ju/ableton-mcp) | daw | `live-vital` | `@song` → `get_set_overview`, `@notes` → `read_notes`, `@params` → `read_device`, `@samples` → `list_samples`
`live-extended` | [Ableton Live Extended](https://github.com/staminna/ableton-mcp-extended) | daw | `live-extended` | `@tracks` → `get_track_info`, `@mixer` → `get_mixer`, `@version` → `get_remote_script_info`
`fl` | [FL Studio live](https://github.com/DylanCop/fl-studio-mcp) | daw | `fl` | `@song` → `fl_status`, `@tracks` → `fl_playlist_tracks`, `@mixer` → `fl_mixer_overview`, `@plugins` → `fl_plugins_overview`, `@params` → `fl_plugin_params`, `@notes` → `fl_read_piano_roll`, `@channels` → `fl_channels_overview`, `@patterns` → `fl_patterns_overview`
`fl-files` | [FL Studio FLP offline + live](https://github.com/dawhubapp/flstudio-mcp) | daw | `fl-files` | `@offline` → `offline_execute`, `@live` → `live_execute`
`cubase` | [Cubase 16 Project Plug-in](https://github.com/johannhartmann/cubase-mcp) | daw | `cubase` | `@song` → `project_overview`, `@tracks` → `find_tracks`, `@notes` → `get_notes`, `@params` → `get_plugin_params`, `@chords` → `get_chords_and_keys`, `@devices` → `get_inserts`, `@plugins` → `list_plugins`
`cubase-mcu` | [Cubase and Live MIDI Remote](https://github.com/yokadeeds-dev/yoka-cubase-mcp) | daw | `cubase-mcu` | `@song` → `get_daw_state`, `@tracks` → `list_tracks`, `@plugins` → `get_active_plugin`
`logic` | [Logic Pro Conductor](https://github.com/ion-cascade/conductor) | daw | `logic` | `@presets` → `list_alchemy_presets`
`logic-pro` | [Logic Pro](https://github.com/koltyj/logic-pro-mcp) | daw | `logic-pro` | `@tracks` → `logic_tracks`
`reaper` | [REAPER](https://github.com/shiehn/total-reaper-mcp) | daw | `reaper` | `@song` → `get_project_snapshot`, `@notes` → `midi_read_notes`, `@plugins` → `list_installed_fx`, `@devices` → `inspect_track_fx`
`reaper-fx` | [REAPER FX](https://github.com/T-Rzeznik/reaper-mcp) | daw | `reaper-fx` | `@status` → `reaper_ping`, `@plugins` → `reaper_list_installed_fx`
`reaper-mix` | [REAPER mixing](https://github.com/mthines/reaper-mcp) | daw | `reaper-mix` | `@catalog` → `list_tool_categories`
`bitwig` | [Bitwig Studio 6](https://github.com/LogicCuteGuy/bitwig-mcp) | daw | `bitwig` | `@song` → `bitwig_snapshot`, `@catalog` → `bitwig_describe`
`pro-tools` | [Avid Pro Tools](https://github.com/BlueElevatorProductions/protools-mcp) | daw | `pro-tools` | `@song` → `get_session_info`, `@tracks` → `get_track_list`, `@markers` → `get_markers`, `@clips` → `get_clips_in_range`
`studio-one` | [PreSonus Studio One](https://github.com/NeanderthalMan/studio-one-mcp) | daw | `studio-one` | `@status` → `live_status`, `@projects` → `song_list`, `@song` → `song_read`
`fender` | [Fender Studio Pro](https://github.com/dev-universe/fender-studio-pro-mcp) | daw | `fender` | `@song` → `host_status`, `@tracks` → `tracks_list`, `@catalog` → `operations_list`
`garageband` | [GarageBand macOS](https://github.com/garageband-mcp/garageband-mcp) | daw | `garageband` | `@projects` → `list_documents`, `@inspect` → `inspect_file`
`cakewalk` | [Cakewalk Next](https://github.com/x7-u/cakewalk-next-mcp) | daw | `cakewalk` | `@projects` → `next_list_projects`, `@song` → `next_read_project`, `@ports` → `next_list_midi_ports`
`renoise` | [Renoise OSC](https://github.com/zakhap/renoise-mcp) | daw | `renoise` | `@write` → `set_note`, `@tempo` → `set_bpm`
`ardour` | [Ardour](https://github.com/raibid-entertainment/ardour-mcp) | daw | `ardour` | discover
`lmms` | [LMMS](https://github.com/ZipseLu/lmms-mcp) | daw | `lmms` | `@song` → `get_project`, `@tracks` → `get_track`, `@notes` → `get_notes`, `@plugins` → `plugin_inventory_status`, `@presets` → `list_presets`
`audacity` | [Audacity 4](https://github.com/xDarkzx/Audacity4-MCP) | daw | `audacity` | `@presets` → `list_effect_presets`
`resolve` | [DaVinci Resolve timeline](https://github.com/au-yong/davinci-resolve-mcp) | daw | `resolve` | `@status` → `get_resolve_status`, `@projects` → `list_projects`, `@tracks` → `get_track_items`, `@timeline` → `get_timeline_info`
`bandlab` | [BandLab cloud](https://github.com/BerkantACUN/bandlab-mcp) | daw | `bandlab` | `@mixer` → `bandlab_get_mix`
`tsov` | [TSOV](https://github.com/luolianst/tsov) | daw | `tsov` | `@song` → `project_context`
`droplets` | [Simply Droplets](https://github.com/simply-audio/droplets) | daw | `droplets` | `@song` → `get_project_state`, `@transport` → `get_transport`, `@instruments` → `list_instances`
`muser` | [muser](https://github.com/muser-audio/muser) | host | `muser` | `@render` → `audition`, `@instruments` → `list_instruments`, `@effects` → `list_effects`, `@params` → `list_plugin_params`, `@inspect` → `plugin_info`
`hph` | [Headless Plugin Host](https://github.com/cyrillsemenov/headless-plugin-host) | host | `hph` | `@render` → `hph_render`, `@inspect` → `hph_inspect`, `@plugins` → `hph_list`, `@sweep` → `hph_sweep`
`nexus` | [Simply Nexus VST3 CLAP](https://github.com/simply-audio/nexus) | host | `nexus` | `@render` → `render_audio`, `@plugins` → `list_plugins`, `@params` → `list_params`
`sidechain` | [Sidechain VST3 AU](https://github.com/blackwell-systems/mcp-vst-sidechain) | host | `sidechain` | `@measure` → `render_and_measure`, `@tune` → `tune_params`
`carla` | [Carla](https://github.com/agrathwohl/carla-mcp-server) | host | `carla` | `@plugins` → `list_plugins`, `@inspect` → `get_plugin_info`
`audioplugin` | [AudioPlugInMCP](https://github.com/Vybecode-LTD/AudioPlugInMCP) | host | `audioplugin` | `@render` → `batch_render`, `@plugins` → `scan_plugins`, `@compare` → `compare_audio`
`vst3` | [AgentAudio VST3](https://github.com/joshuapointer/vst3-mcp) | host | `vst3` | discover
`plugshell` | [PlugShell](https://github.com/enkerewpo/plugshell) | host | `plugshell` | `@inspect` → `state`, `@params` → `params`, `@render` → `render`
`plugprobe` | [PlugProbe](https://github.com/lucianodato/plugprobe) | host | `plugprobe` | `@inspect` → `inspect`, `@render` → `render`
`vst-presets` | [VST3 parameter snapshots](https://github.com/zapadiot/vstXpresets-mcp) | host | `vst-presets` | `@params` → `vst_list_parameters`
`serum` | [Serum 2](https://github.com/skitse/serum-mcp) | synth | `serum` | `@render` → `audition`, `@search` → `find_reference_presets`, `@inspect` → `describe_preset`
`serum-core` | [Serum 2 editor](https://github.com/Celian-mrc/serum-mcp) | synth | `serum-core` | `@search` → `find_reference_presets`, `@inspect` → `describe_preset`
`vital` | [Vital](https://github.com/mard4/vital-mcp) | synth | `vital` | `@render` → `render_preset`, `@presets` → `list_presets`, `@inspect` → `describe_preset`, `@params` → `get_preset_parameters`, `@compare` → `compare_presets`
`surge` | [Surge XT](https://github.com/RandyNorthrup/surge-xt-mcp) | synth | `surge` | `@inspect` → `describe_patch`, `@presets` → `list_patches`, `@params` → `get_parameter`, `@effects` → `list_effects`
`uhe` | [u-he Diva, Repro, Bazille and Zebra preset libraries](https://github.com/Fannon/u-he-preset-randomizer) | synth | `uhe` | `@instruments` → `list_synths`, `@presets` → `list_presets`, `@search` → `search_presets`, `@inspect` → `explain_preset`
`erra` | [ErraSynth](https://github.com/Erraticer/errasynth) | synth | `erra` | `@instruments` → `list_instances`
`cardinal` | [Cardinal VCV Rack](https://github.com/minimaltek/cardinal-mcp-server) | synth | `cardinal` | `@inspect` → `analyze_patch`
`vcv` | [VCV Rack 2 patch cards](https://github.com/sandraschi/vcv-rack-mcp) | synth | `vcv` | `@inspect` → `show_patch_card`, `@catalog` → `show_catalog_card`
`vcv-live` | [VCV Rack 2 live](https://github.com/kevleyski/vcv-rack-plugin-mcp-server) | synth | `vcv-live` | discover
`synthlab` | [SynthLab modular patches](https://github.com/j0KZ/synthlab-mcp-server) | synth | `synthlab` | `@inspect` → `analyze_patch`, `@catalog` → `list_vcv_modules`
`synth-v` | [Synthesizer V Studio 2](https://github.com/shotarokawade/SV-MCP) | vocal | `synth-v` | `@status` → `get_server_status`, `@song` → `get_project_info`, `@tracks` → `list_tracks`, `@notes` → `get_notes`, `@phonemes` → `get_phonemes`
`synth-v1` | [Synthesizer V 1 bridge](https://github.com/alichicken/sv1-agent-bridge) | vocal | `synth-v1` | discover
`superduper` | [SuperDuper DSP](https://github.com/fortunto2/superduper-dsp) | fx | `superduper` | `@tracks` → `bus_list`, `@spectrum` → `track_spectrum`, `@params` → `plugin_params`
`chroma` | [Chroma Audio catalog](https://github.com/haidood/chroma-audio-mcp) | fx | `chroma` | `@search` → `search_chroma_plugins`, `@inspect` → `get_plugin_details`
`phantom` | [Phantom mixing](https://github.com/fadelabs/phantom) | analysis | `phantom` | `@spectrum` → `analyze_spectrum`, `@loudness` → `analyze_loudness`, `@stereo` → `analyze_stereo`, `@masking` → `analyze_masking`
`stems` | [HTDemucs stems](https://github.com/sandraschi/stems-mcp) | analysis | `stems` | `@separate` → `stems_separate`
`digr` | [Digr sample library](https://github.com/sentinel-protocol-lab/digr) | samples | `digr` | `@search` → `search_samples`, `@tempo` → `search_samples_by_bpm`, `@libraries` → `list_libraries`, `@inspect` → `analyze_sample`
`music21` | [music21 harmony](https://github.com/SimonsonM/music21-mcp) | midi | `music21` | `@key` → `detect_key`, `@chords` → `analyze_chord_progression`, `@inspect` → `analyze_score_file`, `@render` → `render_audio`
`midi-control` | [MIDI control](https://github.com/TheAndrewStaker/mcp-midi-control) | midi | `midi-control` | `@ports` → `list_midi_ports`, `@inspect` → `describe_device`
`muse` | [MCP Muse](https://github.com/alextrzyna/mcp-muse) | midi | `muse` | `@patterns` → `list_patterns`, `@presets` → `list_sounds`
`fm1` | [M-VAVE FM-1](https://github.com/elyal2/synthfm1-mcp) | midi | `fm1` | `@ports` → `list_midi_ports`
`elektron` | [Digitakt Digitone](https://github.com/jamiew/digitakt-digitone-mcp) | midi | `elektron` | `@patterns` → `list_patterns`, `@params` → `list_parameters`, `@samples` → `list_sample_slots`
`rekordbox` | [rekordbox 7 DJ Setbox](https://github.com/tgf-between-your-legs/dj-setbox) | dj | `rekordbox` | `@tracks` → `search_tracks`, `@inspect` → `get_track`, `@playlists` → `list_playlists`, `@grid` → `get_beat_grid`
`pazo` | [Pazo • Arturia instruments, Vital, Surge XT, Trado, Reza, Casal](https://github.com/valongo-audio/pazo) | synth | `pazo` | `@catalog` → `list_catalog`, `@instruments` → `arturia_instruments`, `@presets` → `arturia_presets`, `@params` → `list_arturia_parameters`, `@inspect` → `describe_arturia_preset`, `@compare` → `compare_preset_audio`
`konisynth` | [KoniSynth VST3 and CLAP](https://github.com/k0n1m4k1/KoniSynth) | synth | `konisynth` | `@instances` → `list_instances`, `@params` → `get_parameters`, `@presets` → `list_presets`, `@status` → `control_status`
`vital-harness` | [Vital source build and patch search](https://github.com/romanbelaire/vital-synth-harness) | synth | `vital-harness` | `@inspect` → `describe_patch`, `@params` → `list_parameters`, `@render` → `render_patch`, `@search` → `search_patch_library`
`amorph` | [Artists in DSP Amorph Instrument, FX and MIDI](https://github.com/Artists-in-DSP/amorph-for-agents) | host | `amorph` | `@status` → `get_host_status`, `@measure` → `run_qa_probe`
`analyzer` | [AI Audio Analyzer VST3](https://github.com/DebuNeko233/AI-Audio-Analyzer.vst3) | analysis | `analyzer` | `@status` → `audio_project_status`, `@tracks` → `audio_list_tracks`, `@references` → `audio_list_references`, `@compare` → `audio_compare_reference`
`scythe` | [REAPER Scythe guitar tone and FX](https://github.com/Sezergumus/scythe-mcp) | daw | `scythe` | `@status` → `reaper_ping_and_status`, `@song` → `get_project_state`, `@devices` → `get_track_fx_chain`, `@params` → `inspect_fx_parameters`, `@measure` → `analyze_track_audio`
`cubase-15` | [Cubase Pro 15](https://github.com/XDSK-Phase/cubase-mcp) | daw | `cubase-15` | `@song` → `project_overview`, `@arrangement` → `arrangement_read`, `@search` → `media_search`
`fl-mcp` | [FL Studio controller and audio](https://github.com/Rtur2003/FL-MCP) | daw | `fl-mcp` | `@status` → `fl_status`, `@catalog` → `fl_list`, `@audio` → `fl_audio`
`producer-pal` | [Ableton Live Max for Live Producer Pal](https://github.com/adamjmurray/producer-pal) | daw | `producer-pal` | discover
`cavi` | [Ableton Live Cavi](https://github.com/cavi-ai/ableton-mcp) | daw | `cavi` | `@song` → `get_live_state`, `@overview` → `get_session_orientation`
`magda` | [MAGDA ComposerBench](https://github.com/newmattock/ComposerBench) | daw | `magda` | `@status` → `music_status`, `@capabilities` → `music_capabilities`, `@inspect` → `music_project_inspect`, `@plugins` → `music_device_catalog`, `@presets` → `music_presets`
`synthv-pipe` | [Synthesizer V Studio 2 Lua bridge](https://github.com/MetaMikuAI/SynthV-MCP) | vocal | `synthv-pipe` | `@status` → `get_host_info`, `@song` → `get_project_overview`, `@tracks` → `list_tracks`, `@notes` → `get_track_notes`
`synthv-copilot` | [Synthesizer V Studio Agent Bridge](https://github.com/SynthVCopilot/synthv-agent-bridge) | vocal | `synthv-copilot` | discover
`jam` | [AI Jam Sessions • piano and guitar](https://github.com/mcp-tool-shop-org/ai-jam-sessions) | midi | `jam` | `@measure` → `analyze_audio`, `@songs` → `list_songs`, `@presets` → `list_guitar_voices`, `@inspect` → `get_events_in_measure`
`apc` | [Audio plugin development and validation](https://github.com/sgm-audio/apc-mcp) | tools | `apc` | discover
`betterfl` | [BetterFL MCP Bridge + plugin extensions](https://github.com/BetterInc/mcp-bridge-serum2) | daw | `betterfl` | `@extensions` → `fl_extensions`
`fl-serum` | [Xfer Serum 2 in FL Studio](https://github.com/BetterInc/mcp-bridge-serum2) | synth | `betterfl` | `@params` → `fl_serum_params`, `@presets` → `fl_serum_presets`, `@inspect` → `fl_serum_state`, `@recipes` → `fl_serum_recipes`
`fl-omnisphere` | [Spectrasonics Omnisphere 2 in FL Studio](https://github.com/BetterInc/mcp-bridge-omnisphere) | synth | `betterfl` | `@search` → `fl_omnisphere_search`, `@params` → `fl_omnisphere_params`, `@inspect` → `fl_omnisphere_state`
`fl-fabfilter` | [FabFilter Pro-Q 3/4, Pro-C 2, Pro-L 2, Pro-R, Pro-MB, Pro-DS, Pro-G, Saturn 2, Timeless 3, Volcano 3, Twin in FL Studio](https://github.com/BetterInc/mcp-bridge-fabfilter2) | fx | `betterfl` | `@plugins` → `fl_fabfilter_list`, `@params` → `fl_fabfilter_params`, `@presets` → `fl_fabfilter_presets`, `@inspect` → `fl_fabfilter_state`
`fl-playbox` | [Native Instruments Playbox in FL Studio](https://github.com/BetterInc/mcp-bridge-playbox) | synth | `betterfl` | `@search` → `fl_playbox_search`, `@chords` → `fl_playbox_chords`, `@inspect` → `fl_playbox_state`
`fl-newtone` | [Image-Line Newtone in FL Studio](https://github.com/BetterInc/mcp-bridge-newtone) | vocal | `betterfl` | `@notes` → `fl_newtone_notes`, `@inspect` → `fl_newtone_state`, `@render` → `fl_newtone_render`
`fl-toxic` | [Image-Line Toxic Biohazard in FL Studio](https://github.com/BetterInc/mcp-bridge-toxic-biohazard) | synth | `betterfl` | `@presets` → `fl_toxic_presets`, `@inspect` → `fl_toxic_state`
`mcpsynth` | [McpSynth VST3 and CLAP](https://github.com/MomoPewpew/McpSynth) | synth | `mcpsynth` | `@presets` → `list_presets`, `@validate` → `validate_patch`, `@render` → `render_batch`, `@match` → `match_audio`
`zederia` | [Zederia wavetable synth](https://github.com/LesToqz/zederia) | synth | `zederia` | discover
`smelter` | [Smelter VST3 and CLAP](https://github.com/smeltersynth/smelter) | synth | `smelter` | discover
`noryn` | [Noryn synth and drum kits](https://github.com/stevenmcsorley/noryn) | synth | `noryn` | `@drums` → `drums`, `@studio` → `studio`
`midimcp` | [MidiMCP • Serum 2 and FL Studio](https://github.com/vladvrx/MidiMCP) | synth | `midimcp` | `@inspect` → `serum_describe_preset`, `@notes` → `midi_inspect`, `@compare` → `audio_compare`
`soko` | [Audio Plugin Soko-kun VST3, CLAP, LV2 and AU search](https://github.com/AllegroMoltoV/audio-plugin-soko-kun) | tools | `soko` | `@search` → `search_plugins`, `@inspect` → `get_plugin`
`vst-view` | [VST View native plugin editors](https://github.com/TLBtianhu/vst-view) | host | `vst-view` | `@plugins` → `vst_list_plugins`, `@effects` → `vst_list_fx`, `@render` → `vst_render`
`plugindyno` | [Plugin Dyno](https://github.com/asterix-sh/plugindyno) | analysis | `plugindyno` | `@plugins` → `list_plugins`, `@inspect` → `describe_plugin`, `@report` → `read_report`
`analyzer-cli` | [Plugin Analyzer VST3 AU AAX](https://github.com/Hikari-Tsai/plugin-analyzer) | analysis | `analyzer-cli` | `@measure` → `instance_measure`
`clearing` | [CLEARING EQ for Logic Pro AU](https://github.com/robcawley/clearing) | fx | `clearing` | `@tracks` → `list_tracks`, `@roles` → `list_roles`, `@suggestions` → `get_suggestions`
`piapro` | [Piapro Studio V4X VSQX (archived experiment)](https://github.com/Parumezatizu/piapro-v4x-mcp) | vocal | `piapro` | `@instruments` → `list_instruments`, `@presets` → `list_instrument_presets`, `@voices` → `list_voicebanks`, `@render` → `render_vocal`
`waveform` | [Tracktion Waveform 13](https://github.com/jarmstrong158/waveform-MCP) | daw | `waveform` | `@inspect` → `edit_inspect`, `@clips` → `clip_list`
`studio-pro` | [Studio Pro 8 and Studio One snapshot bridge](https://github.com/luvdoping/studio-pro-mcp) | daw | `studio-pro` | `@song` → `live_mix_snapshot`, `@compare` → `audio_compare_windows`
`dada-vibe` | [Dada Vibe Connector (commercial native companion)](https://github.com/dadavibe/dada-vibe-connector) | daw | `dada-vibe` | discover
`bitwig-agent` | [Bitwig Studio 6 agent bridge](https://github.com/zkyron-de/agent-bridge-for-bitwig) | daw | `bitwig-agent` | `@status` → `bitwig_status`, `@notes` → `bitwig_read_clip`, `@search` → `bitwig_browser_search`
`mixbridge` | [MixBridge VST3 in Bitwig and Ableton](https://github.com/rkkmkkfx/MixBridge) | analysis | `mixbridge` | discover
`livebridge` | [LiveBridge for Ableton Live](https://github.com/valentijnh/livebridge-ableton-mcp) | daw | `livebridge` | `@status` → `live_status`, `@catalog` → `live_discover`, `@params` → `live_plugin_param_map`, `@presets` → `live_plugin_preset_files`
`live-ears` | [Live Ears for Max for Live](https://github.com/o0509daiki-jpg/live-ears) | analysis | `live-ears` | `@catalog` → `live_ears_list`
`live-monitor` | [Ableton audio monitor](https://github.com/hongye489/ableton-audio-monitor-mcp) | analysis | `live-monitor` | `@status` → `monitor_status`
`live-studio` | [Ableton Studio](https://github.com/cedrati/ableton-studio-mcp) | daw | `live-studio` | `@song` → `get_session_info`, `@snapshot` → `get_session_snapshot`, `@tracks` → `get_track_info`
`live-mind` | [Ableton Mind](https://github.com/Pantani/ableton-mind) | daw | `live-mind` | `@song` → `session_snapshot`, `@compare` → `session_diff`
`live-notation` | [Ableton Live notation and A/B](https://github.com/wstierhout/ableton-live-mcp) | daw | `live-notation` | `@notes` → `read_clip_notation`, `@compare` → `compare_audio_files`, `@measure` → `analyze_audio_file`
`live-rack` | [Ultimate Ableton MCP • Serum 2 and racks](https://github.com/nafianjaaay/ultimate-ableton-mcp) | daw | `live-rack` | `@search` → `search_sample_index`, `@inspect` → `analyze_serum2_patch`
`syncfl` | [SyncFL for FL Studio](https://github.com/ALX-CODE/SyncFL-MCP) | daw | `syncfl` | `@status` → `fl_connection_status`, `@song` → `fl_session_inspect`, `@tempo` → `fl_audio_bpm`
`fl-mix` | [FL Studio mix diagnostics](https://github.com/rosasynthesiz/flstudio-mcp) | daw | `fl-mix` | `@tempo` → `fl_get_tempo`, `@song` → `fl_get_project_state`, `@mixer` → `fl_get_mixer_state`
`reaper-plugins` | [REAPER plugin inventory](https://github.com/xDarkzx/Reaper-MCP) | daw | `reaper-plugins` | `@song` → `project_get_overview`, `@plugins` → `fx_list_installed`, `@instruments` → `get_track_instruments`
`logic-bridge` | [Logic Pro project and plug-in inspector](https://github.com/MongLong0214/logic-pro-mcp) | daw | `logic-bridge` | `@plugins` → `logic_plugins`
`aura` | [AURA headless DAW](https://github.com/knobo/aura-daw) | daw | `aura` | `@song` → `get_project_state`, `@meters` → `read_meters`, `@status` → `get_job_status`
`kabelsalat` | [Kabelsalat live audio and MIDI wiring](https://github.com/ssalentin/kabelsalat) | host | `kabelsalat` | `@listen` → `listen_master`
`snappysnap` | [SnappySnap snapshots and hosted plugin control](https://electricsmudge.com/mcp-guide) | host | `snappysnap` | `@inspect` → `get_loaded_plugin_info`, `@snapshots` → `list_snapshots`
`pam` | [MAP Audio PAM](https://map.audio/developers) | synth | `pam` | discover
`mfx` | [MAP Audio MFX](https://map.audio/developers) | fx | `mfx` | discover
`space-dust` | [Space Dust Synthesizer](https://github.com/jwang47/Space_Dust_Synthesizer_MCP) | synth | `space-dust` | `@params` → `list_parameters`, `@presets` → `list_presets`, `@inspect` → `read_preset`, `@current` → `read_current_sound`
`valis` | [Valis virtual analog editor](https://github.com/danja/valis) | synth | `valis` | discover
`band-drums` | [Drummer • EZdrummer 3 or GM](https://github.com/erodriguez-studio/music-production-mcp) | midi | `band-drums` | `@map` → `drums_map`
`band-bass` | [Bassist • EZbass and bass instrument ranges](https://github.com/erodriguez-studio/music-production-mcp) | midi | `band-bass` | `@map` → `bass_map`
`band-keys` | [Keyboardist • EZkeys and piano parts](https://github.com/erodriguez-studio/music-production-mcp) | midi | `band-keys` | `@map` → `keys_map`, `@perform` → `keys_perform`
`band-guitar` | [Guitarist • tunings and tab](https://github.com/erodriguez-studio/music-production-mcp) | midi | `band-guitar` | `@map` → `guitar_map`
`band-vocals` | [Vocalist • harmony and vocal melody parts](https://github.com/erodriguez-studio/music-production-mcp) | midi | `band-vocals` | `@map` → `vocal_map`
`band-analyze` | [Single-instrument audio to MIDI](https://github.com/erodriguez-studio/music-production-mcp) | analysis | `band-analyze` | `@measure` → `audio_analyze`
`band-studio` | [Music Production Toolkit • Studio Pro 8](https://github.com/erodriguez-studio/music-production-mcp) | daw | `band-studio` | `@notes` → `fender_read_midi`
`fm1-lab` | [FM-1 Workbench hardware editor](https://github.com/thegiantsnail/fm1-workbench-public) | midi | `fm1-lab` | `@status` → `fm1_status`, `@inspect` → `fm1_read_voice`, `@preset` → `fm1_read_preset`
`powerwave` | [PowerWave macOS vocal chain and mixer](https://github.com/kitze/powerwave) | host | `powerwave` | discover
`daw-agent` | [DAW Agent MCP plugin shell for Logic Pro](https://github.com/Jest-Test-Team/DAW-Plugin-MCP) | host | `daw-agent` | discover
`soundbed` | [Soundbed ambient synthesis](https://github.com/shimco/soundbed) | synth | `soundbed` | `@presets` → `list_presets`, `@inspect` → `get_preset`, `@render` → `render_soundbed`
`pluginbridge` | [PluginBridge wrapper (check instance port)](https://github.com/MadeByAdi/pluginbridge) | host | `pluginbridge` | `@plugins` → `list_plugins`, `@instances` → `list_instances`, `@search` → `search_param`, `@params` → `get_params`, `@measure` → `get_analysis`
`canwesynth` | [CanWeSynth instrument files](https://github.com/Zacxxx/canwesynth) | synth | `canwesynth` | `@instruments` → `instrument_list`, `@inspect` → `instrument_read`, `@check` → `instrument_validate`
`pedaleira` | [Pedaleira guitar tones](https://github.com/TheIcarusWings/pedaleira) | fx | `pedaleira` | `@catalog` → `tone_describe_capabilities`, `@render` → `tone_render`
`vocalsynth` | [VocalSynth with DiffSinger and RVC](https://github.com/edukmx/vocal-synth) | vocal | `vocalsynth` | `@status` → `vocalsynth_status`, `@voices` → `vocalsynth_list_voices`
`silverwave` | [SilverWave live coding and patterns](https://github.com/jxoesneon/silverwave) | synth | `silverwave` | `@check` → `validate_syntax`, `@inspect` → `query_pattern_arc`
`ghostwrite` | [GhostWrite drum sequencer](https://github.com/DimosAndronoudis/GhostWrite) | midi | `ghostwrite` | `@song` → `get_state`, `@styles` → `list_styles`, `@grid` → `grid_language`
`berry` | [Berry vocal plugin companion](https://github.com/ottiwroteit/berry-plugin) | vocal | `berry` | `@song` → `get_berry_session_state`, `@library` → `list_sonic_memories`
`meierduo` | [Meierduo Tune (Windows VST3 capture or Cubase ARA)](https://github.com/meierduo1/Meierduo-Tune) | vocal | `meierduo` | `@instances` → `list_instances`, `@clips` → `list_clips`, `@notes` → `read_notes`, `@pitch` → `read_f0`, `@status` → `clip_status`
`sso-kiwi-3p` | [Smooth Synth Operator • Kiwi-3P hardware](https://github.com/Helge666/smooth-synth-operator) | midi | `sso-kiwi-3p` | `@inspect` → `synth_info`, `@presets` → `list_presets`, `@sound` → `get_sound`
`sso-kiwisix` | [Smooth Synth Operator • KiwiSix hardware](https://github.com/Helge666/smooth-synth-operator) | midi | `sso-kiwisix` | `@inspect` → `synth_info`, `@presets` → `list_presets`, `@sound` → `get_sound`
`sso-hawk-800` | [Smooth Synth Operator • Hawk-800 hardware](https://github.com/Helge666/smooth-synth-operator) | midi | `sso-hawk-800` | `@inspect` → `synth_info`, `@presets` → `list_presets`, `@sound` → `get_sound`
`acid-circuit` | [Acid Circuit standalone app only (requires MCP 2026-07-28)](https://github.com/Shuichi346/Techno-music-plugins) | synth | `acid-circuit` | discover
`audiorouter` | [AudioRouter for Windows • local client permissions](https://github.com/MrDesjardins/audiorouter) | tools | `audiorouter` | `@sessions` → `list_sessions`, `@devices` → `list_devices`
`soon-link` | [Soon Link Pro routing for Windows](https://github.com/akamstsu/Soon-Link-Pro) | tools | `soon-link` | `@routing` → `get_routing_state`
`svix` | [SVIXAGENT for Synthesizer V and Instrument X](https://github.com/Akunda123/SVIXAGENT) | vocal | `svix` | `@score` → `sv_omr_image`
`vwa` | [Better Vocaloid Workflow Assistant • score tools](https://github.com/Transilent/Better-Vocaloid-Workflow-Assistant) | vocal | `vwa` | `@status` → `get_diagnostics`, `@projects` → `list_projects`, `@song` → `get_project_summary`
`vcv-models` | [VCV Rack MCP live models and patches](https://github.com/ColonelKernel/vcv-rack-mcp) | synth | `vcv-models` | `@instances` → `list_rack_instances`, `@status` → `get_rack_status`, `@catalog` → `list_installed_models`, `@inspect` → `describe_patch`
`sv-sharp` | [Synthesizer V Sharp • SVP files](https://github.com/HertaTeam/Synthesizer-V-Sharp-MCP) | vocal | `sv-sharp` | `@voices` → `list_voices`, `@song` → `read_song`, `@status` → `app_status`
`cardinal-osc` | [Cardinal modular via OSC](https://github.com/akx/cardinal-mcp) | synth | `cardinal-osc` | `@catalog` → `get_available_modules`, `@devices` → `get_modules`, `@inputs` → `get_module_inputs`, `@outputs` → `get_module_outputs`
`juce-osc` | [MCP Synth Controller for JUCE and OSC](https://github.com/TYLERSFOSTER/MCPSynthController) | synth | `juce-osc` | discover
`surge-print` | [Surge XT headless render and VST presets](https://github.com/redsquidleader/surge-xt-mcp) | synth | `surge-print` | `@params` → `list_parameters`, `@inspect` → `get_parameter`, `@info` → `get_plugin_info`, `@cc` → `list_cc_names`, `@render` → `render_note`, `@chord` → `render_chord`
`sv-mac` | [Synthesizer V Studio 2 Pro macOS Lua server](https://github.com/miyabisun/synthv-server) | vocal | `sv-mac` | `@status` → `synthv_status`, `@song` → `synthv_get_project`, `@tracks` → `synthv_list_tracks`, `@notes` → `synthv_get_notes`, `@params` → `synthv_get_parameter`
`sv-copilot` | [SVCopilot • local Lua execution, review scripts first](https://github.com/Criogaid/SVCopilot) | vocal | `sv-copilot` | discover
`sv-lhai` | [LHai Synthesizer V live Lua bridge](https://github.com/ppzbr/lh-synthv-mcp) | vocal | `sv-lhai` | `@status` → `synthv_live_status`, `@version` → `synthv_live_version`, `@song` → `synthv_live_state`
`sv-akd` | [AKDAgent for Synthesizer V](https://github.com/littleclock2/AKDAgent-Plugin) | vocal | `sv-akd` | `@status` → `akdagent_status`, `@skill` → `akdagent_read_workflow`, `@reference` → `akdagent_read_reference`
`sv-assistant` | [Synthesizer V 2 Pro tuning assistant](https://github.com/blockshy/synthv-assistant) | vocal | `sv-assistant` | `@status` → `status`, `@song` → `get_project`, `@focus` → `get_selection`, `@params` → `get_parameter_catalog`
`bespoke` | [Bespoke Synth patch and plugin inspection](https://github.com/adamribaudo/bespoke-mcp) | synth | `bespoke` | `@status` → `ping`, `@inspect` → `dump_patch`, `@devices` → `list_modules`, `@plugins` → `list_plugins`, `@params` → `get_plugin_parameters`
`postfader` | [FL Studio PostFader • configure its MIDI endpoint](https://github.com/synopsys0/postfader-fl-studio-mcp) | daw | `postfader` | `@status` → `session_get_capabilities`, `@song` → `project_get_summary`, `@tracks` → `mixer_list_tracks`, `@plugins` → `plugin_list_loaded`, `@params` → `plugin_list_parameters`, `@notes` → `piano_roll_read_notes`
`logician` | [Logician for Logic Pro • health check creates MIDI ports](https://github.com/BanneBanning/logician-mcp) | daw | `logician` | discover
`reaper-twelve` | [TwelveTake REAPER • groups and stem rendering](https://github.com/TwelveTake-Studios/reaper-mcp) | daw | `reaper-twelve` | `@song` → `get_project_summary`, `@tracks` → `get_all_tracks`, `@params` → `get_fx_params`, `@presets` → `get_fx_presets`, `@meter` → `get_track_peak`, `@render` → `render_stems`
`unidaw` | [UniDAW Linux VST3 and LV2](https://github.com/unihad/unidaw) | daw | `unidaw` | `@catalog` → `unidaw_ops`
`soniq` | [Soniq Max for Live VST wrapper](https://github.com/enkerewpo/soniq) | host | `soniq` | `@inspect` → `read_vst_schema`, `@params` → `read_vst_params`
`live-jt` | [Ableton Live project and workflow checks](https://github.com/jterratsdev/ableton-live-mcp) | daw | `live-jt` | `@status` → `ableton_get_status`, `@song` → `ableton_get_project`, `@risk` → `ableton_list_risk_policy`, `@plans` → `ableton_list_workflow_plans`
`reaper-ab` | [REAPER offline projects and live mixing](https://github.com/SarutobiSasuke8/reaper-mcp) | daw | `reaper-ab` | `@catalog` → `reaper_describe`, `@inspect` → `reaper_get`, `@measure` → `reaper_analyze`
`cubase-tw` | [Trackwright MIDI Remote for Cubase 15+](https://github.com/impalah/trackwright) | daw | `cubase-tw` | `@status` → `cubase_status`, `@song` → `cubase_get_project`, `@tracks` → `cubase_list_tracks`, `@focus` → `cubase_get_selected_channel`, `@plugins` → `cubase_list_available_plugins`, `@params` → `cubase_list_parameters`
`live-worm` | [Gabriel Worm Ableton MCP Server for Windows](https://github.com/ntworm/ableton-mcp-server) | daw | `live-worm` | `@song` → `get_session_overview`, `@tracks` → `get_track_list`, `@devices` → `get_device_list`, `@params` → `list_device_params`, `@notes` → `get_clip_notes`
`air` | [Planetary air VST3 • Windows companion](https://air.planetary.music/manual) | synth | `air` | `@instances` → `list_instances`
`rackwright` | [Rackwright offline VST3 effects (paid, Windows)](https://tavlas.xyz/rackwright) | host | `rackwright` | `@status` → `rack_status`, `@plugins` → `find_plugins`, `@params` → `plugin_controls`, `@measure` → `measure_audio`, `@compare` → `compare_audio`, `@render` → `process_audio`
`fl-tw` | [Trackwright FLP inspector (paid, Windows)](https://tavlas.xyz/trackwright) | daw | `fl-tw` | `@status` → `flp_status`, `@song` → `read_project`, `@mixer` → `read_mixer`, `@arrangement` → `read_arrangement`, `@notes` → `read_notes`
`pw-serum-1` | [Presetwright Serum 1 (paid, Windows)](https://tavlas.xyz/serum-1) | synth | `pw-serum-1` | `@status` → `serum_status`, `@params` → `list_parameters`, `@inspect` → `read_preset`, `@search` → `search_presets`, `@tables` → `list_wavetables`, `@render` → `preview_preset`
`pw-serum-2` | [Presetwright Serum 2 (paid, Windows)](https://tavlas.xyz/) | synth | `pw-serum-2` | `@status` → `serum_status`, `@params` → `list_parameters`, `@inspect` → `read_preset`, `@search` → `search_presets`, `@tables` → `list_wavetables`, `@render` → `preview_preset`
`pw-vital` | [Presetwright Vital (paid, Windows)](https://tavlas.xyz/vital) | synth | `pw-vital` | `@status` → `vital_status`, `@params` → `list_controls`, `@inspect` → `read_preset`, `@search` → `search_library`, `@compare` → `compare_presets`, `@render` → `preview_preset`
`groovewright` | [Groovewright for Serum and Vital (paid, Windows)](https://tavlas.xyz/groovewright) | midi | `groovewright` | `@status` → `midi_status`, `@notes` → `read_midi`, `@song` → `show_song`, `@search` → `find_sounds`
`midiflow` | [midiflow pro • MIDI to VST3 and AU on Mac](https://www.midiflow.pro/) | host | `midiflow` | discover
