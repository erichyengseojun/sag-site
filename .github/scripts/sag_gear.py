# 세에모 공용 장비 시트(비공개)를 서비스 계정으로 읽어 공개해도 되는 열만 data/gear.json으로 만든다.
# 가져오는 열: 종류(B), 작동 방식(D), 장비(E), 수량(F), 특이사항(I). 구매자(C)·출처(G)·가격(H)과 다른 탭은 읽지 않는다.
import json, os, sys, urllib.parse
key = os.environ.get('SAG_SA_KEY', '').strip()
if not key:
    print('SAG_SA_KEY 없음: 건너뜀'); sys.exit(0)
from google.oauth2 import service_account
from google.auth.transport.requests import AuthorizedSession
cred = service_account.Credentials.from_service_account_info(
    json.loads(key), scopes=['https://www.googleapis.com/auth/spreadsheets.readonly'])
sheet = os.environ['SAG_SHEET_ID']
s = AuthorizedSession(cred)
def get(rng):
    r = s.get(f'https://sheets.googleapis.com/v4/spreadsheets/{sheet}/values/' + urllib.parse.quote(rng))
    r.raise_for_status()
    return r.json().get('values', [])
def col(c):
    return [(r[0] if r else '').strip() for r in get(f'시트1!{c}1:{c}200')]
B, D, E, F, I = (col(c) for c in 'BDEFI')
n = max(len(B), len(E))
pad = lambda a: a + [''] * (n - len(a))
B, D, E, F, I = map(pad, (B, D, E, F, I))
CATS = {'소총', '권총', '장비', '부품', '조준경', '소모품', '배터리'}
rows = [[B[i], D[i], E[i], F[i], I[i]] for i in range(n) if B[i] in CATS and E[i]]
if len(rows) < 5:
    print('행이 너무 적어 건너뜀:', len(rows)); sys.exit(0)
os.makedirs(sys.argv[1], exist_ok=True)
with open(os.path.join(sys.argv[1], 'gear.json'), 'w') as f:
    json.dump({'rows': rows}, f, ensure_ascii=False, separators=(',', ':'))
print('장비', len(rows), '행')
