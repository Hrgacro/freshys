"""Sažetak dnevne arhive cijena (cijene.dev, javni cjenici trgovina po NN 132/2026):
za svaki lanac popis proizvoda s brojem poslovnica u kojima se prodaje (i u Osijeku) i rasponom cijena.
Pokretanje: python3 sazmi.py arhiva.zip izlazna/mapa"""
import csv, gzip, io, json, sys, zipfile

zf = zipfile.ZipFile(sys.argv[1]); out = sys.argv[2]
import os; os.makedirs(out, exist_ok=True)
names = zf.namelist()
chains = sorted({n.split('/')[0] for n in names if n.count('/') == 1 and n.endswith('products.csv')})
summary = {'arhiva': os.path.basename(sys.argv[1]), 'lanci': {}}
rd = lambda n: csv.DictReader(io.TextIOWrapper(zf.open(n), encoding='utf-8', newline=''))
for ch in chains:
    try:
        os_st, n_st = set(), 0
        if ch + '/stores.csv' in names:
            for r in rd(ch + '/stores.csv'):
                n_st += 1
                if 'osijek' in (r.get('city') or '').lower(): os_st.add(r['store_id'])
        agg = {}
        for r in rd(ch + '/prices.csv'):
            if (r.get('available') or '') == '0': continue
            a = agg.get(r['product_id'])
            if a is None: a = agg[r['product_id']] = [0, 0, None, None]
            a[0] += 1
            if r['store_id'] in os_st: a[1] += 1
            try:
                p = float(r.get('price') or 'nan')
                if p == p: a[2] = p if a[2] is None else min(a[2], p); a[3] = p if a[3] is None else max(a[3], p)
            except ValueError: pass
        n_pr = 0
        with gzip.open(os.path.join(out, ch + '.csv.gz'), 'wt', encoding='utf-8', newline='') as f:
            w = csv.writer(f); w.writerow(['product_id', 'barcode', 'name', 'brand', 'category', 'unit', 'quantity', 'n', 'n_os', 'min', 'max'])
            for r in rd(ch + '/products.csv'):
                a = agg.get(r['product_id'], [0, 0, None, None])
                w.writerow([r['product_id'], r.get('barcode', ''), r.get('name', ''), r.get('brand', ''), r.get('category', ''), r.get('unit', ''), r.get('quantity', ''), a[0], a[1], a[2] if a[2] is not None else '', a[3] if a[3] is not None else '']); n_pr += 1
        summary['lanci'][ch] = {'poslovnica': n_st, 'u_osijeku': len(os_st), 'proizvoda': n_pr}
        print(ch, summary['lanci'][ch], flush=True)
    except Exception as e:
        summary['lanci'][ch] = {'greska': str(e)[:200]}; print(ch, 'GREŠKA', e, flush=True)
json.dump(summary, open(os.path.join(out, 'lanci.json'), 'w'), ensure_ascii=False, indent=1)
