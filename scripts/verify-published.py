"""Reject a deployment that still serves an old site or a missing PDF."""
import os, time, urllib.request

origin = 'https://n1ro02.github.io'
version = os.environ.get('GITHUB_SHA', 'verify')
for attempt in range(24):
    try:
        def read(path, limit=None):
            request = urllib.request.Request(origin + path + '?v=' + version,
                headers={'Cache-Control': 'no-cache', 'User-Agent': 'Nero-blog-check'})
            with urllib.request.urlopen(request, timeout=20) as response:
                if response.status != 200:
                    raise RuntimeError('Unexpected HTTP status: ' + str(response.status))
                return response.read() if limit is None else response.read(limit)
        page = read('/2026/12/11/csapp-2016/').decode('utf-8')
        assert 'CSAPP 2016' in page and '/assets/pdf/CSAPP_2016.pdf' in page
        assert read('/assets/pdf/CSAPP_2016.pdf', 5) == b'%PDF-'
        home = read('/').decode('utf-8')
        assert '/2026/12/11/csapp-2016/' in home
        print('Verified live reading page, homepage link and PDF header (HTTP 200).')
        break
    except Exception as error:
        print(f'Attempt {attempt + 1}: {error}', flush=True)
        if attempt == 23:
            raise
        time.sleep(10)
