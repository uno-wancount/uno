import asyncio, os, urllib.request, urllib.parse
import edge_tts

TEXT = 'WAWAN X HOUND'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
os.makedirs('samples', exist_ok=True)

VOICES = [
    ('edge-id-ardi', 'id-ID-ArdiNeural'),
    ('edge-id-gadis', 'id-ID-GadisNeural'),
    ('edge-en-aria', 'en-US-AriaNeural'),
    ('edge-en-guy', 'en-US-GuyNeural'),
    ('edge-en-sonia-gb', 'en-GB-SoniaNeural'),
    ('edge-ja-nanami', 'ja-JP-NanamiNeural'),
]

async def gen_edge():
    for label, voice in VOICES:
        path = f'samples/{label}.mp3'
        try:
            await edge_tts.Communicate(TEXT, voice).save(path)
            ok = os.path.exists(path) and os.path.getsize(path) > 1000
            print(label, voice, 'OK' if ok else 'KOSONG', os.path.getsize(path) if os.path.exists(path) else 0)
        except Exception as e:
            print(label, voice, 'GAGAL', e)

def gen_google():
    for label, tl in [('google-id', 'id'), ('google-en', 'en')]:
        path = f'samples/{label}.mp3'
        try:
            url = 'https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=' + tl + '&q=' + urllib.parse.quote(TEXT)
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                body = r.read()
            if len(body) < 1000:
                raise RuntimeError(f'ukuran {len(body)}')
            open(path, 'wb').write(body)
            print(label, 'OK', len(body))
        except Exception as e:
            print(label, 'GAGAL', e)

asyncio.run(gen_edge())
gen_google()
print('selesai:', sorted(os.listdir('samples')))
