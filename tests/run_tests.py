"""Compile QuickTables regressions and selected standalone manual examples."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import os, shutil, subprocess, sys
root = Path(__file__).resolve().parents[1]
tests = root / 'tests'
examples = root / 'docs' / 'examples'
engines = [e for e in ('pdflatex', 'lualatex') if shutil.which(e)]
sources = ['smoke.tex', 'auto.tex', 'regression.tex', 'features.tex', 'edges.tex']
ids = ['first-table', 'calc-column', 'preprocess', 'condition-error', 'bars-left', 'bars-right', 'theme-grid', 'custom-theme']
assert engines, 'No TeX engine found'
def compile_one(item):
    engine,kind,file = item
    cwd = root if kind == 'test' else root / 'docs'
    dest = tests / '.build' / engine
    dest.mkdir(parents=True,exist_ok=True)
    source = f'tests/{file}' if kind == 'test' else f'examples/{file}'
    r = subprocess.run([engine,'-interaction=nonstopmode','-halt-on-error',f'-output-directory={dest}',source],
      cwd=cwd,env={**os.environ,'TEXINPUTS':'.:..:'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=60)
    return (engine,kind,file,r.returncode,r.stdout.decode(errors='replace')[-350:])
jobs = [(e,'test',s) for e in engines for s in sources]
jobs += [(e,'example',f'{i}.tex') for e in engines for i in ids]
with ThreadPoolExecutor(max_workers=4) as pool:
    results=list(pool.map(compile_one,jobs))
errors=[r for r in results if r[3] != 0]
print(f'quicktables: {len(results)-len(errors)}/{len(results)} LaTeX compilation checks passed')
for e,k,f,_,tail in errors: print(f'{e} {k} {f}:\n{tail}')
sys.exit(1 if errors else 0)
