# VST3 and Audio Unit plugins tested with VSTudio MCPs

[中文](compatibility.zh-CN.md) · [How to connect](../README.md#connect-an-ai-music-assistant) · [Machine-readable test records](../src/vstudio/plugin_reports.json) · [Report a plugin](https://github.com/skitse/vstudio-mcps/issues/new?template=plugin.yml)

**Which VSTs can I play through MCP?** The table lists exact builds and individual plugins.
A suite name never implies coverage of every module in the suite. Run the commands with
`uv run` from the checkout. The named plugin must already be installed.

Testing environment: macOS on Apple Silicon, Python 3.12, Pedalboard 0.9.26,
44.1 kHz stereo. Checks dated 2026-12-31 UTC. A different plugin version, license state,
sandbox or plugin format can change the result.

<!-- checks:start -->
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
<!-- checks:end -->

## How to read the results

- **Distinct audio** means each recipe produced finite, non-silent output for all settings
  in two fresh passes. After LUFS matching, the closest two settings differed more than
  the largest difference between repeats. A dry version is included for effects.
  This is a waveform test, not a rating of sound quality or proof of a perceptual difference.
- **Inconclusive**, **silent** and **timed out** are probe results, not global verdicts.
  Kickstart 2 returned audio on an earlier probe. The [later recipe](../examples/unverified/kickstart-2.json)
  was silent. For Neutron 4 Compressor the controls were readable and writable, but the attack
  sweep did not separate the output. Ozone and Nectar stopped at the parameter probe.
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
