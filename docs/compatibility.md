# VST3 and Audio Unit plugins tested with VSTudio MCPs

[中文](compatibility.zh-CN.md) · [How to connect](../README.md#connect-an-ai-music-assistant) · [Machine-readable test records](../src/vstudio/plugin_reports.json) · [Report a plugin](https://github.com/skitse/VSTudio-MCPs/issues/new?template=plugin.yml)

**Which VSTs can I play through MCP?** The table lists exact builds and individual plugins.
A suite name never implies coverage of every module in the suite. Run the commands with
`uv run` from the checkout. The named plugin must be installed or [configured by path](open-plugins.md).

Testing environment: macOS on Apple Silicon, Python 3.12, Pedalboard 0.9.26,
44.1 kHz stereo. Checks from 2026-12-31 and 2027-01-01 UTC. A different plugin version, license state,
sandbox or plugin format can change the result.

<!-- checks:start -->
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
<!-- checks:end -->

## How to read the results

- **Distinct audio** means each recipe produced finite, non-silent output for all settings
  in two fresh passes. After LUFS matching, the closest two settings differed more than
  the largest difference between repeats. A dry version is included for effects.
  This is a waveform test, not a rating of sound quality or proof of a perceptual difference.
- Read each row as a specific check. Kickstart 2 returned audio on an earlier probe, then
  the [later recipe](../examples/unverified/kickstart-2.json) went silent. The first Neutron 4
  Compressor check left the default Punch mode active. Explicit Modern processing gave
  reproducibly different attacks using the same threshold and ratio. Some AU workers
  exited or could not load. Ozone and Nectar stopped at the parameter probe.
- The `repair` input is a deterministic two-second stress signal with hum, isolated clicks,
  crackle, clipping and hiss. These RX checks cover the tested processing controls only.
  Listen with your own material to assess restoration quality. No recorded voice was used.
- A new community card without a reviewed measurement appears as **Unverified**.
  An installed plugin can still work with a custom `play` chain even without a card.
  VST2 is outside the native host's scope. The [external provider catalog](catalog.md)
  includes separate software such as Vital and Surge XT helpers. It does not certify their VSTs.

## Try a plugin or contribute results

```sh
uv run vstudio plugins "neutron"
uv run vstudio play neutron-4-equalizer
uv run vstudio verify neutron-4-equalizer
```

In MCP, `discover(tested=true, query="Serum")` searches the published checks without
loading a plugin. `discover(query="Serum")` searches the current computer. For an instrument
bundle specify the member, e.g. `Serum 2` inside `Serum2.vst3`. For Serum preset editing see
[the separate Serum MCP adapter](modules.md).

`verify` uses an isolated worker for two uncached renders per setting. It reports the
minimum pairwise difference across settings and the maximum repeat error as
20 log10 of the difference norm divided by the larger signal norm (floor −180 dB).
Differences below −70 dB are treated as inconclusive. Reports include the recipe fingerprint
and bundle version when available. No private audio or installed library inventory is required.
[Share one working patch idea, or tell us where a test failed](../CONTRIBUTING.md).
