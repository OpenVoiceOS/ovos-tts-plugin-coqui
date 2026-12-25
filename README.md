# OVOS TTS Plugin Coqui
<!-- agent-hint
covers: what the plugin does, install, configuration of the main engine, Python use
source: pyproject.toml, ovos_tts_plugin_coqui/__init__.py, Dockerfile
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) text-to-speech (TTS) plugin makes speech with [Coqui TTS](https://coqui-tts.readthedocs.io/en/latest) models. The models run on your own machine.

The package registers four engines:

| Entry point | What it does |
| --- | --- |
| `ovos-tts-plugin-coqui` | Loads the Coqui model for your language, or the model that you name. |
| `ovos-tts-plugin-coqui-xtts` | Loads the XTTS-v2 model. It accepts only a language tag without a region, such as `en`. |
| `ovos-tts-plugin-coqui-freevc` | Converts the audio of another TTS plugin to the voice of a reference file, with [FreeVC](https://github.com/OlaWod/FreeVC). |
| `ovos-tts-plugin-coqui-fairseq` | Fails at synthesis. See [FairSeq models](docs/configuration.md#fairseq-engine). |

## Install

```bash
uv pip install --prerelease=allow ovos-tts-plugin-coqui "torch<2.9" "torchaudio<2.9"
```

Run the command in the environment that runs `ovos-audio`, then restart `ovos-audio`.

- Keep `--prerelease=allow`. The stable release on PyPI does not match these pages.
- The plugin needs an `ovos-plugin-manager` version below 3.0. The command replaces a later version in the environment.
- Keep the two `torch` limits. With `torch` 2.9 or later, Coqui TTS also needs `torchcodec`, which the plugin does not install.
- `torch` older than 2.9 has no wheel for Python 3.14.
- As an alternative to the limits, install `torchcodec` and FFmpeg.
- Install `espeak-ng` on the system. The Coqui phonemizer needs an espeak backend.
- For Japanese, also run `uv pip install "coqui-tts[ja]"`. The plugin does not install the Japanese text packages.
- For German, also run `uv pip install "gruut[de]"`. The default German model does not load without it.

## Configuration

Add this to `mycroft.conf`:

```json
{
  "tts": {
    "module": "ovos-tts-plugin-coqui",
    "ovos-tts-plugin-coqui": {}
  }
}
```

The engine selects a model from the language. It loads the model at startup. Coqui downloads a model that you do not have, and models are large.

For an English language tag, also add `"voice": "p232"` to the `ovos-tts-plugin-coqui` section. The English model holds more than one speaker. Without `voice`, synthesis through OVOS raises `ValueError`. For Catalan and for the languages that use XTTS-v2, set `voice` too: see [Speaker selection](docs/configuration.md#speaker-selection).

| Key | Default | Effect |
| --- | --- | --- |
| `model` | the model for the language | Coqui model ID, or the path of a local model file. |
| `lang` | the OVOS language | Selects the model. |
| `voice` | none | Speaker name of a model with more than one speaker. |
| `gpu` | `false` | Moves the model to CUDA. |
| `reference_speaker` | none | Path of an audio file with a voice. The engine passes it to Coqui as `speaker_wav`. |

[Configuration](docs/configuration.md) gives the other keys and the other three engines. [Models](docs/models.md) gives the model for each language.

## Example

```python
from ovos_tts_plugin_coqui import CoquiTTSPlugin

tts = CoquiTTSPlugin({"lang": "en"})
tts.get_tts("hello world", "hello.wav")
```

`get_tts` writes `hello.wav` and returns the pair `("hello.wav", None)`. The engine gives no phonemes. A direct call without `voice` uses the first speaker of the model. To select a speaker, pass `voice="p232"`.

## Documentation

| Page | What you get there |
| --- | --- |
| [Configuration](docs/configuration.md) | The keys and the limits of the four engines. |
| [Models](docs/models.md) | The model that each language tag selects. |
| [Model licenses](docs/model-licenses.md) | The author and the license of Coqui models that the plugin can load. |
| [Docker](docs/docker.md) | The plugin as an HTTP server in a container. |
| [TTS plugins reference](https://openvoiceos.github.io/beta-technical-manual/tts-plugins-reference/) | The page of the OVOS technical manual for TTS plugins. |

The [documentation index](docs/index.md) gives the reading order.

## Credits

[TigreGotico](https://tigregotico.pt) developed this plugin for OpenVoiceOS under the [ILENIA](https://proyectoilenia.es) project.

<img src="img.png" width="128"/>

> This plugin was funded by the Ministerio para la Transformación Digital y de la
> Función Pública and Plan de Recuperación, Transformación y Resiliencia - Funded by
> EU – NextGenerationEU within the framework of the project
> [ILENIA](https://proyectoilenia.es) with reference 2022/TL22/00215337

## License

The plugin is under the [Apache License 2.0](LICENSE). Each model has its own license. Some licenses do not permit commercial use, and XTTS is one of them. See [Model licenses](docs/model-licenses.md).
