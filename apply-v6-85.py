#!/usr/bin/env python3
"""Apply V6.85 to the CURRENT checked-out DevTheChemist site; no dependencies."""
from pathlib import Path
import re
import shutil
import sys
import tempfile
from datetime import datetime

root=Path.cwd()
patch_file=Path(__file__).resolve().with_name('v6-85-layout.css')
if not all((root / x).is_file() for x in ['styles.css','site.js','index.html','teaching.html','blog.html','reaction-wolff-kishner.html']):
    sys.exit('Run this from the repository root (the folder containing index.html and styles.css).')
if not patch_file.is_file():
    sys.exit('Keep v6-85-layout.css beside apply-v6-85.py.')
patch=patch_file.read_text(encoding='utf-8').strip()
changes={}

def stage(p,s):
    if p.read_text(encoding='utf-8') != s: changes[p]=s

css=root/'styles.css'
s=css.read_text(encoding='utf-8')
# Retain the previous WK rules even after changing the page's source URL.
s=s.replace('data-article-url$="/wolff-kishner-reduction"','data-article-url$="/reaction-wolff-kishner.html"').replace("data-article-url$='/wolff-kishner-reduction'","data-article-url$='/reaction-wolff-kishner.html'")
s=re.sub(r'/\* BEGIN V6\.85[^\n]*\*/.*?/\* END V6\.85 \*/\s*','',s,flags=re.S)
stage(css,s.rstrip()+'\n\n'+patch+'\n')

# Change only Reaction Repo page-source metadata and branded original-entry links.
# Existing bibliographic references and all diagram files remain intact.
source_attr=re.compile(r'(\bdata-article-url\s*=\s*)([\"\'])https?://(?:www\.)?reactionrepo\.com/[^\"\']*\2',re.I)
original_anchor=re.compile(r'<a\b[^>]*\bhref\s*=\s*([\"\'])https?://(?:www\.)?reactionrepo\.com/[^\"\']*\1[^>]*>\s*(?:Original\s+)?Reaction\s*Repo(?:\s+entry)?\s*(?:↗|→|&rarr;)?\s*</a>',re.I)
for p in sorted(root.glob('*.html')):
    if p.name=='editor.html': continue
    t=p.read_text(encoding='utf-8')
    t=source_attr.sub(lambda m:m.group(1)+m.group(2)+'./'+p.name+m.group(2),t)
    t=original_anchor.sub('',t)
    stage(p,t)

# Resolve local page metadata for the existing AI share actions (absolute URL).
js=root/'site.js'
s=js.read_text(encoding='utf-8')
s=s.replace("+'\\nSource: '+page.dataset.articleUrl+", "+'\\nSource: '+new URL(page.dataset.articleUrl || location.href, location.href).href+")
# Actual source has the literal '\\nSource: ' JS string following the title expression.
stage(js,s)

if not changes:
    print('V6.85 is already applied.');sys.exit(0)
backup=Path(tempfile.mkdtemp(prefix='devthechemist-v6-85-backup-'))
for p in changes:
    shutil.copy2(p,backup/p.name)
for p,s in changes.items():
    p.write_text(s,encoding='utf-8')
    print('Updated',p.name)
print('Backup:',backup)
# Warn rather than silently remove citations/unknown external assets.
for p in sorted(root.glob('*.html')):
    if re.search(r'reaction[\s-]?repo',p.read_text(encoding='utf-8'),re.I):
        print('Review remaining source mention in',p.name)
print('Refresh the local browser preview. Review git diff before committing.')
