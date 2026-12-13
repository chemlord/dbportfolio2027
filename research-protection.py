"""Run locally; requires pip install cryptography beautifulsoup4. Never publish private input files."""
import argparse,base64,getpass,json,os
from pathlib import Path
from bs4 import BeautifulSoup
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
def key(p,s,n):return PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=s,iterations=n).derive(p.encode())
def dec(s):return base64.b64decode(s)
def enc(b):return base64.b64encode(b).decode()
a=argparse.ArgumentParser();a.add_argument('page',type=Path);a.add_argument('--content',type=Path,help='New private HTML fragment (outside public directory)');args=a.parse_args()
soup=BeautifulSoup(args.page.read_text(),'html.parser');node=soup.select_one('.gate-payload');p=json.loads(node.string)
if args.content: raw=args.content.read_bytes()
else: raw=AESGCM(key(getpass.getpass('Current password: '),dec(p['salt']),p['iterations'])).decrypt(dec(p['iv']),dec(p['data']),None)
new=getpass.getpass('New strong password: ');confirm=getpass.getpass('Confirm password: ')
if new!=confirm or len(new)<16:raise SystemExit('Passwords must match and contain at least 16 characters.')
salt=os.urandom(16);iv=os.urandom(12);n=600000;node.string=json.dumps({'salt':enc(salt),'iv':enc(iv),'data':enc(AESGCM(key(new,salt,n)).encrypt(iv,raw,None)),'iterations':n},separators=(',',':'));args.page.write_text(str(soup));print('Encrypted page updated. Regenerate the standalone preview if needed.')
