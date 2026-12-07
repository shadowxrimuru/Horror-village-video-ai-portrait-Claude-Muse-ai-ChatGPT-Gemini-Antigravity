# Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity

Make Indonesian village horror story videos in 9:16 flat 2D cartoon style, at night: indigo walls, cold blue moonlight, and one amber oil lamp as the only warm light. Each series runs 3–6 parts (about 3 minutes each) and is built on one village taboo ("JANGAN...") with one guessable TELL; horror comes from narration, silence, music and sound effects — never gore or non-stop jumpscares. Every part ends on a cliffhanger, the last part ends TAMAT with an aqidah (creed) correction, and every series is labeled fiction.

- **Format:** 9:16, 1080×1920, 30 fps, h264 + AAC. Indonesian narration, dialogue, and subtitles.
- **Style:** flat 2D cartoon, night palette (indigo + amber), 3-layer scenes (foreground, middle, background), 8 locked character designs.
- **Rules:** 0 gore on figures, covered women, creatures as fiction (not real jinn), superstition never presented as fact, no azan/ayat as jumpscare sound effects.
**Twin:** the same skill is also available in landscape 16:9 — [Horror Village Video AI Landscape](https://github.com/shadowxrimuru/Horror-village-video-ai-landscape-Claude-Muse-ai-ChatGPT-Gemini-Antigravity) (free) / [complete edition on Agensi.io](https://www.agensi.io/skills/horror-village-video-ai-landscape) ($6).

## Free edition (this repo)

This is the free edition (v1.9). It contains the complete core rules — character tables, 3-layer scenes, movement vocabulary (64 of 107 movements), story structure, TELL rules, script, subtitles, audio, VO, production flow, TAMAT + aqidah correction, and the full sharia boundaries — plus a sample asset library: 28 buildings (10 traditional houses, 10 modern houses, 8 village buildings), 20 village props, and 4 ground vegetation items, all drawn with code (Python + PIL, no AI image generator). PNG image assets are not included; the background library falls back to code-drawn art when they are absent.

## Complete edition ($6 on Agensi.io)

The complete edition adds the full asset libraries (70 buildings, 7 vegetation items, 6 PNG image assets) and the complete 107-movement vocabulary: https://www.agensi.io/skills/horror-village-video-ai-portrait

## Structure

```
├── SKILL.md              # Workflow + operating rules (read this first)
├── README.md             # This file
├── LICENSE.md            # MIT License
├── .gitignore            # Ignores Python bytecode caches
├── latar_horor.py        # Background library (37 objects + 4 composite scenes)
├── rumah_jadul.py        # 10 traditional houses (sample)
├── rumah_modern.py       # 10 modern houses (sample)
├── bangunan_lain.py      # 8 village buildings (sample)
├── benda_kampung.py      # 20 village props
└── vegetasi_tanah.py     # 4 ground vegetation items (sample)
```

## How to use

1. Install this folder as a skill in Claude, Muse AI, ChatGPT, Gemini, or Antigravity.
2. Ask for a horror series: give it a village taboo ("JANGAN..."), and the skill guides it from characters and scenes to a finished script, narration-first audio, and rendered video.
3. Test the background library first: `python3 latar_horor.py out/` renders 8 test frames (4 scenes × portrait + landscape).

## License

MIT License — Copyright (c) 2026 Ade Nurcahya Dandika. See `LICENSE.md`. Original work, written from scratch.

## More Skills from the Same Creator

- **Stickman World Unstoppable Shorts — Claude, Muse AI, ChatGPT & Gemini** (free) — vertical 9:16 animated shorts with cute 3D stickman characters, a stylized 3D cartoon world, and professional camera moves. https://github.com/shadowxrimuru/Melek-ilmu-stickman-shorts-claude
- **Oyen Stick Figure Shorts — Claude, Muse AI, ChatGPT & Gemini** (free) — vertical 9:16 stick-figure Shorts: a thin-line blue figure under a full moon, a minimalist house, and big bilingual text (Indonesian + English). https://github.com/shadowxrimuru/Oyen-stick-figure-shorts-Claude-Muse-ai-cgpt-Gemini-
- **Stickman World Unstoppable Shorts — Claude, Muse AI, ChatGPT & Gemini** ($2) — the complete edition on Agensi.io. https://www.agensi.io/skills/stickman-world-unstoppable-shorts
- **Oyen Stick Figure Shorts — Claude, Muse AI, ChatGPT & Gemini** ($2) — the complete edition on Agensi.io. https://www.agensi.io/skills/oyen-stick-figure-shorts-claude-muse-ai-chatgpt-gemini
- **Animated Short Film Studio — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — make a vertical 9:16 animated short film from a raw idea to a finished MP4: character sheets, story bible, keyframes, shot plans, Indonesian TTS narration, ffmpeg assembly. https://github.com/shadowxrimuru/Animated-short-film-studio-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **YouTube Chapter Clipper — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — turn a YouTube video into meaningful chapter clips: semantic chapter map, frame-accurate cuts, batch English → Indonesian subtitles, bilingual SRT, burned subtitles. https://github.com/shadowxrimuru/YouTube-chapter-clipper-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Animated Short Film Studio — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the technical notes (CATATAN-TEKNIS.md) not in the free version. https://www.agensi.io/skills/animated-short-film-studio-claude-muse-ai-chatgpt-gemini-antigravity
- **YouTube Chapter Clipper — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the technical notes (CATATAN-TEKNIS.md) not in the free version. https://www.agensi.io/skills/youtube-chapter-clipper-claude-muse-ai-chatgpt-gemini-antigravity
- **Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — Indonesian village horror videos in 9:16: 8 characters, 3-layer scenes, jumpscare timing, blood-drip titles, TAMAT ending with aqidah correction. https://github.com/shadowxrimuru/Horror-village-video-ai-portrait-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Horror Village Video AI Landscape — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — Indonesian village horror videos in 16:9: 8 characters, 3-layer scenes, jumpscare timing, blood-drip titles, TAMAT ending with aqidah correction, for long-form YouTube. https://github.com/shadowxrimuru/Horror-village-video-ai-landscape-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete asset libraries (70 buildings, 7 vegetation, 6 PNG assets) and the complete 107-movement vocabulary. https://www.agensi.io/skills/horror-village-video-ai-portrait
- **Horror Village Video AI Landscape — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete asset libraries (70 buildings, 7 vegetation, 6 PNG assets) and the complete 107-movement vocabulary. https://www.agensi.io/skills/horror-village-video-ai-landscape
- **Animated Story Shorts 3D World — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — a ~60 s vertical animated story short in the "2D characters in a colourful 3D world" style, rendered with three.js inside Remotion: Indonesian village world, stickman characters, measured look values, look-match loop. https://github.com/shadowxrimuru/Animated-story-shorts-3d-world-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Animated Story Shorts 3D World — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete audio synthesis system (templates/audio) not in the free version. https://www.agensi.io/skills/animated-story-shorts-3d-world
