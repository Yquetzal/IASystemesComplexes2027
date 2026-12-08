"""Report French texts changed since the matching English revision."""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
def git(*args):
    return subprocess.check_output(['git', *args], cwd=root, text=True).strip()

pending = []
for fr in sorted((root / 'content').rglob('*.md')):
    name = fr.relative_to(root / 'content')
    if name.parts[0] == 'en':
        continue
    en = root / 'content/en' / name
    if not en.exists():
        pending.append(f'{name} (traduction absente)')
        continue
    if '{{organisers}}' in en.read_text() and name.as_posix() == 'organisateurs.md':
        continue
    revision = git('log', '-1', '--format=%H', '--', str(en))
    if not revision or git('diff', '--name-only', revision, '--', str(fr)):
        pending.append(str(name))
print('À relire : ' + ', '.join(pending) if pending else 'Traductions Markdown à jour selon Git.')
