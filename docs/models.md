# Models
<!-- agent-hint
covers: the Coqui model that each language tag selects, and the XTTS engine languages
source: ovos_tts_plugin_coqui/__init__.py (LANG2MODEL, CoquiXTTSPlugin.SUPPORTED_LANGS)
generated: no
verify: python3 docs/check_examples.py
see: configuration.md, model-licenses.md
-->

This page tells you which model the Coqui engine loads when the section has no `model` key.

## Model for each language

The languages with an OpenVoiceOS language leader are first. The other languages follow in code order. A tag with a region, such as `en-US`, uses the row of its language. Each model ID starts with `tts_models/`.

| `lang` | Table key | Default model |
| --- | --- | --- |
| `pt-PT` | `pt` | `tts_models/pt/cv/vits` |
| `pt-BR` | `pt` | `tts_models/pt/cv/vits` |
| `es-CO` | `es` | `tts_models/es/css10/vits` |
| `fr-FR` | `fr` | `tts_models/fr/css10/vits` |
| `it-IT` | `it` | `tts_models/it/mai_male/vits` |
| `de-DE` | `de` | `tts_models/de/thorsten/vits` |
| `nl-NL` | `nl` | `tts_models/nl/css10/vits` |
| `da-DK` | `da` | `tts_models/da/cv/vits` |
| `kab` | none | not supported |
| `hi-IN` | `hi` | `tts_models/multilingual/multi-dataset/xtts_v2` |
| `bn-IN` | `bn` | `tts_models/bn/custom/vits-male` |
| `mwr` | none | not supported |
| `ar` | `ar` | `tts_models/multilingual/multi-dataset/xtts_v2` |
| `be` | `be` | `tts_models/be/common-voice/glow-tts` |
| `bg` | `bg` | `tts_models/bg/cv/vits` |
| `ca` | `ca` | `tts_models/ca/custom/vits` |
| `cs` | `cs` | `tts_models/cs/cv/vits` |
| `el` | `el` | `tts_models/el/cv/vits` |
| `en` | `en` | `tts_models/en/vctk/vits` |
| `et` | `et` | `tts_models/et/cv/vits` |
| `fa` | `fa` | `tts_models/fa/custom/glow-tts` |
| `fi` | `fi` | `tts_models/fi/css10/vits` |
| `ga` | `ga` | `tts_models/ga/cv/vits` |
| `hr` | `hr` | `tts_models/hr/cv/vits` |
| `hu` | `hu` | `tts_models/hu/css10/vits` |
| `ja` | `ja` | `tts_models/ja/kokoro/tacotron2-DDC` |
| `ko` | `ko` | `tts_models/multilingual/multi-dataset/xtts_v2` |
| `lt` | `lt` | `tts_models/lt/cv/vits` |
| `lv` | `lv` | `tts_models/lv/cv/vits` |
| `mt` | `mt` | `tts_models/mt/cv/vits` |
| `pl` | `pl` | `tts_models/pl/mai_female/vits` |
| `ro` | `ro` | `tts_models/ro/cv/vits` |
| `ru` | `ru` | `tts_models/multilingual/multi-dataset/xtts_v2` |
| `sk` | `sk` | `tts_models/sk/cv/vits` |
| `sl` | `sl` | `tts_models/sl/cv/vits` |
| `sv` | `sv` | `tts_models/sv/cv/vits` |
| `tr` | `tr` | `tts_models/tr/common-voice/glow-tts` |
| `uk` | `uk` | `tts_models/uk/mai/vits` |
| `zh` | `zh` | `tts_models/multilingual/multi-dataset/xtts_v2` |

XTTS-v2 is the model for `ar`, `hi`, `ko`, `ru` and `zh`. Its license does not permit commercial use. Synthesis fails for `zh`, because XTTS-v2 names Chinese `zh-cn` and the engine sends `zh`. For the other four languages, set `voice` as [Speaker selection](configuration.md#speaker-selection) tells you. Also accept the license, as [XTTS engine](configuration.md#xtts-engine) tells you.

The `en` model also has more than one speaker, so set `voice` for it. The Coqui model registry says that the data of the `ca` model has 257 speakers, so set `voice` for `ca` too.

Japanese needs more packages, for the `ja` model and for XTTS-v2. Install them in the environment of the plugin with `uv pip install "coqui-tts[ja]"`.

The `de` model needs the `gruut` phonemizer, which the plugin does not install. Without it, the model raises `ImportError` when it loads. Install it in the environment of the plugin with `uv pip install "gruut[de]"`.

For `kab`, you can name the model `tts_models/kab/fairseq/vits`. Its license does not permit commercial use. See [FairSeq engine](configuration.md#fairseq-engine).

## Table keys that lang does not select

The table also holds these keys. OVOS rewrites the language tag before the lookup, so `lang` does not select them. To use one of these models, set `model`.

| Table key | Model |
| --- | --- |
| `pt-br` | `tts_models/multilingual/multi-dataset/xtts_v2` |
| `ewe` | `tts_models/ewe/openbible/vits` |
| `hau` | `tts_models/hau/openbible/vits` |
| `lin` | `tts_models/lin/openbible/vits` |
| `tw_akuapem` | `tts_models/tw_akuapem/openbible/vits` |
| `tw_asante` | `tts_models/tw_asante/openbible/vits` |
| `yor` | `tts_models/yor/openbible/vits` |

## XTTS engine languages

The `ovos-tts-plugin-coqui-xtts` engine accepts these tags: `pt`, `es`, `fr`, `it`, `de`, `nl`, `hi`, `ar`, `cs`, `en`, `hu`, `ja`, `ko`, `pl`, `ru`, `tr`, `zh`.

Synthesis fails for `zh`: XTTS-v2 names Chinese `zh-cn`, and the engine sends `zh`.

It does not accept `da`, `kab`, `bn` or `mwr`. It does not accept a tag with a region.

For `ja`, install `coqui-tts[ja]` as [Model for each language](#model-for-each-language) tells you.

---
[← Prev](configuration.md) · [Home](index.md) · [Next →](model-licenses.md)
