import json
d = json.load(open('memory/cron-state.json'))
dates = ['2026-12-02', '2026-12-04', '2026-12-06']
by_date = {dd: [] for dd in dates}
for name, s in d.items():
    ls = (s.get('last_success') or '')
    for dd in dates:
        if ls.startswith(dd):
            by_date[dd].append((name, ls))
for dd, lst in by_date.items():
    print(dd, len(lst))
    for name, ls in sorted(lst, key=lambda x: x[1]):
        print(' ', name, ls)
