#!/usr/bin/env python3
"""把 main 分支的 www/index.html 轉成本分支（網站）的 index.html。

用法（在 gh-pages 分支的資料夾執行）：python3 tools/build_from_www.py <main 的 www/index.html>
任何一處對不上就停止，不會寫入；計算程式與稅制參數原封不動。
"""
import pathlib, re, sys

HEAD = '''<meta name="robots" content="noindex">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" href="icons/icon-192.png">
'''
RULES = [
    (r'<link rel="preconnect"[^>]*>\n<link href="https://fonts[^>]*>\n', ''),
    (r'<meta name="claude:search"[^>]*>\n', HEAD),
    (r'"Noto Sans TC",system-ui', '"PingFang TC","Noto Sans TC",system-ui'),
    (r'"Inter Tight","Noto Sans TC",sans-serif', '"Inter Tight","PingFang TC","Noto Sans TC",sans-serif'),
    (r'<p>每次開啟會請 Claude 搜尋[^<]*</p>', '<p>本版可離線使用，稅制參數內建於程式中；連網開啟時會自動取得本站發布的新版。輸入的數字只存在這台裝置。</p>'),
    (r'</script>\n</body>', "</script>\n<script>\nif('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js');\n</script>\n</body>"),
]
script = lambda s: re.search(r'<script>\n\{.*?\n\}\n\n</script>', s, re.S).group(0)

src = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
out = src
for pat, new in RULES:
    out, n = re.subn(pat, lambda _: new, out)
    if n != 1:
        sys.exit(f'預期一處、實際 {n} 處，已停止：{pat}')
if script(src) != script(out):
    sys.exit('計算程式不一致，已停止')
(pathlib.Path(__file__).resolve().parent.parent / 'index.html').write_text(out, encoding='utf-8')
print('完成，參數版本', re.search(r"const BUILT='([\d-]+)'", out).group(1))
