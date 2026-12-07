"""Checks a pull request in this repo. Standard library only; the toolkit's `python dnd.py players-sync` keeps it current.

    python tools/check.py --base origin/main --head pr --author <github user>     (the GitHub check)
    python tools/check.py                                                         (every character here, no scope check)

A pull request may only change files in characters/<folder>/ of its author's own characters, and the files must be
valid. Errors fail the check; warnings are shown but let it through. The files are only read, never run.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
ALLOWED_FILES = {'character.json', 'inventory.json', 'backstory.md'}
IMAGE_TYPES = {'.png', '.jpg', '.jpeg', '.webp'}
MAX_FILE = 5 * 1024 * 1024
SCORES = ['STR', 'DEX', 'CON', 'INT', 'WIS', 'CHA']
STATUSES = {'alive', 'dead', 'retired', 'benched'}
SPELL_SECTIONS = ('character.json', 'inventory.json')


def git(*a):
    return subprocess.run(['git', '-C', str(ROOT), *a], capture_output=True, text=True)


def players():
    """players.yaml: `github-user: Player Name` per line; `github-user: dm` can change anything."""
    out = {}
    for line in (ROOT / 'players.yaml').read_text(encoding='utf-8').splitlines():
        line = line.split('#')[0].strip()
        if ':' in line:
            k, v = line.split(':', 1)
            out[k.strip().lower()] = v.strip().strip('"\'')
    return out


def allowed():
    f = ROOT / 'tools' / 'allowed.json'
    return json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}


class Source:
    """Files of a git ref (the pull request), or of the working folder."""
    def __init__(self, ref=None):
        self.ref = ref

    def read(self, path):
        if self.ref is None:
            f = ROOT / path
            return f.read_bytes() if f.is_file() else None
        r = subprocess.run(['git', '-C', str(ROOT), 'show', f'{self.ref}:{path}'], capture_output=True)
        return r.stdout if r.returncode == 0 else None

    def size(self, path):
        if self.ref is None:
            f = ROOT / path
            return f.stat().st_size if f.is_file() else None
        r = git('cat-file', '-s', f'{self.ref}:{path}')
        return int(r.stdout) if r.returncode == 0 else None


def json_type(v):
    return ('null' if v is None else 'boolean' if isinstance(v, bool) else 'number' if isinstance(v, (int, float))
            else 'string' if isinstance(v, str) else 'list' if isinstance(v, list) else 'object')


def entry_problems(c, entry_types):
    """Messages for list entries (attacks, features...) missing a key, with an unknown key or a key of the wrong type."""
    out = []

    def one(where, e, types):
        if not isinstance(e, dict):
            return out.append(f'{where} must be {{...}} with the keys {", ".join(types)}')
        miss = [k for k in types if k not in e]
        if miss:
            out.append(f'{where} "{e.get("name") or e.get("class") or ""}" is missing: {", ".join(miss)}')
        for k, v in e.items():
            if k not in types:
                out.append(f'{where} "{e.get("name") or ""}" has an unknown key "{k}"')
            elif json_type(v) not in types[k]:
                out.append(f'{where} "{e.get("name") or ""}": "{k}" must be {" or ".join(types[k])}')
    for field in ('classes', 'attacks', 'features', 'trackers', 'magic_items'):
        for e in c.get(field) or [] if isinstance(c.get(field), list) else []:
            one(field, e, entry_types[field])
    sp = c.get('spells')
    if isinstance(sp, dict) and isinstance(sp.get('list'), dict):
        for lv, es in sp['list'].items():
            for e in es if isinstance(es, list) else []:
                one(f'spells level {lv}', e, entry_types['spell'])
    return out


def check_character(folder, src, errors, warnings, owner=None, base=None):
    here = f'characters/{folder}'

    def err(m): errors.append(f'{here}: {m}')
    def warn(m): warnings.append(f'{here}: {m}')

    raw = src.read(f'{here}/character.json')
    if raw is None:
        return err('character.json is missing')
    try:
        c = json.loads(raw.decode('utf-8'))
    except (ValueError, UnicodeDecodeError) as e:
        return err(f'character.json is not valid JSON ({e})')
    if not isinstance(c, dict):
        return err('character.json must be one JSON object, in curly braces')
    al = allowed()
    fields = al.get('fields', {})        # every field: the JSON types it may hold
    inv_keys = al.get('inventory', [])   # the fields that may live in inventory.json instead
    inv_raw = src.read(f'{here}/inventory.json')
    try:
        inv_data = json.loads(inv_raw.decode('utf-8')) if inv_raw is not None else {}
    except (ValueError, UnicodeDecodeError):
        inv_data = {}
    if not isinstance(inv_data, dict):
        inv_data = {}
    both = {**c, **{k: v for k, v in inv_data.items() if k in inv_keys}}
    missing = [k for k in fields if k not in both]
    if missing:
        err(f'missing fields: {", ".join(missing)}. Every field stays in the file, empty when unused (copy them from template/)')
    for k in c:
        if fields and k not in fields and not k.startswith('_'):
            err(f'unknown field "{k}" (check the spelling; the README lists every field)')
    for k, v in both.items():
        if k in fields and json_type(v) not in fields[k]:
            err(f'"{k}" must be {" or ".join(fields[k])} (it is {json_type(v)})')
    if al.get('entries'):
        for m in entry_problems(both, al['entries']):
            err(m)
    for k in ('name', 'class', 'level', 'scores'):
        if c.get(k) in (None, '', {}):
            err(f'"{k}" is required')
    if not str(c.get('name', '')).strip():
        err('"name" is empty')
    lvl = c.get('level')
    if not isinstance(lvl, int) or isinstance(lvl, bool) or not 1 <= lvl <= 20:
        err(f'"level" must be a whole number from 1 to 20 (it is {lvl!r})')
    sc = c.get('scores')
    if isinstance(sc, dict):
        if sorted(sc) != sorted(SCORES):
            err('"scores" needs exactly STR, DEX, CON, INT, WIS and CHA')
        for k, v in sc.items():
            if not isinstance(v, int) or isinstance(v, bool) or not 1 <= v <= 30:
                err(f'score {k} must be a whole number from 1 to 30 (it is {v!r})')
    elif sc is not None:
        err('"scores" must look like {"STR": 10, "DEX": 10, ...}')
    classes = al.get('classes', {})
    if classes and c.get('class') not in classes:
        err(f'class "{c.get("class")}" isn\'t one of: {", ".join(sorted(classes))}')
    sub = c.get('subclass')
    if sub and classes.get(c.get('class')) is not None and sub not in classes[c['class']]:
        warn(f'subclass "{sub}" isn\'t in the list for {c.get("class")}; check the spelling')
    for key, label in (('races', 'race'), ('backgrounds', 'background')):
        v = c.get(label)
        if v and al.get(key) and v not in al[key]:
            warn(f'{label} "{v}" isn\'t in the list; check the spelling')
    if al.get('alignments') and c.get('alignment') and c['alignment'] not in al['alignments']:
        warn(f'alignment "{c["alignment"]}" isn\'t one of the usual nine')
    st = str(c.get('status', 'alive')).lower()
    if st not in STATUSES:
        err(f'"status" must be alive, dead, retired or benched (it is {c.get("status")!r})')
    skills = c.get('skills') or {}
    if isinstance(skills, dict) and al.get('skills'):
        for s in list(skills.get('proficient', [])) + list(skills.get('expertise', [])):
            if s not in al['skills']:
                err(f'"{s}" isn\'t a skill (check the spelling)')
        for s in skills.get('expertise', []):
            if s not in skills.get('proficient', []):
                err(f'"{s}" has expertise but isn\'t in "proficient"')
    for k in ('ac', 'hp_max', 'speed'):
        v = c.get(k)
        if k != 'speed' and v is not None and (not isinstance(v, int) or isinstance(v, bool) or v < 0):
            err(f'"{k}" must be a whole number (it is {v!r})')
    for k in ('ac', 'hp_max'):
        if k in c and c[k] is None:
            warn(f'"{k}" is null: the sheet works it out; write the real number when you know it')
    if isinstance(lvl, int) and isinstance(c.get('hp_max'), int) and c['hp_max'] > 20 * lvl + 40:
        warn(f'hp_max {c["hp_max"]} looks too high for level {lvl}')
    blob = raw.decode('utf-8', 'ignore')
    if re.search(r'\{\{|"\[[^\]"]+\]"', blob):
        err('there are leftover template placeholders ({{...}} or [BRACKETS])')
    # who the character belongs to
    if owner is not None:
        if str(c.get('player', '')).strip().lower() != owner.lower():
            err(f'"player" must be "{owner}" (it is {c.get("player")!r})')
        if base is not None:
            old = base.read(f'{here}/character.json')
            if old:
                try:
                    oldp = str(json.loads(old.decode('utf-8')).get('player', '')).strip().lower()
                except ValueError:
                    oldp = ''
                if oldp and oldp != owner.lower():
                    err(f'this character belongs to {oldp!r}, not to you')
    inv = src.read(f'{here}/inventory.json')
    if inv is not None:
        try:
            i = json.loads(inv.decode('utf-8'))
            if not isinstance(i, dict):
                raise ValueError('not an object')
            for k in i:
                if k not in (inv_keys or ('coins', 'equipment', 'worn', 'magic_items')) and not k.startswith('_'):
                    err(f'inventory.json: unknown field "{k}"')
        except ValueError as e:
            err(f'inventory.json is not valid JSON ({e})')


def check_path(path, src, errors):
    """The rules for one changed file."""
    parts = pathlib.PurePosixPath(path).parts
    if len(parts) < 3 or parts[0] != 'characters':
        return False
    rest = parts[2:]
    name = rest[-1]
    if len(rest) == 1 and name in ALLOWED_FILES:
        pass
    elif rest[0] == 'images' and pathlib.PurePosixPath(name).suffix.lower() in IMAGE_TYPES:
        pass
    elif rest[0] == 'versions' and len(rest) == 2 and re.fullmatch(r'level-\d\d\.json', name):
        pass
    else:
        errors.append(f'{path}: files of this kind aren\'t allowed here (character.json, inventory.json, backstory.md, images/, versions/)')
        return True
    size = src.size(path)
    if size and size > MAX_FILE:
        errors.append(f'{path}: {size // 1024} KB is too big (the limit is {MAX_FILE // 1024} KB)')
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base')
    ap.add_argument('--head')
    ap.add_argument('--author')
    a = ap.parse_args()
    errors, warnings = [], []
    if a.head:
        src, base = Source(a.head), Source(a.base)
        names = players()
        who = (a.author or '').lower()
        owner = names.get(who)
        if owner is None:
            errors.append(f'"{a.author}" isn\'t in players.yaml; ask the DM to add you.')
        changed = git('diff', '--name-status', '--no-renames', f'{a.base}...{a.head}').stdout.splitlines()
        folders = set()
        for line in changed:
            status, _, path = line.partition('\t')
            if owner == 'dm':
                continue
            if status == 'D':
                errors.append(f'{path}: deleting files isn\'t allowed; ask the DM (set "status" to retired instead)')
                continue
            if not check_path(path, src, errors):
                errors.append(f'{path}: you can only change files inside characters/<your character>/')
                continue
            folders.add(pathlib.PurePosixPath(path).parts[1])
        if owner and owner != 'dm':
            for f in sorted(folders):
                check_character(f, src, errors, warnings, owner, base)
        elif owner == 'dm':
            for line in changed:
                parts = line.partition('\t')[2].split('/')
                if len(parts) > 2 and parts[0] == 'characters':
                    folders.add(parts[1])
            for f in sorted(folders):
                check_character(f, src, errors, warnings)
    else:
        src = Source()
        d = ROOT / 'characters'
        for f in sorted(p.name for p in d.iterdir() if p.is_dir()) if d.is_dir() else []:
            check_character(f, src, errors, warnings)
    for w in warnings:
        print('warning:', w)
    for e in errors:
        print('ERROR:', e)
    if errors:
        print(f'\n{len(errors)} problem(s) to fix. Edit the file again; the check runs after every save.')
        return 1
    print('All good.' + (f' ({len(warnings)} warning(s))' if warnings else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
