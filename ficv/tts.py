'''Voiceover for the FICCI award video (runs on GitHub Actions).   python ficv/tts.py ficv/script.json OUT
Writes OUT/<id>.mp3 for every segment and OUT/words.json with word timings (seconds) for the captions.'''
import asyncio, json, os, sys, time
import edge_tts
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
async def one(seg):
    words = []
    try: com = edge_tts.Communicate(seg['say'], S['voice'], rate=S.get('rate', '+0%'), boundary='WordBoundary')
    except TypeError: com = edge_tts.Communicate(seg['say'], S['voice'], rate=S.get('rate', '+0%'))
    with open(f'{OUT}/{seg["id"]}.mp3', 'wb') as f:
        async for ch in com.stream():
            if ch['type'] == 'audio': f.write(ch['data'])
            elif ch['type'] == 'WordBoundary':
                words.append([ch['text'], round(ch['offset'] / 1e7, 3), round((ch['offset'] + ch['duration']) / 1e7, 3)])
    return words
meta = {}
for seg in S['segments']:
    for k in range(8):
        try:
            meta[seg['id']] = {'say': seg['say'], 'words': asyncio.run(one(seg))}
            if os.path.getsize(f'{OUT}/{seg["id"]}.mp3') > 1000: break
        except Exception as e:
            print('retry', seg['id'], repr(e)[:120], flush=True)
        time.sleep(5 + 5 * k)
    else:
        sys.exit(f'failed: {seg["id"]}')
    print(seg['id'], len(meta[seg['id']]['words']), 'words', flush=True)
json.dump(meta, open(f'{OUT}/words.json', 'w'), indent=1, ensure_ascii=False)
