# Docker
<!-- agent-hint
covers: the container image that serves the plugin over HTTP
source: Dockerfile, docker-compose.yml, .github/workflows/docker.yml
generated: no
verify: python3 docs/check_examples.py
see: configuration.md
-->

The container image runs the plugin in [ovos-tts-server](https://github.com/OpenVoiceOS/ovos-tts-server), so that other machines can request speech over HTTP. CI builds the `dev` tag from the `dev` branch and pushes it to the GitHub container registry.

## Run the image

The image does not hold `espeak-ng`. A model that uses espeak phonemes does not load without it. So build an image that adds the package. Put these lines in a file with the name `Dockerfile.espeak`:

```dockerfile
FROM ghcr.io/openvoiceos/ovos-tts-plugin-coqui:dev
USER root
RUN apt-get update && apt-get install -y --no-install-recommends espeak-ng
USER 1000
```

Build that image, run it and send a request:

```bash
docker build -f Dockerfile.espeak -t coqui-tts-espeak .
docker run -p 9666:9666 -v coqui-cache:/home/ovos/.cache coqui-tts-espeak
curl "http://localhost:9666/synthesize/hello%20world?voice=p232" --output hello.wav
```

Send `voice` with each request. The English model holds more than one speaker, and the image sets no speaker.

The server loads the model when it starts, so the first start downloads it. The `coqui-cache` volume keeps the models. `TTS_HOME` is `/home/ovos/.cache/coqui`.

## What the image holds

- Python 3.11 and the plugin from the repository.
- `torch` and `torchaudio` older than 2.9, from the CPU wheel index. Keep `gpu` off.
- `ovos-tts-server`.

The entry point starts the server with the `ovos-tts-plugin-coqui` engine, on port 9666, with the disk cache on.

## Set the language

The build argument `COQUI_LANG` sets the language. Its default is `en`.

```bash
docker build --build-arg COQUI_LANG=pt -t coqui-tts .
```

As an alternative, mount your own `mycroft.conf` at `/home/ovos/.config/mycroft/mycroft.conf`.

The `coqui-tts` image also does not hold `espeak-ng`. To add it, change the `FROM` line of `Dockerfile.espeak` to `coqui-tts`.

For `ar`, `hi`, `ko` or `ru`, and for the XTTS engine, the model is XTTS-v2. Read its license, then add `-e COQUI_TOS_AGREED=1` to `docker run`. See [XTTS engine](configuration.md#xtts-engine).

## Serve a different engine

The image holds all four engines. Replace the entry point arguments, and mount the configuration that the engine needs:

```bash
docker run -p 9666:9666 -v coqui-cache:/home/ovos/.cache \
  -v "$PWD/mycroft.conf:/home/ovos/.config/mycroft/mycroft.conf:ro" \
  --entrypoint ovos-tts-server \
  ghcr.io/openvoiceos/ovos-tts-plugin-coqui:dev \
  --engine ENGINE_NAME --host 0.0.0.0 --port 9666 --cache
```

Replace `ENGINE_NAME` with an entry point from [Configuration](configuration.md).

## Docker Compose

`docker-compose.yml` names the `latest` tag. Change the tag to `dev`, then run `docker compose up -d`. To build from your checkout, enable the `build: .` line and run `docker compose up -d --build`.

---
[← Prev](model-licenses.md) · [Home](index.md)
