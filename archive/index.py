"""Offline catalog. Source repositories are read as Git objects, never imported."""
import argparse
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
BASE = 'b7dae73753ae4910f5373422d4dd76635c24e6bc'
URL = 'https://github.com/bombadil-labs/groovy-commutator'
PULLS = json.loads((HERE/'pulls.json').read_text())
HEADS = {p['number']:p['head'] for p in PULLS}
OUTPUT = HERE/'catalog.json'


def build(repo):
    def git(*args):
        return subprocess.check_output(['git','-C',repo,*args],text=True)

    def read(pin):
        paths = set(git('ls-tree','-r','--name-only',pin).splitlines())
        def file(path):
            return json.loads(git('show',pin+':'+path))
        notes = {}
        for path in sorted(paths):
            if path=='site/content/research.json' or (
                    path.startswith('site/content/research/') and path.endswith('.json')):
                for r in file(path):
                    if r['slug'] in notes:
                        raise ValueError('duplicate note '+r['slug'])
                    notes[r['slug']] = {k:r[k] for k in ('title','source','evidence','topic')}
        graph = file('site/content/knowledge.json')
        nodes = {n['id']:{k:n[k] for k in ('title','kind','source','status','research')}
                 for n in graph['nodes']}
        if len(nodes)!=len(graph['nodes']):
            raise ValueError('duplicate node')
        for item in [*notes.values(),*nodes.values()]:
            if item['source'] not in paths:
                raise ValueError(item['source'])
        for edge in graph['edges']:
            if {edge['source'],edge['target']} - nodes.keys():
                raise ValueError(edge)
        edges = sorted([e['source'],e['type'],e['target']] for e in graph['edges'])
        return {'notes':notes,'nodes':nodes,'edges':edges}

    base = read(BASE)
    out = {'main':BASE,**base,'drafts':{}}
    for number,pin in HEADS.items():
        if number < 330:
            git('merge-base','--is-ancestor',pin,HEADS[330])
            continue
        tree = read(pin)
        delta = {k:{name:v for name,v in tree[k].items() if base[k].get(name)!=v}
                 for k in ('notes','nodes')}
        delta['added_edges'] = [e for e in tree['edges'] if e not in base['edges']]
        delta['removed_edges'] = [e for e in base['edges'] if e not in tree['edges']]
        delta['new_notes_on_disk'] = [p for p in git('diff','--diff-filter=A','--name-only',
            BASE,pin,'--','docs/research').splitlines() if p.endswith('.md') and p.count('/')==2]
        out['drafts'][str(number)] = delta
    return json.dumps(out,sort_keys=True,indent=2,ensure_ascii=False)+'\n'


def search(data, term):
    for label,tree,pin in [('main',data,data['main'])]+[
            ('draft #'+n,d,HEADS[int(n)]) for n,d in data['drafts'].items()]:
        seen=set()
        for kind in ('nodes','notes'):
            for key,item in tree[kind].items():
                seen.add(item['source'])
                if term in (key+' '+str(item)).casefold():
                    status = item.get('status',item.get('evidence'))
                    yield f"{label} [{status}] {item['title']}\n  {URL}/blob/{pin}/{item['source']}"
        for path in tree.get('new_notes_on_disk',[]):
            if path not in seen and term in path.casefold():
                yield f"{label} [unindexed] {URL}/blob/{pin}/{path}"


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('term',nargs='?')
    parser.add_argument('--verify',metavar='SOURCE_CLONE')
    args=parser.parse_args()
    if args.verify:
        if build(args.verify)!=OUTPUT.read_text():
            raise SystemExit('Archive mismatch')
        print('Pins, source paths, integration ancestry and index verified.')
    elif args.term:
        for line in search(json.loads(OUTPUT.read_text()),args.term.casefold()):
            print(line)
    else:
        parser.error('give a search term or --verify SOURCE_CLONE')
