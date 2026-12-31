# DAW and plugin MCP directory

Search with `vstudio catalog cubase` or `vstudio catalog 'synth presets'`. Generate a local configuration with `vstudio config ID`. Use upstream installation instructions, review the real executable and allow selected tools. Then run `vstudio probe ID`. Use `@song`, `@tracks` and other aliases inside module calls. Arguments retain upstream units and names.

**These are integration profiles, not bundled servers or a list of passed tests.** LOCAL means supply the executable or interpreter yourself. An empty mapping means discovery only. Check [local testing](modules.md), [DAW setup](daws.md) and upstream versions. No profile grants access.

Module | Target and upstream | Type | Capability → tool
---|---|---|---
`ableton` | [Ableton Live](https://github.com/ahujasid/ableton-mcp) | daw | `@song` → `get_session_info`, `@tracks` → `get_track_info`, `@notes` → `get_clip_notes`, `@params` → `get_device_parameters`, `@arrangement` → `get_arrangement_clips`, `@version` → `get_remote_script_info`
`live-ear` | [Ableton Live Ear](https://github.com/buntec/live-mcp) | daw | `@song` → `session`, `@notes` → `read_clip`, `@params` → `device_parameters`, `@measure` → `analyze_file`
`live-extension` | [Ableton Live Extension](https://github.com/ulm0/ableton-live-mcp) | daw | `@tracks` → `track_get`, `@render` → `render_track_audio`
`live-vital` | [Ableton Live + Vital](https://github.com/ok2ju/ableton-mcp) | daw | `@song` → `get_set_overview`, `@notes` → `read_notes`, `@params` → `read_device`, `@samples` → `list_samples`
`live-extended` | [Ableton Live Extended](https://github.com/staminna/ableton-mcp-extended) | daw | `@tracks` → `get_track_info`, `@mixer` → `get_mixer`, `@version` → `get_remote_script_info`
`fl` | [FL Studio live](https://github.com/DylanCop/fl-studio-mcp) | daw | `@song` → `fl_status`, `@tracks` → `fl_playlist_tracks`, `@mixer` → `fl_mixer_overview`, `@plugins` → `fl_plugins_overview`, `@params` → `fl_plugin_params`, `@notes` → `fl_read_piano_roll`, `@channels` → `fl_channels_overview`, `@patterns` → `fl_patterns_overview`
`fl-files` | [FL Studio FLP offline + live](https://github.com/dawhubapp/flstudio-mcp) | daw | `@offline` → `offline_execute`, `@live` → `live_execute`
`cubase` | [Cubase 16 Project Plug-in](https://github.com/johannhartmann/cubase-mcp) | daw | `@song` → `project_overview`, `@tracks` → `find_tracks`, `@notes` → `get_notes`, `@params` → `get_plugin_params`, `@chords` → `get_chords_and_keys`, `@devices` → `get_inserts`, `@plugins` → `list_plugins`
`cubase-mcu` | [Cubase and Live MIDI Remote](https://github.com/yokadeeds-dev/yoka-cubase-mcp) | daw | `@song` → `get_daw_state`, `@tracks` → `list_tracks`, `@plugins` → `get_active_plugin`
`logic` | [Logic Pro Conductor](https://github.com/ion-cascade/conductor) | daw | `@presets` → `list_alchemy_presets`
`logic-pro` | [Logic Pro](https://github.com/koltyj/logic-pro-mcp) | daw | `@tracks` → `logic_tracks`
`reaper` | [REAPER](https://github.com/shiehn/total-reaper-mcp) | daw | `@song` → `get_project_snapshot`, `@notes` → `midi_read_notes`, `@plugins` → `list_installed_fx`, `@devices` → `inspect_track_fx`
`reaper-fx` | [REAPER FX](https://github.com/T-Rzeznik/reaper-mcp) | daw | `@status` → `reaper_ping`, `@plugins` → `reaper_list_installed_fx`
`reaper-mix` | [REAPER mixing](https://github.com/mthines/reaper-mcp) | daw | `@catalog` → `list_tool_categories`
`bitwig` | [Bitwig Studio 6](https://github.com/LogicCuteGuy/bitwig-mcp) | daw | `@song` → `bitwig_snapshot`, `@catalog` → `bitwig_describe`
`pro-tools` | [Avid Pro Tools](https://github.com/BlueElevatorProductions/protools-mcp) | daw | `@song` → `get_session_info`, `@tracks` → `get_track_list`, `@markers` → `get_markers`, `@clips` → `get_clips_in_range`
`studio-one` | [PreSonus Studio One](https://github.com/NeanderthalMan/studio-one-mcp) | daw | `@status` → `live_status`, `@projects` → `song_list`, `@song` → `song_read`
`fender` | [Fender Studio Pro](https://github.com/dev-universe/fender-studio-pro-mcp) | daw | `@song` → `host_status`, `@tracks` → `tracks_list`, `@catalog` → `operations_list`
`garageband` | [GarageBand macOS](https://github.com/garageband-mcp/garageband-mcp) | daw | `@projects` → `list_documents`, `@inspect` → `inspect_file`
`cakewalk` | [Cakewalk Next](https://github.com/x7-u/cakewalk-next-mcp) | daw | `@projects` → `next_list_projects`, `@song` → `next_read_project`, `@ports` → `next_list_midi_ports`
`renoise` | [Renoise OSC](https://github.com/zakhap/renoise-mcp) | daw | `@write` → `set_note`, `@tempo` → `set_bpm`
`ardour` | [Ardour](https://github.com/raibid-entertainment/ardour-mcp) | daw | discover
`lmms` | [LMMS](https://github.com/ZipseLu/lmms-mcp) | daw | `@song` → `get_project`, `@tracks` → `get_track`, `@notes` → `get_notes`, `@plugins` → `plugin_inventory_status`, `@presets` → `list_presets`
`audacity` | [Audacity 4](https://github.com/xDarkzx/Audacity4-MCP) | daw | `@presets` → `list_effect_presets`
`resolve` | [DaVinci Resolve timeline](https://github.com/au-yong/davinci-resolve-mcp) | daw | `@status` → `get_resolve_status`, `@projects` → `list_projects`, `@tracks` → `get_track_items`, `@timeline` → `get_timeline_info`
`bandlab` | [BandLab cloud](https://github.com/BerkantACUN/bandlab-mcp) | daw | `@mixer` → `bandlab_get_mix`
`tsov` | [TSOV](https://github.com/luolianst/tsov) | daw | `@song` → `project_context`
`droplets` | [Simply Droplets](https://github.com/simply-audio/droplets) | daw | `@song` → `get_project_state`, `@transport` → `get_transport`, `@instruments` → `list_instances`
`muser` | [muser](https://github.com/muser-audio/muser) | host | `@render` → `audition`, `@instruments` → `list_instruments`, `@effects` → `list_effects`, `@params` → `list_plugin_params`, `@inspect` → `plugin_info`
`hph` | [Headless Plugin Host](https://github.com/cyrillsemenov/headless-plugin-host) | host | `@render` → `hph_render`, `@inspect` → `hph_inspect`, `@plugins` → `hph_list`, `@sweep` → `hph_sweep`
`nexus` | [Simply Nexus VST3 CLAP](https://github.com/simply-audio/nexus) | host | `@render` → `render_audio`, `@plugins` → `list_plugins`, `@params` → `list_params`
`sidechain` | [Sidechain VST3 AU](https://github.com/blackwell-systems/mcp-vst-sidechain) | host | `@measure` → `render_and_measure`, `@tune` → `tune_params`
`carla` | [Carla](https://github.com/agrathwohl/carla-mcp-server) | host | `@plugins` → `list_plugins`, `@inspect` → `get_plugin_info`
`audioplugin` | [AudioPlugInMCP](https://github.com/Vybecode-LTD/AudioPlugInMCP) | host | `@render` → `batch_render`, `@plugins` → `scan_plugins`, `@compare` → `compare_audio`
`vst3` | [AgentAudio VST3](https://github.com/joshuapointer/vst3-mcp) | host | discover
`plugshell` | [PlugShell](https://github.com/enkerewpo/plugshell) | host | `@inspect` → `state`, `@params` → `params`, `@render` → `render`
`plugprobe` | [PlugProbe](https://github.com/lucianodato/plugprobe) | host | `@inspect` → `inspect`, `@render` → `render`
`vst-presets` | [VST3 parameter snapshots](https://github.com/zapadiot/vstXpresets-mcp) | host | `@params` → `vst_list_parameters`
`serum` | [Serum 2](https://github.com/skitse/serum-mcp) | synth | `@render` → `audition`, `@search` → `find_reference_presets`, `@inspect` → `describe_preset`
`serum-core` | [Serum 2 editor](https://github.com/Celian-mrc/serum-mcp) | synth | `@search` → `find_reference_presets`, `@inspect` → `describe_preset`
`vital` | [Vital](https://github.com/mard4/vital-mcp) | synth | `@render` → `render_preset`, `@presets` → `list_presets`, `@inspect` → `describe_preset`, `@params` → `get_preset_parameters`
`surge` | [Surge XT](https://github.com/RandyNorthrup/surge-xt-mcp) | synth | `@inspect` → `describe_patch`, `@presets` → `list_patches`, `@params` → `get_parameter`, `@effects` → `list_effects`
`uhe` | [u-he Diva, Repro, Bazille and Zebra preset libraries](https://github.com/Fannon/u-he-preset-randomizer) | synth | `@instruments` → `list_synths`, `@presets` → `list_presets`, `@search` → `search_presets`, `@inspect` → `explain_preset`
`erra` | [ErraSynth](https://github.com/Erraticer/errasynth) | synth | `@instruments` → `list_instances`
`cardinal` | [Cardinal VCV Rack](https://github.com/minimaltek/cardinal-mcp-server) | synth | `@inspect` → `analyze_patch`
`vcv` | [VCV Rack 2 patch cards](https://github.com/sandraschi/vcv-rack-mcp) | synth | `@inspect` → `show_patch_card`, `@catalog` → `show_catalog_card`
`vcv-live` | [VCV Rack 2 live](https://github.com/kevleyski/vcv-rack-plugin-mcp-server) | synth | discover
`synthlab` | [SynthLab modular patches](https://github.com/j0KZ/synthlab-mcp-server) | synth | `@inspect` → `analyze_patch`, `@catalog` → `list_vcv_modules`
`synth-v` | [Synthesizer V Studio 2](https://github.com/shotarokawade/SV-MCP) | vocal | `@status` → `get_server_status`, `@song` → `get_project_info`, `@tracks` → `list_tracks`, `@notes` → `get_notes`, `@phonemes` → `get_phonemes`
`synth-v1` | [Synthesizer V 1 bridge](https://github.com/alichicken/sv1-agent-bridge) | vocal | discover
`superduper` | [SuperDuper DSP](https://github.com/fortunto2/superduper-dsp) | fx | `@tracks` → `bus_list`, `@spectrum` → `track_spectrum`, `@params` → `plugin_params`
`chroma` | [Chroma Audio catalog](https://github.com/haidood/chroma-audio-mcp) | fx | `@search` → `search_chroma_plugins`, `@inspect` → `get_plugin_details`
`phantom` | [Phantom mixing](https://github.com/fadelabs/phantom) | analysis | `@spectrum` → `analyze_spectrum`, `@loudness` → `analyze_loudness`, `@stereo` → `analyze_stereo`, `@masking` → `analyze_masking`
`stems` | [HTDemucs stems](https://github.com/sandraschi/stems-mcp) | analysis | `@separate` → `stems_separate`
`digr` | [Digr sample library](https://github.com/sentinel-protocol-lab/digr) | samples | `@search` → `search_samples`, `@tempo` → `search_samples_by_bpm`, `@libraries` → `list_libraries`, `@inspect` → `analyze_sample`
`music21` | [music21 harmony](https://github.com/SimonsonM/music21-mcp) | midi | `@key` → `detect_key`, `@chords` → `analyze_chord_progression`, `@inspect` → `analyze_score_file`, `@render` → `render_audio`
`midi-control` | [MIDI control](https://github.com/TheAndrewStaker/mcp-midi-control) | midi | `@ports` → `list_midi_ports`, `@inspect` → `describe_device`
`muse` | [MCP Muse](https://github.com/alextrzyna/mcp-muse) | midi | `@patterns` → `list_patterns`, `@presets` → `list_sounds`
`fm1` | [M-VAVE FM-1](https://github.com/elyal2/synthfm1-mcp) | midi | `@ports` → `list_midi_ports`
`elektron` | [Digitakt Digitone](https://github.com/jamiew/digitakt-digitone-mcp) | midi | `@patterns` → `list_patterns`, `@params` → `list_parameters`, `@samples` → `list_sample_slots`
`rekordbox` | [rekordbox 7 DJ Setbox](https://github.com/tgf-between-your-legs/dj-setbox) | dj | `@tracks` → `search_tracks`, `@inspect` → `get_track`, `@playlists` → `list_playlists`, `@grid` → `get_beat_grid`
`pazo` | [Pazo • Arturia instruments, Vital, Surge XT, Trado, Reza, Casal](https://github.com/valongo-audio/pazo) | synth | `@catalog` → `list_catalog`, `@instruments` → `arturia_instruments`, `@presets` → `arturia_presets`, `@params` → `list_arturia_parameters`, `@inspect` → `describe_arturia_preset`, `@compare` → `compare_preset_audio`
`konisynth` | [KoniSynth VST3 and CLAP](https://github.com/k0n1m4k1/KoniSynth) | synth | `@instances` → `list_instances`, `@params` → `get_parameters`, `@presets` → `list_presets`, `@status` → `control_status`
`vital-harness` | [Vital source build and patch search](https://github.com/romanbelaire/vital-synth-harness) | synth | `@inspect` → `describe_patch`, `@params` → `list_parameters`, `@render` → `render_patch`, `@search` → `search_patch_library`
`amorph` | [Artists in DSP Amorph Instrument, FX and MIDI](https://github.com/Artists-in-DSP/amorph-for-agents) | host | `@status` → `get_host_status`, `@measure` → `run_qa_probe`
`analyzer` | [AI Audio Analyzer VST3](https://github.com/DebuNeko233/AI-Audio-Analyzer.vst3) | analysis | `@status` → `audio_project_status`, `@tracks` → `audio_list_tracks`, `@references` → `audio_list_references`, `@compare` → `audio_compare_reference`
`scythe` | [REAPER Scythe guitar tone and FX](https://github.com/Sezergumus/scythe-mcp) | daw | `@status` → `reaper_ping_and_status`, `@song` → `get_project_state`, `@devices` → `get_track_fx_chain`, `@params` → `inspect_fx_parameters`, `@measure` → `analyze_track_audio`
`cubase-15` | [Cubase Pro 15](https://github.com/XDSK-Phase/cubase-mcp) | daw | `@song` → `project_overview`, `@arrangement` → `arrangement_read`, `@search` → `media_search`
`fl-mcp` | [FL Studio controller and audio](https://github.com/Rtur2003/FL-MCP) | daw | `@status` → `fl_status`, `@catalog` → `fl_list`, `@audio` → `fl_audio`
`producer-pal` | [Ableton Live Max for Live Producer Pal](https://github.com/adamjmurray/producer-pal) | daw | discover
`cavi` | [Ableton Live Cavi](https://github.com/cavi-ai/ableton-mcp) | daw | `@song` → `get_live_state`, `@overview` → `get_session_orientation`
`magda` | [MAGDA ComposerBench](https://github.com/newmattock/ComposerBench) | daw | `@status` → `music_status`, `@capabilities` → `music_capabilities`, `@inspect` → `music_project_inspect`, `@plugins` → `music_device_catalog`, `@presets` → `music_presets`
`synthv-pipe` | [Synthesizer V Studio 2 Lua bridge](https://github.com/MetaMikuAI/SynthV-MCP) | vocal | `@status` → `get_host_info`, `@song` → `get_project_overview`, `@tracks` → `list_tracks`, `@notes` → `get_track_notes`
`synthv-copilot` | [Synthesizer V Studio Agent Bridge](https://github.com/SynthVCopilot/synthv-agent-bridge) | vocal | discover
`jam` | [AI Jam Sessions • piano and guitar](https://github.com/mcp-tool-shop-org/ai-jam-sessions) | midi | `@measure` → `analyze_audio`, `@songs` → `list_songs`, `@presets` → `list_guitar_voices`, `@inspect` → `get_events_in_measure`
`apc` | [Audio plugin development and validation](https://github.com/sgm-audio/apc-mcp) | tools | discover
