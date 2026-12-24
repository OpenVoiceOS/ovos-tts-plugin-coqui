# Configuration
<!-- agent-hint
covers: the config keys, model selection, speaker selection and limits of the four engines
source: ovos_tts_plugin_coqui/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: models.md, docker.md
-->

This page gives the `mycroft.conf` keys of each engine and tells you what each engine cannot do. Each engine reads the section under `tts` that has the name of its entry point.

| Entry point | Class |
| --- | --- |
| `ovos-tts-plugin-coqui` | `CoquiTTSPlugin` |
| `ovos-tts-plugin-coqui-xtts` | `CoquiXTTSPlugin` |
| `ovos-tts-plugin-coqui-freevc` | `CoquiFreeVCTTS` |
| `ovos-tts-plugin-coqui-fairseq` | `CoquiFairSeqTTSPlugin` |

## Coqui engine

Name a model and a speaker:

```json
{
  "tts": {
    "module": "ovos-tts-plugin-coqui",
    "ovos-tts-plugin-coqui": {
      "model": "tts_models/en/vctk/vits",
      "voice": "p232"
    }
  }
}
```

Or give the files of a local model:

```json
{
  "tts": {
    "module": "ovos-tts-plugin-coqui",
    "ovos-tts-plugin-coqui": {
      "model": "/path/to/model.pth",
      "model_config": "/path/to/config.json",
      "vocoder": "/path/to/vocoder.pth",
      "vocoder_config": "/path/to/vocoder_config.json"
    }
  }
}
```

The engine treats `model` as a local file when a file is at that path. It passes `model_config`, `vocoder` and `vocoder_config` to Coqui only for a local file.

| Key | Default | Effect |
| --- | --- | --- |
| `model` | the model for the language | Coqui model ID, or the path of a local model file. |
| `lang` | the OVOS language | Selects the model. |
| `voice` | none | Speaker name of a model with more than one speaker. |
| `gpu` | `false` | Moves the model to CUDA. |
| `reference_speaker` | none | Path of an audio file with a voice. The engine passes it to Coqui as `speaker_wav`. |
| `model_config` | the model path with `.pth` replaced by `_config.json` | Config file of a local model. |
| `vocoder` | none | Vocoder file for a local model. |
| `vocoder_config` | none | Config file of that vocoder. |
| `use_freeVC` | `false` | Do not set it. With `reference_speaker`, synthesis raises `NameError`. |

### Model selection

The engine looks up the full language tag in its model table. Then it looks up the part before the first hyphen. It uses the first model of the table entry. Without an entry and without `model`, it raises `ValueError`.

`model` applies to requests that have the same language tag as `lang`. A request with a different tag loads the table model for that tag.

The process keeps one model for each language tag. The Coqui and XTTS engines share these models. The first model that loads for a tag serves all later requests for that tag.

A model with more than one language receives the part of the tag before the first hyphen. Synthesis raises `AttributeError` when the model does not list that code. XTTS-v2 names Chinese `zh-cn`, and the engine sends `zh`. So synthesis with XTTS-v2 fails for `zh`.

### Speaker selection

A model with more than one speaker needs a valid speaker name. OVOS sends the speaker name `default` when the section has no `voice`. Then the engine raises `ValueError`. So set `voice` for such a model.

The error message lists the valid speaker names.

A direct `get_tts` call without `voice` uses the first speaker of the model.

The English table model, `tts_models/en/vctk/vits`, has more than one speaker. `p232` is one of them.

### XTTS-v2 with the Coqui engine

Name the XTTS-v2 model in the Coqui engine to use a GPU:

```json
{
  "tts": {
    "module": "ovos-tts-plugin-coqui",
    "ovos-tts-plugin-coqui": {
      "model": "tts_models/multilingual/multi-dataset/xtts_v2",
      "voice": "SPEAKER_NAME",
      "gpu": true
    }
  }
}
```

Replace `SPEAKER_NAME` with a speaker of the model. XTTS ignores `reference_speaker` when `voice` is a built-in speaker. The engine accepts only a speaker that the model lists. So this route does not clone a voice. To use a reference voice, use the [FreeVC engine](#freevc-engine).

This route accepts a language tag with a region. XTTS has the Coqui Public Model License, which does not permit commercial use. Coqui asks you to accept it, as [XTTS engine](#xtts-engine) tells you.

## XTTS engine

Before the first download of an XTTS model, Coqui asks on the terminal if you accept the license. This applies to this engine and to the Coqui engine. A service or a container has no terminal, so the model does not load. Read the license first: see [Model licenses](model-licenses.md). Then set the environment variable `COQUI_TOS_AGREED=1` for the process that loads the engine.

```json
{
  "tts": {
    "module": "ovos-tts-plugin-coqui-xtts",
    "ovos-tts-plugin-coqui-xtts": {
      "lang": "en",
      "voice": "SPEAKER_NAME"
    }
  }
}
```

| Key | Default | Effect |
| --- | --- | --- |
| `model` | `tts_models/multilingual/multi-dataset/xtts_v2` | Model that the engine loads for `lang`. |
| `lang` | the OVOS language | Selects the language of the speech. |
| `voice` | none | Speaker name. The speaker rules of the Coqui engine apply. |

Limits:

- A language tag with a region, such as `en-US`, raises `ValueError`. This applies to `lang` and to the language of each OVOS session.
- The engine ignores `reference_speaker`, so it does not clone a voice.
- The engine ignores `gpu`, so the model runs on the CPU.
- A request in a language other than `lang` loads the [table model](models.md) for that language. That model is XTTS-v2 only for `ar`, `hi`, `ko`, `ru` and `zh`.
- Synthesis fails for `zh`. XTTS-v2 names Chinese `zh-cn`, and the engine sends `zh`.

The [XTTS languages](models.md#xtts-engine-languages) are on the Models page.

## FreeVC engine

This engine makes audio with a second TTS plugin. Then FreeVC changes that audio to the voice of your reference file.

```json
{
  "tts": {
    "module": "ovos-tts-plugin-coqui-freevc",
    "ovos-tts-plugin-coqui-freevc": {
      "tts_module": "ovos-tts-plugin-coqui",
      "reference_speaker": "/path/to/voice.wav",
      "voice": "p232"
    }
  }
}
```

| Key | Default | Effect |
| --- | --- | --- |
| `tts_module` | `ovos-tts-plugin-coqui` | TTS plugin that makes the audio. |
| `reference_speaker` | none, and required | Audio file with the voice that you want. |
| `voice` | `default` | Speaker name that the engine sends to the TTS plugin. |
| `gpu` | `false` | Moves the FreeVC model to CUDA. |

The engine reads the `tts` section of the TTS plugin, then writes its own section over it. The TTS plugin receives the result, with `reference_speaker` in it.

The engine does not send the `voice` of the TTS plugin section. Without `voice` in the FreeVC section, it sends `default`. So set `voice` in the FreeVC section.

The engine raises `ValueError` when `reference_speaker` is empty, or when the TTS plugin does not load.

The FreeVC model is `voice_conversion_models/multilingual/vctk/freevc24`. The engine also writes the unconverted audio to a second file, with `_original` in its name.

## FairSeq engine

`ovos-tts-plugin-coqui-fairseq` does not synthesize speech. Each request raises `TypeError`.

To use a FairSeq model of the [Massively Multilingual Speech (MMS) project](https://huggingface.co/docs/transformers/main/en/model_doc/mms), name it in the Coqui engine:

```json
{
  "tts": {
    "module": "ovos-tts-plugin-coqui",
    "ovos-tts-plugin-coqui": {
      "lang": "en-US",
      "model": "tts_models/eng/fairseq/vits"
    }
  }
}
```

The model ID has the pattern `tts_models/<code>/fairseq/vits`. Set `lang` to the language tag that OVOS sends for the language of the model. This command prints the codes that the plugin lists:

```bash
grep -n -A83 'SUPPORTED_LANGS = \[$' ovos_tts_plugin_coqui/__init__.py
```

Some of these models romanize the text with `uroman`, which the plugin does not install. Without it, synthesis with such a model raises `ImportError`. To use such a model, run `uv pip install uroman`.

The MMS models have the CC BY-NC 4.0 license, which does not permit commercial use.

---
[Home](index.md) · [Next →](models.md)
