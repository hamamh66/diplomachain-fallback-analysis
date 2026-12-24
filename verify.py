"""Run this distribution's notebook offline and check the exported results."""
import json, tempfile, os
from pathlib import Path
base=Path(__file__).resolve().parent
nb=json.loads((base/'DiplomaChain_MAS_v4.ipynb').read_text())
scope={}
with tempfile.TemporaryDirectory() as folder:
    os.chdir(folder)
    try:
        for cell in nb['cells']:
            if cell['cell_type']=='code':
                exec(''.join(cell['source']).replace('export=False','export=True'),scope)
        for p in Path('diplomachain-results').glob('*.csv'):
            if (base/p.name).exists():
                assert p.read_text()==(base/p.name).read_text()
        assert len(list(Path('diplomachain-results').glob('*.csv')))==2
    finally:
        os.chdir(base)
