'''Voiceover for the FICCI award video (runs on GitHub Actions).   python ficv/tts.py ficv/script.json OUT
Writes OUT/<id>.mp3 for every segment and OUT/words.json with word timings (seconds) for the captions.
Every try has a time limit, so one stuck connection cannot hang the job.'''
import asyncio, json, os, sys, time
import edge_tts
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
async def once(seg):
    words = []
    try: com = edge_tts.Communicate(seg['say'], S['voice'], rate=S.get('rate', '+0%'), boundary='WordBoundary')
    except TypeError: com = edge_tts.Communicate(seg['say'], S['voice'], rate=S.get('rate', '+0%'))
    with open(f'{OUT}/{seg["id"]}.mp3', 'wb') as f:
        async for ch in com.stream():
            if ch['type'] == 'audio': f.write(ch['data'])
            elif ch['type'] == 'WordBoundary':
                words.append([ch['text'], round(ch['offset'] / 1e7, 3), round((ch['offset'] + ch['duration']) / 1e7, 3)])
    return words
async def one(seg, sem, meta):
    async with sem:
        for k in range(12):
            t = time.time()
            try:
                w = await asyncio.wait_for(once(seg), 60)
                if os.path.getsize(f'{OUT}/{seg["id"]}.mp3') > 1000 and w:
                    meta[seg['id']] = {'say': seg['say'], 'words': w}
                    print(seg['id'], len(w), 'words', round(time.time() - t, 1), 's', flush=True); return True
                print('empty', seg['id'], flush=True)
            except Exception as e:
                print('retry', seg['id'], k, repr(e)[:150], flush=True)
            await asyncio.sleep(4 + 4 * k)
    return False
async def main():
    meta = {}; sem = asyncio.Semaphore(3)
    ok = await asyncio.gather(*[one(s, sem, meta) for s in S['segments']])
    json.dump(meta, open(f'{OUT}/words.json', 'w'), indent=1, ensure_ascii=False)
    print('done', sum(ok), '/', len(ok), flush=True)
    if not all(ok): sys.exit(1)
asyncio.run(main())
