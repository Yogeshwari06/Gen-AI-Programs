# Ex 11 — AI-Based Multimedia Content Generation (Text + Image + Audio)

**Aim:** Chain an LLM (FLAN-T5), a diffusion model (Stable Diffusion), and a
TTS engine (gTTS) into one pipeline that turns a topic into text, an image,
and narrated audio.

## Run
> GPU recommended for the image-generation step; `gTTS` requires internet
> access at runtime (it calls Google Translate's TTS endpoint).
```bash
pip install -r requirements.txt
python multimedia_content_gen.py
```

## Expected Output (from lab manual)
```
Generated Text:
Renewable energy sources like solar and wind reduce carbon emissions,
lower energy costs over time, and help create a sustainable future for
generations to come.

Image saved as content_image.png
Audio saved as content_audio.mp3
```
