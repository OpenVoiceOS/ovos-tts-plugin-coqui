# Model licenses
<!-- agent-hint
covers: the author and the license of Coqui models that the plugin can load
source: ovos_tts_plugin_coqui/__init__.py (LANG2MODEL); authors and licenses from the Coqui TTS model registry
generated: no
verify: python3 docs/check_examples.py
see: models.md
-->

This page credits the authors of Coqui models that the plugin can load, and gives the license of each model in the table. The plugin holds only the model IDs. The authors and licenses come from the Coqui TTS model registry. Read the license on the page of the model before you use it.

These licenses do not permit commercial use:

- the Coqui Public Model License (CPML), which the XTTS models have
- CC BY-NC-ND 4.0, which `tts_models/en/vctk/fast_pitch` and `tts_models/multilingual/multi-dataset/your_tts` have
- CC BY-NC 4.0, which the FairSeq models (`tts_models/<code>/fairseq/vits`) have

The plugin table also holds `tts_models/en/sam/tacotron-DDC`, `tts_models/nl/mai/tacotron2-DDC` and `tts_models/de/thorsten/vits--neon`. The registry of `coqui-tts` 0.29.0 does not have these IDs, so do not set `model` to one of them.

| Model ID | Author | License |
| --- | --- | --- |
| `tts_models/multilingual/multi-dataset/xtts_v2` | not stated | CPML |
| `tts_models/multilingual/multi-dataset/xtts_v1.1` | not stated | CPML |
| `tts_models/multilingual/multi-dataset/your_tts` | not stated | CC BY-NC-ND 4.0 |
| `tts_models/en/ljspeech/overflow` | Eren Gölge (erogol) | Apache 2.0 |
| `tts_models/en/ljspeech/neural_hmm` | Shivam Metha (shivammehta25) | Apache 2.0 |
| `tts_models/en/ljspeech/fast_pitch` | Eren Gölge (erogol) | Apache 2.0 |
| `tts_models/en/vctk/fast_pitch` | Eren (erogol) | CC BY-NC-ND 4.0 |
| `tts_models/en/ljspeech/speedy-speech` | Eren Gölge (erogol) | Apache 2.0 |
| `tts_models/en/ek1/tacotron2` | not stated | Apache 2.0 |
| `tts_models/en/ljspeech/tacotron2-DDC` | Eren Gölge (erogol) | Apache 2.0 |
| `tts_models/en/ljspeech/tacotron2-DDC_ph` | Eren Gölge (erogol) | Apache 2.0 |
| `tts_models/en/ljspeech/tacotron2-DCA` | Eren Gölge (erogol) | MPL |
| `tts_models/en/sam/tacotron2-DCA` | Eren Gölge (erogol) | Apache 2.0 |
| `tts_models/es/mai/tacotron2-DDC` | Eren Gölge (erogol) | MPL |
| `tts_models/fr/mai/tacotron2-DDC` | Eren Gölge (erogol) | MPL |
| `tts_models/zh-CN/baker/tacotron2-DDC-GST` | kirianguiller | Apache 2.0 |
| `tts_models/nl/rdh/tacotron2-DDC` | r-dh | Apache 2.0 |
| `tts_models/de/thorsten/tacotron2-DCA` | thorstenMueller | Apache 2.0 |
| `tts_models/de/thorsten/tacotron2-DDC` | thorstenMueller | Apache 2.0 |
| `tts_models/ja/kokoro/tacotron2-DDC` | kaiidams | Apache 2.0 |
| `tts_models/en/blizzard2013/capacitron-t2-c50` | Adam Froghyar (a-froghyar) | Apache 2.0 |
| `tts_models/en/blizzard2013/capacitron-t2-c150_v2` | Adam Froghyar (a-froghyar) | Apache 2.0 |
| `tts_models/en/ljspeech/glow-tts` | Eren Gölge (erogol) | MPL |
| `tts_models/uk/mai/glow-tts` | robinhad | MIT |
| `tts_models/tr/common-voice/glow-tts` | Fatih Akademi | MIT |
| `tts_models/it/mai_female/glow-tts` | nicolalandro | Apache 2.0 |
| `tts_models/it/mai_male/glow-tts` | nicolalandro | Apache 2.0 |
| `tts_models/fa/custom/glow-tts` | karim23657 | CC BY 4.0 |
| `tts_models/be/common-voice/glow-tts` | not stated | CC BY-SA 4.0 |
| `tts_models/bg/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/cs/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/da/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/et/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/ga/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/en/ljspeech/vits` | Eren Gölge (erogol) | Apache 2.0 |
| `tts_models/en/ljspeech/vits--neon` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/en/vctk/vits` | Eren (erogol) | Apache 2.0 |
| `tts_models/es/css10/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/fr/css10/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/uk/mai/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/nl/css10/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/de/thorsten/vits` | thorstenMueller | Apache 2.0 |
| `tts_models/de/css10/vits-neon` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/it/mai_female/vits` | nicolalandro | Apache 2.0 |
| `tts_models/it/mai_male/vits` | nicolalandro | Apache 2.0 |
| `tts_models/ewe/openbible/vits` | coqui_ai | CC BY-SA 4.0 |
| `tts_models/hau/openbible/vits` | coqui_ai | CC BY-SA 4.0 |
| `tts_models/lin/openbible/vits` | coqui_ai | CC BY-SA 4.0 |
| `tts_models/tw_akuapem/openbible/vits` | coqui_ai | CC BY-SA 4.0 |
| `tts_models/tw_asante/openbible/vits` | coqui_ai | CC BY-SA 4.0 |
| `tts_models/yor/openbible/vits` | coqui_ai | CC BY-SA 4.0 |
| `tts_models/hu/css10/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/el/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/fi/css10/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/hr/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/lt/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/lv/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/mt/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/pl/mai_female/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/pt/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/ro/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/sk/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/sl/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/sv/cv/vits` | NeonGeckoCom | BSD 3-Clause |
| `tts_models/ca/custom/vits` | gullabi | CC BY 4.0 |
| `tts_models/bn/custom/vits-male` | mobassir94 | Apache 2.0 |
| `tts_models/bn/custom/vits-female` | mobassir94 | Apache 2.0 |

---
[← Prev](models.md) · [Home](index.md) · [Next →](docker.md)
