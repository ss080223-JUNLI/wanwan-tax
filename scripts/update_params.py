#!/usr/bin/env python3
"""萬萬稅稅制參數工具。

用法：
  python3 scripts/update_params.py --dump              # 印出目前內建參數（JSON）
  python3 scripts/update_params.py updates.json        # 套用更新並把內建版本日改成今天
  python3 scripts/update_params.py updates.json --date 2027-01-05

updates.json 格式：{"inc_ex": 105000, "est_ex_117": 15000000}
key 必須是既有參數，或 est_ex_/gift_ex_/wage_/wh_start_ 加民國三碼年度。
"""
import json, re, sys, datetime, pathlib

HTML = pathlib.Path(__file__).resolve().parent.parent / 'www' / 'index.html'
KEY_NEW = re.compile(r'^(est_ex|gift_ex|wage|wh_start)_1\d\d$')

def load():
    s = HTML.read_text(encoding='utf-8')
    m = re.search(r'const D=\{\n(.*?)\n\};', s, re.S)
    if not m:
        sys.exit('找不到 const D={...}; 區塊')
    params = {k: float(v) if '.' in v else int(v) for k, v in re.findall(r'(\w+):(-?[\d.]+)', m.group(1))}
    return s, m, params

def render(p):
    items = [f'{k}:{v}' for k, v in p.items()]
    lines = [' ' + ','.join(items[i:i + 8]) for i in range(0, len(items), 8)]
    return 'const D={\n' + ',\n'.join(lines) + '\n};'

def main():
    s, m, p = load()
    if len(sys.argv) > 1 and sys.argv[1] == '--dump':
        print(json.dumps(p, ensure_ascii=False, indent=1)); return
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ups = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
    date = sys.argv[sys.argv.index('--date') + 1] if '--date' in sys.argv else datetime.date.today().isoformat()
    changed = []
    for k, v in ups.items():
        if not (k in p or KEY_NEW.match(k)):
            sys.exit(f'不認得的參數：{k}')
        if not isinstance(v, (int, float)) or v <= 0:
            sys.exit(f'{k} 的值必須是正數')
        old = p.get(k)
        if old is not None and k != 'inc_year' and not (0.5 < v / old < 2):
            sys.exit(f'{k} 從 {old} 變成 {v}，變動超過一倍，請人工確認')
        if old != v:
            p[k] = v; changed.append((k, old, v))
    if not changed:
        print('沒有變動'); return
    s = s[:m.start()] + render(p) + s[m.end():]
    s = re.sub(r"const BUILT='[\d-]+';", f"const BUILT='{date}';", s, count=1)
    HTML.write_text(s, encoding='utf-8')
    for k, o, v in changed:
        print(f'{k}: {o} -> {v}')

if __name__ == '__main__':
    main()
