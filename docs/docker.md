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

```bash
docker run -p 9666:9666 -v coqui-cache:/home/ovos/.cache ghcr.io/openvoiceos/ovos-tts-plugin-coqui:dev
curl "http://localhost:9666/synthesize/hello%20world?voice=p232" --output hello.wav
```

Send `voice` with each request. The English model holds more than one speaker, and the image sets no speaker.

The server loads the model when it starts, so the first start downloads it. The `coqui-cache` volume keeps the models. `TTS_HOME` is `/home/ovos/.cache/coqui`.

## What the image holds

- Python 3.11 and the plugin from the repository.
- `torch` and `torchaudio` older than 2.9, from the CPU wheel index. Keep `gpu` off.
- `ovos-tts-server`.

The image does not install the `espeak-ng` system package. The Coqui phonemizer needs an espeak backend.

The entry point starts the server with the `ovos-tts-plugin-coqui` engine, on port 9666, with the disk cache on.

## Set the language

The build argument `COQUI_LANG` sets the language. Its default is `en`.

```bash
docker build --build-arg COQUI_LANG=pt -t coqui-tts .
```

As an alternative, mount your own `mycroft.conf` at `/home/ovos/.config/mycroft/mycroft.conf`.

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
