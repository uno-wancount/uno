import json, os, urllib.request

START = int(os.environ.get('START', '0') or '0')
LIMIT = int(os.environ.get('LIMIT', '150') or '150')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'

def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Referer': 'https://www.cademedia.com/'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()

with urllib.request.urlopen(urllib.request.Request(
        'https://raw.githubusercontent.com/Kotzyy/Database/main/tebakgambar.json',
        headers={'User-Agent': UA}), timeout=30) as r:
    data = json.load(r)

os.makedirs('images', exist_ok=True)
manifest = []
items = data[START:START + LIMIT]
ok = fail = 0
for item in items:
    idx = int(item.get('index', 0))
    url = str(item.get('pertanyaan', ''))
    try:
        status, body = fetch(url)
        if status != 200 or len(body) < 1000:
            raise RuntimeError(f'status {status} size {len(body)}')
        ext = '.png' if body[:4] == b'\x89PNG' else '.jpg'
        fname = f'{idx:04d}{ext}'
        with open(os.path.join('images', fname), 'wb') as f:
            f.write(body)
        manifest.append({'index': idx, 'file': fname, 'jawaban': item.get('jawaban', ''),
                         'deskripsi': item.get('deskripsi', '')})
        ok += 1
    except Exception as e:
        fail += 1
        print('gagal', idx, e)
with open('manifest.json', 'w') as f:
    json.dump(manifest, f, ensure_ascii=False, indent=1)
print(f'selesai: berhasil {ok}, gagal {fail}, total {len(items)}')
