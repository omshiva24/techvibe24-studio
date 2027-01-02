'''Voice every line of the Tamil Short (runs on GitHub Actions).   python tamsh/tts_lines.py tamsh/lines.json OUT VOICE...'''
import asyncio, json, os, sys
import edge_tts
L = json.load(open(sys.argv[1]))['lines']; OUT = sys.argv[2]
async def main():
    for v in sys.argv[3:]:
        os.makedirs(f'{OUT}/{v}', exist_ok=True)
        for ln in L:
            if v.startswith('en-') and any('\u0b80' <= ch <= '\u0bff' for ch in ln['text']): continue   # English voice: English lines only
            path = f"{OUT}/{v}/{ln['id']}.mp3"
            for k in range(6):
                try:
                    await asyncio.wait_for(edge_tts.Communicate(ln['text'], v, rate=ln.get('rate', '+0%')).save(path), 90)
                    if os.path.getsize(path) > 500: break
                except Exception as e:
                    print('retry', v, ln['id'], repr(e)[:100], flush=True)
                await asyncio.sleep(3 + 2 * k)
            print(v, ln['id'], os.path.getsize(path) if os.path.exists(path) else 0, flush=True)
asyncio.run(main())
