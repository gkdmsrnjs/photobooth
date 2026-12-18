#!/usr/bin/env python3
"""index.html + frames.js + frames/*.png 를 파일 하나(photobooth.html)로 합칩니다.
더블클릭으로 열어도 동작하도록 프레임 이미지를 data URI로 넣습니다.
사용법:  python3 build_standalone.py
"""
import base64, mimetypes, pathlib, re

root = pathlib.Path(__file__).resolve().parent
html = (root / 'index.html').read_text(encoding='utf-8')
frames = (root / 'frames.js').read_text(encoding='utf-8')

def inline(m):
    path = root / m.group(2)
    mime = mimetypes.guess_type(path.name)[0] or 'image/png'
    raw = path.read_bytes()
    try:  # 용량을 줄이려고 WebP(투명도 무손실)로 변환해서 넣음
        import io
        from PIL import Image
        buf = io.BytesIO()
        Image.open(path).save(buf, 'WEBP', quality=90, method=6)
        if len(buf.getvalue()) < len(raw):
            raw, mime = buf.getvalue(), 'image/webp'
    except Exception:
        pass
    data = base64.b64encode(raw).decode('ascii')
    return f"{m.group(1)}'data:{mime};base64,{data}'"

head, sep, body = frames.partition('window.PHOTOBOOTH_FRAMES')
frames = head + sep + re.sub(r"((?:src|bg):\s*)'([^']+)'", inline, body)
tag = '''<script>document.write('<script src="frames.js?t=' + Date.now() + '"><\\/script>');</script>'''
assert tag in html, 'index.html 안에서 frames.js 스크립트 태그를 찾지 못했어요'
html = html.replace(tag, '<script>\n' + frames + '\n</script>')
# 촬영 준비 화면 배경용 글자·로고 그림(frames/art-*.webp)도 넣음
html = re.sub(r'()"(frames/art-[^"]+)"', inline, html)
for lib in ['qrcode.js']:
    t = f'<script src="{lib}"></script>'
    if t in html:
        html = html.replace(t, '<script>\n' + (root / lib).read_text(encoding='utf-8') + '\n</script>')
out = root / 'photobooth.html'
out.write_text(html, encoding='utf-8')
print(f'만들었어요: {out}  ({out.stat().st_size / 1e6:.1f} MB)')
