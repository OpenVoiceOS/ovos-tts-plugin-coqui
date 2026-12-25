# ovos-tts-plugin-coqui

An OpenVoiceOS TTS plugin for [Coqui TTS](https://coqui-tts.readthedocs.io). One module registers four engines in the `opm.tts` entry point group.

## Map

| Path | Content |
| --- | --- |
| `ovos_tts_plugin_coqui/__init__.py` | `CoquiTTSPlugin`, `CoquiXTTSPlugin`, `CoquiFreeVCTTS`, `CoquiFairSeqTTSPlugin` |
| `ovos_tts_plugin_coqui/version.py` | The version. The release workflows write it. |
| `pyproject.toml` | Dependencies, entry points, the `test` extra |
| `test/end2end/test_tts_intelligibility.py` | Synthesizes English phrases and scores them with a reference STT |
| `Dockerfile`, `docker-compose.yml` | The `ovos-tts-server` image |
| `docs/` | User documentation, with `check_examples.py` |
| `.github/workflows/` | CI |

## Setup

```bash
uv venv -p 3.11
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]" "torch<2.9" "torchaudio<2.9" pytest
```

The CI test workflow installs `espeak-ng` and FFmpeg as system packages.

## Test and lint

| Check | Command | Workflow |
| --- | --- | --- |
| Intelligibility | `TTS_MAX_WER=0.5 python -m pytest test/end2end/test_tts_intelligibility.py -v -s` | `tts-intelligibility.yml` |
| Lint | `ruff check .` | `lint.yml` |
| Docs tables | `python3 docs/check_examples.py` | none |

`tts-intelligibility.yml` installs `ovoscope` from its `dev` branch and `torchcodec` with the current `torch`.

The build, lint, license check, dependency audit, plugin check, repository health, release preview and publish workflows call shared workflows from `OpenVoiceOS/gh-automations`.

## Rules that CI enforces

- The mean word error rate of the intelligibility test must be 0.5 or less.
- `license_check.yml` excludes `num2words` and `soxr` from the license check.
- `docker.yml` builds the image for a pull request that changes `Dockerfile`, `.dockerignore`, `pyproject.toml` or the workflow.
- `renovate.json` holds the `python` base image below 3.14, because `torch` below 2.9 has no wheel for it.

## Rules for changes

- Work from `dev`. `master` holds stable releases.
- Do not edit `version.py` by hand.
- When you change `LANG2MODEL`, a config key, an entry point or the `Dockerfile`, update `docs/`. Then run `python3 docs/check_examples.py`.
