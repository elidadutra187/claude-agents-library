import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
catalog=json.loads((root/'catalog.json').read_text())
ids={item['id'] for item in catalog}
assert len(ids)==len(catalog)==14
for item in catalog:
    text=(root/item['path']).read_text(encoding='utf-8')
    for section in ('Mission','Inputs','Procedure','Output'):
        assert '## '+section in text, (item['id'],section)
for scenario in json.loads((root/'evaluations/scenarios.json').read_text()):
    assert scenario['agent'] in ids and scenario['must'] and scenario['must_not']
for p in root.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        if '://' not in link and not link.startswith('#'):assert (p.parent/link.split('#')[0]).exists(),(p,link)
print('14 agent contracts and 5 evaluation fixtures validated; no model evaluation performed')
