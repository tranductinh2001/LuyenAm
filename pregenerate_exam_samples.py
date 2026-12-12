# -*- coding: utf-8 -*-
"""
pregenerate_exam_samples.py - Pre-generates native MP3 sample audio for all
Final Exam Review sets (Part 1 Minimal Pairs, Part 2 Vocabulary, Part 3 Dialogues)
into sample_audio/exam/ so playback is instant (zero latency) for the whole class.
"""
import asyncio
import json
import os
import edge_tts

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXAM_FILE = os.path.join(BASE_DIR, "exam_data.json")
OUT_DIR = os.path.join(BASE_DIR, "sample_audio", "exam")

VOICE_PRIMARY = "en-US-BrianMultilingualNeural"
VOICE_SECONDARY = "en-US-AvaMultilingualNeural"


async def synth_one(sem, text, voice, out_path):
    if os.path.exists(out_path) and os.path.getsize(out_path) > 500:
        return
    async with sem:
        comm = edge_tts.Communicate(text, voice=voice, rate="-6%")
        await comm.save(out_path)


async def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(EXAM_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    sem = asyncio.Semaphore(6)
    tasks = []

    for set_id, sdata in data.items():
        # Part 1: Minimal Pairs ("dell ... dill")
        for idx, p in enumerate(sdata.get("part_1", [])):
            txt = f"{p['w1']}. {p['w2']}."
            out = os.path.join(OUT_DIR, f"exam_{set_id}_p1_{idx}.mp3")
            tasks.append(synth_one(sem, txt, VOICE_PRIMARY, out))

        # Part 2: Vocabulary
        for idx, v in enumerate(sdata.get("part_2", [])):
            txt = f"{v['word']}."
            out = os.path.join(OUT_DIR, f"exam_{set_id}_p2_{idx}.mp3")
            tasks.append(synth_one(sem, txt, VOICE_SECONDARY, out))

        # Part 3: Dialogue
        for idx, d in enumerate(sdata.get("part_3", [])):
            voice = VOICE_PRIMARY if idx % 2 == 0 else VOICE_SECONDARY
            out = os.path.join(OUT_DIR, f"exam_{set_id}_p3_{idx}.mp3")
            tasks.append(synth_one(sem, d["text"], voice, out))

    print(f"Generating {len(tasks)} exam sample audio files...")
    await asyncio.gather(*tasks)
    print(f"Done! Saved in {OUT_DIR}")


if __name__ == "__main__":
    asyncio.run(main())
