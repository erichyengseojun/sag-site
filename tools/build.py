# 세에모 SAG 사이트 빌드: sag.muruk.kr
# 사용법: python3 tools/build.py  (모든 페이지 index.html을 다시 만든다. HTML을 직접 고치지 말고 이 파일을 고칠 것)
import os
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # 저장소 맨 위 폴더
INSTA = 'https://www.instagram.com/sejong_airsoftgroup/'
FORM = 'https://forms.gle/rNJGHXMUGV7WLDjZ9'

MENU = [('about', '소개'), ('activity', '활동'), ('gear', '공용 장비'), ('start', '입문 가이드'),
        ('shooting', '사격'), ('game', '서바이벌 게임'), ('rules', '회칙'), ('join', '가입·FAQ')]


def head(title, desc, path):
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="/sag.css">
<link rel="icon" type="image/png" href="/img/icon.png">
<link rel="apple-touch-icon" href="/img/icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="세에모 SAG">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://sag.muruk.kr/{path}">
<meta property="og:image" content="https://sag.muruk.kr/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
</head>
<body>
'''


def nav(cur):
    items = ''.join(
        f'<a href="/{k}/"{" class=\"on\"" if k == cur else (" class=\"cta\"" if k == "join" else "")}>{v}</a>'
        for k, v in MENU)
    return f'''<header class="top"><div class="in">
  <a class="brand" href="/"><img src="/img/icon.png" alt="">세에모 SAG<small>세종대 에어소프트 소모임</small></a>
  <nav class="menu">{items}</nav>
</div></header>
'''


FOOT = f'''<footer class="foot"><div class="in">
  <div><b>세에모 SAG</b> · 세종대학교 에어소프트 소모임 (Sejong Airsoft Group)<br>2024년 5월 창립 · 세종대 학내 비공식 소모임</div>
  <div><a href="{INSTA}" target="_blank" rel="noopener">인스타그램 @sejong_airsoftgroup</a> · <a href="/join/">가입 안내</a> · <a href="/rules/">회칙</a><br>에어소프트건은 사격장·게임장에서만 사용합니다.</div>
</div></footer>
</body>
</html>
'''


def page(slug, title, eyebrow, h1, sub, body, prev=None, nxt=None):
    nx = ''
    if prev or nxt:
        nx = '<div class="next">'
        nx += f'<a href="/{prev[0]}/"><small>← 이전</small><b>{prev[1]}</b></a>' if prev else '<span></span>'
        nx += f'<a class="r" href="/{nxt[0]}/"><small>다음 →</small><b>{nxt[1]}</b></a>' if nxt else '<span></span>'
        nx += '</div>'
    html = head(f'{title} | 세에모 SAG', sub, slug + '/') + nav(slug) + f'''
<div class="phead"><div class="in">
  {f'<div class="eyebrow">{eyebrow}</div>' if eyebrow else ''}
  <h1>{h1}</h1>
  <p>{sub}</p>
</div></div>
<main class="doc">
{body}
{nx}
</main>
''' + FOOT
    os.makedirs(f'{ROOT}/{slug}', exist_ok=True)
    open(f'{ROOT}/{slug}/index.html', 'w').write(html)


def neighbors(slug):
    i = [k for k, _ in MENU].index(slug)
    return (MENU[i - 1] if i > 0 else None), (MENU[i + 1] if i < len(MENU) - 1 else None)


def toc(items):
    return '<nav class="toc"><b>목차</b><ol>' + ''.join(f'<li><a href="#{a}">{b}</a></li>' for a, b in items) + '</ol></nav>'



def gal(items, cls=''):
    out=f'<div class="gal {cls}">'
    for f,b,c in items:
        pic=f'<img src="/img/p/{f}.jpg" alt="{b}" loading="lazy">' if f else '<div class="ph">사진 준비 중</div>'
        out+=f'<figure>{pic}<figcaption><b>{b}</b>{c}</figcaption></figure>'
    return out+'</div>'

# ---------------------------------------------------------------- 소개
about = toc([('why', '만든 이유'), ('what', '주요 활동'), ('safe', '게임 기준'), ('org', '운영'), ('mascot', '로고·마스코트')]) + '''
<h2 id="why">만든 이유</h2>
<p class="lead">세에모(세종대 에어소프트 소모임, SAG)는 에어소프트를 하는 학우, 그리고 관심은 있는데 시작을 못 하고 있는 학우를 모으려고 만든 학내 비공식 소모임입니다.</p>
<p>에어소프트는 혼자 시작하면 장비, 사격장, 규칙을 전부 혼자 알아봐야 해서 진입 장벽이 꽤 높습니다. 같이 하는 사람이 있으면 훨씬 쉬워서, 학교 안에서 같이 쏘러 다닐 사람들을 모으고 있습니다.</p>
<p>재학생, 휴학생, 대학원생, 졸업생 다 가입할 수 있고 군필 여부나 군종은 상관없습니다.</p>

<h2 id="what">주요 활동</h2>
<div class="cards">
  <div class="card"><h4>사격</h4><p>사당, 역삼, 신도림 쪽 비비탄 사격장에서 종이·철제·전자 표적을 쏩니다. 실탄 사격장보다 훨씬 싸고 가깝습니다.</p></div>
  <div class="card"><h4>서바이벌 게임</h4><p>교류하는 타대 에어소프트 동아리와 경기도 필드에서 게임을 합니다.</p></div>
  <div class="card"><h4>행사·전시</h4><p>플래툰 컨벤션, DX KOREA, KADEX 같은 행사에 같이 갑니다.</p></div>
  <div class="card"><h4>축제 부스</h4><p>세종대 축제 때 사격 체험 부스 「세에모 레인지」를 엽니다.</p></div>
</div>
<p>날짜별 기록은 <a href="/activity/">활동</a>에 있습니다.</p>

<h2 id="safe">게임 기준</h2>
<p>팀 없이 대규모 오픈 게임에 나가면 중량탄이나 치팅 때문에 처음부터 피를 보는 경우가 많습니다.</p>
<p>세에모와 교류 동아리 게임은 <strong>0.2g 비비탄</strong>만 쓰고 <strong>보안경은 무조건</strong> 씁니다. 처음 하는 사람도 부담 없이 할 수 있는 수준입니다.</p>
<div class="box tip"><span class="t">장비가 없다면</span><a href="/gear/">공용 장비</a>를 무료로 빌릴 수 있습니다. 처음 나오는 날 운영진이 총 다루는 법과 안전수칙을 알려 줍니다.</div>

<h2 id="org">운영</h2>
<ul>
  <li><strong>운영진</strong>: 회장, 총무, 운영부, 홍보부. 운영진 지원은 상시로 받습니다.</li>
  <li><strong>모임</strong>: 시험 기간 빼고 월 1회 이상 정기 모임. 부원이 번개를 여는 것도 환영입니다.</li>
  <li><strong>비용</strong>: 가입비 5,000원(가입 시 1회). 사로비, 게임비 같은 모임 비용은 참가자끼리 n분의 1.</li>
  <li><strong>단톡방</strong>: 공지방(운영진만 작성, 알림 필수)과 잡담방.</li>
  <li><strong>졸업 후</strong>: 휴학·졸업 후에도 계속 활동할 수 있습니다. 졸업하면 명부 정리를 위해 운영진에게 알려 주세요.</li>
</ul>

<h2 id="mascot">로고·마스코트</h2>
<div style="display:flex;gap:22px;align-items:center;flex-wrap:wrap">
  <img src="/img/logo.png" alt="KIRIN BERET 로고" style="width:180px;border-radius:50%">
  <p style="flex:1;min-width:220px;margin:0">마스코트는 베레모 쓰고 M4 든 기린입니다(2024년 7월 선정). 패치 문구는 <strong>KIRIN BERET · SEJONG UNIVERSITY AIRSOFT TEAM</strong>.</p>
</div>
'''
p, n = neighbors('about')
page('about', '소개', '', '세에모 소개', '세종대 에어소프트 소모임 세에모(SAG)', about, p, n)

# ---------------------------------------------------------------- 활동
activity = toc([('y2026', '2026년'), ('booth', '축제 부스'), ('y2025', '2025년'), ('y2024', '2024년')]) + '''

<h2 id="y2026">2026년</h2>
<h3>2학기</h3>
<ul class="tl">
  <li class="k"><time>11월 14일</time>여주 대학 연합전</li>
  <li class="k"><time>가을</time>KCTC 민간 마일즈 경연대회 참가</li>
  <li><time>10월 9일</time>한글날 노리마루 게임</li>
  <li><time>9월</time>2학기 OT</li>
</ul>

''' + gal([('yeoju11','여주 대학 연합전','2026년 11월'),('kctc-rpg','KCTC 마일즈 경연대회','2026년 가을'),('kctc-tank','KCTC 마일즈 경연대회','전시 전차'),('norimaru10-kneel','한글날 노리마루 게임','2026년 10월'),('ot2-shoot','2학기 OT','사격장에서')]) + '''
<h3>1학기</h3>
<ul class="tl">
  <li><time>7월 4일</time>노리마루 서바이벌 게임</li>
  <li><time>1학기</time>사당 뱅브로스 사격장 모임</li>
  <li><time>6월</time>강남 실탄 사격장 방문</li>
  <li class="k"><time>5월 20일 ~ 22일</time>세종대 축제 사격 부스 「세에모 레인지」</li>
  <li class="k"><time>5월 9일</time>여주 플레이그라운드 대학 연합전</li>
  <li><time>봄</time>플래툰 컨벤션 참가</li>
  <li><time>3월</time>신입 부원 모집, 회칙 개편, 공용 장비 대여 시작</li>
</ul>
''' + gal([('norimaru7-team','노리마루 게임','2026년 7월'),('norimaru7-action','노리마루 게임','2026년 7월'),('bang-group','뱅브로스 사격장','1학기 사격 모임'),('yeoju5-run','여주 대학 연합전','2026년 5월'),('platoon','플래툰 컨벤션','에어소프트 행사')]) + '''
<h2 id="booth">축제 부스 「세에모 레인지」</h2>
<p>세종대 축제 기간에 여는 사격 체험 부스입니다. 오락실 사격 게임이나 문방구 딱총이랑은 반동, 타격감이 확실히 다릅니다. 부스는 사전 안전성 테스트를 거치고, 사로마다 부원이 한 명씩 붙어 있습니다.</p>
''' + gal([('fest26-poster','2026 SAG RANGE','부스 포스터'),('fest26-booth','부스 전경','2026년 5월'),('fest26-shoot','사격 체험','2026년 5월'),('fest26-price','가격표','2026년')]) + '''
<div class="tblwrap"><table class="tbl">
  <tr><th>체험</th><th>내용</th><th>2026년 가격</th></tr>
  <tr><td>가스건 소총</td><td>AK, M16 계열 등 30발</td><td>5,500원</td></tr>
  <tr><td>볼트액션 저격총</td><td>AWM 10발</td><td>4,500원</td></tr>
  <tr><td>가스건 권총</td><td>글록, 콜트 계열 등 20발</td><td>3,500원</td></tr>
  <tr><td>표적지</td><td>기념으로 가져가는 종이 표적</td><td>500원</td></tr>
</table></div>
<div class="box warn"><span class="t">부스 이용 수칙</span>
<ul><li>보안경 착용 후 사격</li><li>사로 안 출입 금지, 사람에게 총구 금지</li><li>장전·사격은 부원 안내대로. 연사 없이 단발만</li><li>탄을 다 쓰거나 문제가 생기면 바로 부원 호출</li><li>표적지 교체 중 사격 금지, 권총 슬라이드에 손 대지 않기</li></ul></div>

<h2 id="y2025">2025년</h2>
<ul class="tl">
  <li><time>10월</time>사당 뱅브로스 사격장 모임</li>
  <li class="k"><time>5월 14일 ~ 16일</time>세종대 축제 부스</li>
  <li><time>5월 7일 ~ 16일</time>1주년 「총짤 이벤트」</li>
  <li><time>5월 1일</time>공식 노션 개설</li>
  <li><time>4월 6일</time>사당 뱅브로스 사격장 모임</li>
  <li><time>4월 5일</time>NTF팀 주최 곤지암 게임</li>
  <li class="k"><time>1월 18일</time>건국대학교 주최 곤지암 게임</li>
</ul>
<figure><img src="/img/p/fest25-gear.jpg" alt="2025 축제 부스 전시 장비" loading="lazy"><figcaption>2025년 축제 부스에 전시한 장비</figcaption></figure>
<figure><img src="/img/game-group-2501.jpg" alt="곤지암 연합 게임 단체 사진" loading="lazy"><figcaption>2025년 1월, 건국대 에어소프트 동아리 K.A.C 주관 곤지암 연합 게임</figcaption></figure>

<h2 id="y2024">2024년</h2>
<ul class="tl">
  <li><time>12월 27일</time>택티컬 모임</li>
  <li><time>11월 26일</time>「세에모 에솦타임」 이벤트</li>
  <li><time>10월 4일</time>KADEX 참석</li>
  <li><time>9월 28일</time>DX KOREA 방문</li>
  <li><time>8월 29일</time>사당역 뱅브로스 사격장</li>
  <li class="k"><time>7월 28일</time>가천대 · 세종대 연합 게임</li>
  <li><time>7월 20일</time>마스코트 선정</li>
  <li><time>6월 29일</time>사당 뱅브로스 사격장</li>
  <li><time>5월 11일</time>첫 활동</li>
  <li class="k"><time>5월 7일</time>세에모 창립</li>
</ul>
<p class="muted">사진, 영상은 <a href="''' + INSTA + '''" target="_blank" rel="noopener">인스타그램</a>에 더 있습니다.</p>
'''
p, n = neighbors('activity')
page('activity', '활동', '', '활동 기록', '2024년 5월 창립 이후 활동입니다. 최근 순.', activity, p, n)

# ---------------------------------------------------------------- 공용 장비
GEAR_JS = r'''
<script>
/* 공용 장비 시트 연동: 깃허브 Actions가 2시간마다 운영진 시트에서 공개 가능한 열만 뽑아 /data/gear.json으로 만든다. 그걸 읽어 표를 다시 그림. 없거나 실패하면 위의 정적 표가 그대로 보임 */
(function(){
var url='/data/gear.json';
function esc(x){return String(x).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function up(n){return n.replace(/^(ksc|inf|ares|vfc|we|kjw|bfc|e&c)\b/i,function(m){return m.toUpperCase()})}
function state(x){x=(x||'').trim();if(!x||x=='-')return '사용 가능';return /점검|수리|안좋|고장/.test(x)?'<span class="pill r">'+esc(x)+'</span>':esc(x)}
function kind(x){x=(x||'').trim();if(!x)return '';return '<span class="pill'+(x=='전동'?'':' o')+'">'+esc(x)+'</span>'}
function gun(name){var m=name.match(/\(([^)]*탄창[^)]*)\)/),mag='–';if(m){mag=m[1].replace(/^탄창\s*/,'').replace(/가스탄창\s*(\d+)/,'가스 $1개').replace(/co2탄창\s*(\d+)/i,'CO2 $1개');name=name.replace(m[0],'')}return [up(name.trim()),mag]}
function table(head,rows){return '<table class="tbl"><tr>'+head.map(function(h){return '<th>'+h+'</th>'}).join('')+'</tr>'+rows.join('')+'</table>'}
function setH(id,txt){var h=document.getElementById(id);if(h)h.textContent=txt;document.querySelectorAll('.toc a[href="#'+id+'"]').forEach(function(a){a.textContent=txt.replace(' · ','·')})}
fetch(url,{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){
  var rows=(d.rows||[]).filter(function(r){return r[2]&&r[2].trim()});
  if(rows.length<5)throw 0;
  var B={rifle:[],pistol:[],power:[],protect:[],etc:[]},nr=0,np=0;
  rows.forEach(function(r){
    var cat=r[0].trim(),how=r[1],name=r[2].trim(),q=(r[3]||'').trim(),st=r[4];
    if(cat=='소총'||cat=='권총'){var g=gun(name);B[cat=='소총'?'rifle':'pistol'].push('<tr><td>'+esc(g[0])+'</td><td>'+kind(how)+'</td><td>'+esc(g[1])+'</td><td>'+state(st)+'</td></tr>');cat=='소총'?nr+=(+q||1):np+=(+q||1);return}
    var b=/배터리|충전기/.test(name)?'power':(cat=='장비'&&!/로더/.test(name))?'protect':'etc';
    B[b].push('<tr><td>'+esc(up(name))+'</td><td>'+(q?esc(q)+'개':'모임 때 준비')+'</td><td>'+state(st)+'</td></tr>');
  });
  var G=['모델','작동 방식','탄창','상태'],E=['품목','수량','상태'];
  for(var k in B){var el=document.querySelector('[data-live="'+k+'"]');if(el&&B[k].length)el.innerHTML=table(k=='rifle'||k=='pistol'?G:E,B[k])}
  /* 사진 칸: 시트의 총·플레이트 캐리어마다 하나씩. 사진 파일이 있는 모델만 사진, 나머지는 '사진 준비 중' */
  var PIC=[[/VFC.*HK416/i,'g-hk416'],[/AK-?74/i,'g-ak74'],[/MP7/i,'g-mp7'],[/G36/i,'g-g36'],[/M45A1/i,'g-m45'],[/P-?09/i,'g-p09'],[/G19/i,'g-g19'],[/JPC/i,'g-jpc'],[/에이택스|위장색/,'g-pc']];
  function pic(n){for(var i=0;i<PIC.length;i++)if(PIC[i][0].test(n))return PIC[i][1];return ''}
  var GL={rifle:[],pistol:[],plate:[]};
  rows.forEach(function(r){var cat=r[0].trim(),name=r[2].trim(),g=null,sub=(r[1]||'').trim();
    if(cat=='소총')g='rifle';else if(cat=='권총')g='pistol';else if(/플레이트\s*캐리어/.test(name))g='plate';if(!g)return;
    var t=g=='plate'?name.replace(/\s*\(([^)]*)\)/,function(m,x){sub=x;return ''}):gun(name)[0];
    var f=pic(name);
    GL[g].push('<figure>'+(f?'<img src="/img/p/'+f+'.jpg" alt="'+esc(t)+'" loading="lazy">':'<div class="ph">사진 준비 중</div>')+'<figcaption><b>'+esc(t)+'</b>'+esc(sub)+'</figcaption></figure>')});
  for(var g in GL){var el=document.querySelector('[data-livegal="'+g+'"]');if(el&&GL[g].length)el.innerHTML=GL[g].join('')}
  setH('rifle','소총 '+nr+'정');setH('pistol','권총 '+np+'정');
  var n=document.getElementById('livenote');n.hidden=false;n.textContent='아래 목록은 운영진 장비 시트와 자동 연동됩니다 (2시간마다 갱신).';
}).catch(function(){});
})();
</script>
'''
gear = toc([('how', '빌리는 방법'), ('rifle', '소총 6정'), ('pistol', '권총 5정'), ('power', '배터리·충전기'), ('protect', '보호구·군장'), ('etc', '조준경·기타'), ('plan', '앞으로 살 것'), ('need', '게임 1인 준비물'), ('rule', '대여 규칙')]) + '''
<figure><img src="/img/lineup.jpg" alt="세에모 장비" style="max-height:520px;object-fit:cover"></figure>
<p class="muted" id="livenote" hidden></p>
<p class="lead">회비로 산 장비와 운영진·부원이 기증한 장비입니다. 부원이면 사격장, 게임장에서 <strong>무료</strong>로 빌릴 수 있습니다.</p>

<h2 id="how">빌리는 방법</h2>
<ol class="steps">
  <li><strong>공지 확인</strong> 게임이나 사격 모임 공지가 올라오면 운영진이 공용 장비 수요 조사를 합니다.</li>
  <li><strong>수요 조사 답장</strong> 아래 양식대로 가진 건 O, 없는 건 X로 보내 주세요.</li>
  <li><strong>현장 수령</strong> 운영진이 장비를 챙겨 가고, 쓰는 법도 그 자리에서 알려 줍니다.</li>
  <li><strong>반납</strong> 깨끗하게, 작동하는 상태로 돌려주세요.</li>
</ol>
<div class="box note"><span class="t">수요 조사 양식</span>
소총 O/X (있으면 탄창 몇 개) · 권총 O/X (있으면 탄창 몇 개) · 비비로더 O/X · 0.2g 비비탄 O/X · 가스 또는 배터리 O/X · 보안경 O/X · 철망 마스크 O/X · 장갑 O/X · 모자 O/X (캡모자, 등산모 아무거나)</div>

<h2 id="rifle">소총 6정</h2>
<div class="tblwrap" data-live="rifle"><table class="tbl">
  <tr><th>모델</th><th>작동 방식</th><th>탄창</th><th>상태</th></tr>
  <tr><td>INF M4</td><td><span class="pill">전동</span> 전자 트리거</td><td>3개</td><td>사용 가능</td></tr>
  <tr><td>ARES G36K</td><td><span class="pill">전동</span></td><td>1개</td><td>사용 가능</td></tr>
  <tr><td>VFC MP7A1 (v1)</td><td><span class="pill">전동</span> 기관단총</td><td>2개</td><td>사용 가능</td></tr>
  <tr><td>E&amp;C HK416</td><td><span class="pill">전동</span></td><td>–</td><td><span class="pill r">점검 필요</span></td></tr>
  <tr><td>VFC HK416 v2 (TAN)</td><td><span class="pill o">가스</span> 블로우백</td><td>4개</td><td>사용 가능</td></tr>
  <tr><td>KSC AK-74M</td><td><span class="pill o">가스</span> 블로우백</td><td>2개</td><td><span class="pill r">점검 필요</span></td></tr>
</table></div>
''' + gal([('g-hk416','VFC HK416 v2 TAN','가스'),('g-ak74','KSC AK-74M','가스'),(None,'INF M4','전동'),('g-g36','ARES G36K','전동'),('g-mp7','VFC MP7A1','전동'),(None,'E&amp;C HK416','전동')],'prod" data-livegal="rifle') + '''
<p class="muted">전동건은 배터리, 가스건은 탄창에 충전한 가스로 쏩니다. 차이는 <a href="/start/#types">입문 가이드</a> 참고.</p>

<h2 id="pistol">권총 5정</h2>
<div class="tblwrap" data-live="pistol"><table class="tbl">
  <tr><th>모델</th><th>작동 방식</th><th>탄창</th><th>상태</th></tr>
  <tr><td>WE M45A1</td><td><span class="pill o">가스</span></td><td>3개</td><td>사용 가능</td></tr>
  <tr><td>골든이글 스트라이커</td><td><span class="pill o">가스</span></td><td>3개</td><td>사용 가능</td></tr>
  <tr><td>E&amp;C G19 Gen3 (TAN)</td><td><span class="pill o">가스</span></td><td>1개</td><td>사용 가능</td></tr>
  <tr><td>KJW CZ P-09</td><td><span class="pill o">가스</span> CO2 겸용</td><td>가스 3개 + CO2 1개</td><td><span class="pill r">점검 필요</span></td></tr>
  <tr><td>BFC S&amp;W M945</td><td><span class="pill">HPA</span> 고압 공기</td><td>HPA 탄창 1개</td><td>사용 가능</td></tr>
</table></div>

''' + gal([(None,'골든이글 스트라이커','가스'),('g-m45','WE M45A1','가스'),('g-p09','KJW CZ P09','가스'),('g-g19','E&amp;C G19 gen3 TAN','가스'),(None,'BFC S&amp;W M945','가스')],'prod" data-livegal="pistol') + '''
<h2 id="power">배터리 · 충전기</h2>
<div class="tblwrap" data-live="power"><table class="tbl">
  <tr><th>품목</th><th>수량</th><th>비고</th></tr>
  <tr><td>7.4V 리포 배터리</td><td>5개</td><td>전동건용</td></tr>
  <tr><td>11.1V 리포 배터리</td><td>7개</td><td>전동건용, 그중 3개는 상태가 좋지 않아 확인 후 사용</td></tr>
  <tr><td>SKYRC B6 NEO 충전기</td><td>1대</td><td>리포 배터리 밸런스 충전</td></tr>
</table></div>
<div class="box warn"><span class="t">리포 배터리 주의</span>과충전 금지, 충전은 리포백에 넣고. 배터리가 부풀었으면 쓰지 말고 운영진에게 알려 주세요(폐기).</div>

<h2 id="protect">보호구 · 군장</h2>
<div class="tblwrap" data-live="protect"><table class="tbl">
  <tr><th>품목</th><th>수량</th><th>비고</th></tr>
  <tr><td>보안경</td><td>8개</td><td>사격장·게임장 필수</td></tr>
  <tr><td>철망 마스크</td><td>6개</td><td>얼굴 아래쪽 보호</td></tr>
  <tr><td>실리콘 마스크</td><td>2개</td><td></td></tr>
  <tr><td>바라클라바 (복면)</td><td>3개</td><td>목·얼굴 보호</td></tr>
  <tr><td>장갑</td><td>7켤레 + 반장갑 2켤레</td><td></td></tr>
  <tr><td>플레이트 캐리어</td><td>2개</td><td>위장색 1, JPC 1.0 블랙 1. 탄창 수납</td></tr>
  <tr><td>홀스터</td><td>9개</td><td>범용 3, 글록용 2, 기타 3, 라이트 장착 권총용 1</td></tr>
</table></div>

''' + gal([('g-pc','에이택스 플레이트 캐리어','위장색'),('g-jpc','JPC 1.0 플레이트 캐리어','블랙')],'prod" data-livegal="plate') + '''
<h2 id="etc">조준경 · 기타</h2>
<div class="tblwrap" data-live="etc"><table class="tbl">
  <tr><th>품목</th><th>수량</th><th>비고</th></tr>
  <tr><td>T1 타입 레드도트</td><td>1개</td><td></td></tr>
  <tr><td>Holy Warrior 레드도트</td><td>1개</td><td></td></tr>
  <tr><td>코브라 미니 레드도트</td><td>1개</td><td><span class="pill r">수리 필요</span></td></tr>
  <tr><td>비비로더</td><td>3개</td><td>탄창에 비비탄 넣는 도구</td></tr>
  <tr><td>0.2g 비비탄 · 12kg 가스</td><td>모임 때 준비</td><td>현장에서 같이 씀</td></tr>
  <tr><td>VFC AR 노즐 스프링</td><td>7개</td><td>예비 부품</td></tr>
</table></div>

<h2 id="plan">앞으로 살 것</h2>
<ul>
  <li>체스트 리그 1개</li>
  <li>홀스터, 권총 파우치, 덤프 파우치가 달린 벨트 세트 2~3개</li>
  <li>G36·AR용 전동건 추가 탄창</li>
</ul>
<p class="muted">안 쓰는 장비 기증도 받습니다. 메인 소총처럼 꼭 필요한 건 회비로 삽니다.</p>

<h2 id="need">게임 1인 준비물</h2>
<p>게임 한 번 뛰는 데 1인당 필요한 것들입니다. 없는 건 공용 장비로 채우면 됩니다.</p>
<div class="cards">
  <div class="card"><span class="k">필수</span><h4>총과 탄</h4><p>소총, 탄창, 가스 또는 배터리, 0.2g 비비탄, 비비로더, 건 캐리어</p></div>
  <div class="card"><span class="k">필수</span><h4>보호구</h4><p>보안경, 장갑, 안면 마스크, 모자</p></div>
  <div class="card"><span class="k">선택</span><h4>있으면 좋은 것</h4><p>권총, 홀스터, 벨트, 플레이트 캐리어나 체스트 리그, 광학 조준경, 배터리 충전기</p></div>
  <div class="card"><span class="k">선택</span><h4>몸 챙기기</h4><p>선크림, 팔토시, 전투화, 컴뱃 셔츠, 무릎·팔꿈치 보호대, 얼음물, 수건, 에너지바, 바라클라바</p></div>
</div>

<h2 id="rule">대여 규칙</h2>
<ul>
  <li>대여 기간은 <strong>최대 2일</strong>(운영진 재량으로 조정 가능)</li>
  <li>빌린 사람은 <strong>원래 상태 그대로 반납</strong>해야 합니다.</li>
  <li>쓰다가 고장 내면: 소모임에서 고칠 수 있으면 <strong>부품값 + 택배비 + 추가 수리비</strong>, 못 고치면 <strong>부품값 + 택배비 + 공임비</strong>를 변상합니다.</li>
</ul>

''' + GEAR_JS + ''''''
p, n = neighbors('gear')
page('gear', '공용 장비', '', '공용 장비', '부원 누구나 무료로 빌릴 수 있는 장비 목록입니다.', gear, p, n)

# ---------------------------------------------------------------- 입문 가이드
start = toc([('what', '에어소프트란'), ('types', '작동 방식 4가지'), ('choose', '갖고 싶은 총 찾기'), ('buy', '구하는 방법'), ('kit', '처음 챙길 것'), ('care', '쓰고 나서')]) + '''
<h2 id="what">에어소프트란</h2>
<p>어릴 때 바닥에 굴러다니던 하얀 비비탄의 <strong>성인용 버전</strong>이라고 보면 됩니다. 압축 공기나 액화 가스가 팽창하는 힘으로 6mm 플라스틱 비비탄을 날리는 총 모양의 취미 용품입니다.</p>
<p>세에모에서는 이걸로 사격장에서 표적을 쏘고(<a href="/shooting/">사격</a>), 팀을 나눠 게임을 합니다(<a href="/game/">서바이벌 게임</a>).</p>

<h2 id="types">작동 방식 4가지</h2>
<div class="tblwrap"><table class="tbl">
  <tr><th>방식</th><th>원리</th><th>장점</th><th>단점</th></tr>
  <tr><td>에어코킹</td><td>손으로 피스톤을 당겨 공기를 압축. 문방구 딱총의 성인판</td><td>구조가 단순하고 부품만 좋으면 오래 감. 볼트액션 저격총에 많음</td><td>한 발마다 수동 장전</td></tr>
  <tr><td>전동 (AEG)</td><td>배터리로 모터를 돌려 피스톤을 당기는 방식</td><td>날씨를 덜 타고 약한 비에도 문제없음. 브랜드 간 부품 호환이 잘 됨</td><td>정비가 좀 복잡하고 배터리·충전기 초기 비용이 듦</td></tr>
  <tr><td>가스 (GBB)</td><td>탄창 속 가스가 팽창하며 비비탄을 밀고 노리쇠·슬라이드도 움직임</td><td>실총 같은 반동, 분해·결합. 실총 외장 부품이 맞는 경우도 많음</td><td>추우면 성능 저하, 연사하면 탄창이 차가워짐. 부품 마모가 빠르고 회사마다 규격이 다름</td></tr>
  <tr><td>HPA</td><td>외부 고압 공기통으로 쏨</td><td>–</td><td>고압이라 취급 주의</td></tr>
</table></div>
<div class="cards">
  <div class="card"><span class="k">전동 계열</span><h4>EBB (Electric BlowBack)</h4><p>반동이 있거나 노리쇠가 움직이는 전동건. 구조가 복잡하고 부품 수명이 짧은 편입니다.</p></div>
  <div class="card"><span class="k">가스 계열</span><h4>NBB (Non BlowBack)</h4><p>노리쇠·슬라이드가 안 움직이는 가스건. 반동은 없지만 조용해서 찾는 사람도 있습니다.</p></div>
</div>

<h2 id="choose">갖고 싶은 총 찾기</h2>
<p>영화나 게임에서 본 총이 갖고 싶다면 실제로 무슨 총인지부터 찾아보면 됩니다.</p>
<ol class="steps">
  <li><strong>실총 이름 찾기</strong> 게임 속 이름이랑 실총 이름이 다른 경우가 많습니다. 배그 「M416」은 실총으로 <strong>HK416</strong>입니다. 「게임 이름 + 총 이름」으로 검색해서 나무위키에서 원래 모델을 확인하세요.</li>
  <li><strong>「실총 이름 + airsoft」 검색</strong> 예: <em>hk416 airsoft</em>. 그 총을 본뜬 에어소프트 모델들이 나옵니다.</li>
  <li><strong>작동 방식·브랜드 비교</strong> 같은 총도 전동, 가스 등 방식이 여러 개고 브랜드도 많습니다(VFC, WE, 마루이 등). 용도, 예산, 커뮤니티 후기를 보고 고르면 됩니다.</li>
</ol>
<div class="box tip"><span class="t">잘 모르겠으면</span>단톡방에 물어보세요. 오래 한 부원들이 같이 골라 줍니다. 공용 장비로 이것저것 써 보고 사는 것도 방법입니다.</div>

<h2 id="buy">구하는 방법</h2>
<h3>대부분 해외 직구</h3>
<p>국내 매장은 바로 받고 만져 볼 수 있는 대신 해외가보다 1.3~1.5배 이상 비싼 경우가 많고, 이 취미는 무상 A/S도 거의 없습니다. 그래서 부원들은 보통 직구합니다. 홍콩·대만·일본 일부 매장(KIC Airsoft, WGC Shop, ORGA 등)이 한국 배송을 해 줍니다.</p>
<ol class="steps">
  <li>페이팔 계정 만들기</li>
  <li>원하는 물건 장바구니에 담기</li>
  <li>주소, 이름 등 배송 정보 영문으로 입력</li>
  <li>한국 배송 옵션에서 <strong>부품별 분할 배송</strong> 선택</li>
  <li>페이팔 결제 (관세는 따로 냄)</li>
</ol>
<div class="box note"><span class="t">왜 나눠서 받나</span>완성품으로 들여오면 총포화약안전기술협회 검사(5만 5천 원 안팎)를 받아야 하고, 검사 중에 흠집이 나거나 고장 나도 보상이 거의 없습니다. 부품은 검사 대상이 아니라서 분할 배송이 일반적입니다. 받은 뒤에는 칼라파트 등 국내 기준에 맞춰 써야 합니다.</div>
<h3>중고는 처음엔 비추천</h3>
<div class="tblwrap"><table class="tbl">
  <tr><th>어디서</th><th>특징</th></tr>
  <tr><td>국내 중고장터</td><td>당근, 중고나라, 네이버 카페. 사기 위험 있고 가격이 좀 높음</td></tr>
  <tr><td>매장 공식 중고장터</td><td>희귀 매물이 나옴. 가입 필요</td></tr>
  <tr><td>인터넷 커뮤니티</td><td>매물, 거래 매너는 괜찮은 편. 활동 이력이 없으면 안 팔아 주기도 함</td></tr>
  <tr><td>오픈채팅방</td><td>바로 이용 가능</td></tr>
</table></div>
<p>처음엔 남이 쓰던 총에 뭐가 들어갔는지, 상태가 어떤지 알아보기 어렵습니다. 공용 장비로 충분히 써 보고, 살 때는 부원한테 한 번 물어보고 사세요.</p>

<h2 id="kit">처음 챙길 것</h2>
<div class="cards">
  <div class="card"><span class="k">소모품</span><h4>비비탄 · 가스</h4><p>비비탄은 0.2g, BLS급 이상(퍼펙트힛, 브릴리언트 추천). 가스는 12kg, 14kg짜리가 있습니다. 구매처는 운영진에게 물어보세요.</p></div>
  <div class="card"><span class="k">준필수</span><h4>관리 도구</h4><p>비비로더. 가스건이면 건 오일, 전동건이면 B6 NEO 같은 리포 충전기와 리포백.</p></div>
  <div class="card"><span class="k">게임장 필수</span><h4>보호구</h4><p>보안경, 철망 마스크, 장갑(다이소 것도 OK), 모자, 맞아도 덜 아픈 두꺼운 옷(후드티 등), 여분 탄창 1~3개.</p></div>
  <div class="card"><span class="k">게임장 준필수</span><h4>수납</h4><p>전술 벨트, 탄창 파우치, 권총 홀스터.</p></div>
</div>

<h2 id="care">쓰고 나서</h2>
<ul>
  <li>레드도트 등 광학 장비 전원 끄기</li>
  <li>약실에 남은 비비탄 비우기. 빈 상태로 노리쇠 전진</li>
  <li>가스 탄창은 가스를 <strong>조금 넣은 상태로</strong> 보관</li>
  <li>가스 들어 있는 탄창은 절대 데우지 않기</li>
  <li>집에서 너무 많이 쏘지 않기. 가스건은 가끔 건 오일로 닦아 주기</li>
</ul>
'''
p, n = neighbors('start')
page('start', '입문 가이드', '', '입문 가이드', '작동 방식, 총 고르기, 구매 방법, 처음 챙길 것.', start, p, n)

# ---------------------------------------------------------------- 사격
SIGHT = '''<svg viewBox="0 0 520 170" role="img" aria-label="가늠쇠는 선명하게, 표적은 흐리게" style="width:100%;max-width:560px;margin:10px 0 6px">
<defs><filter id="bl"><feGaussianBlur stdDeviation="3.2"/></filter></defs>
<g transform="translate(10,10)"><rect width="150" height="150" rx="10" fill="#fffdf7" stroke="#ddd2b4"/><circle cx="75" cy="58" r="26" fill="none" stroke="#2b2f22" stroke-width="3"/><circle cx="75" cy="58" r="10" fill="#2b2f22"/><g filter="url(#bl)"><rect x="30" y="92" width="34" height="46" fill="#4a5527"/><rect x="86" y="92" width="34" height="46" fill="#4a5527"/><rect x="68" y="82" width="14" height="56" fill="#4a5527"/></g><text x="75" y="18" font-size="13" text-anchor="middle" fill="#b73a2a" font-weight="700">✕ 표적에 초점</text></g>
<g transform="translate(185,10)"><rect width="150" height="150" rx="10" fill="#fffdf7" stroke="#ddd2b4"/><g filter="url(#bl)"><circle cx="75" cy="58" r="26" fill="none" stroke="#2b2f22" stroke-width="3"/><circle cx="75" cy="58" r="10" fill="#2b2f22"/><rect x="68" y="82" width="14" height="56" fill="#4a5527"/></g><rect x="30" y="92" width="34" height="46" fill="#4a5527"/><rect x="86" y="92" width="34" height="46" fill="#4a5527"/><text x="75" y="18" font-size="13" text-anchor="middle" fill="#b73a2a" font-weight="700">✕ 가늠자에 초점</text></g>
<g transform="translate(360,10)"><rect width="150" height="150" rx="10" fill="#fffdf7" stroke="#4a5527" stroke-width="2"/><g filter="url(#bl)"><circle cx="75" cy="58" r="26" fill="none" stroke="#2b2f22" stroke-width="3"/><circle cx="75" cy="58" r="10" fill="#2b2f22"/><rect x="30" y="92" width="34" height="46" fill="#4a5527"/><rect x="86" y="92" width="34" height="46" fill="#4a5527"/></g><rect x="68" y="82" width="14" height="56" fill="#4a5527"/><text x="75" y="18" font-size="13" text-anchor="middle" fill="#4a5527" font-weight="800">○ 가늠쇠에 초점</text></g>
</svg>'''
GROUPS = '''<svg viewBox="0 0 520 190" role="img" aria-label="탄착 모양으로 보는 원인" style="width:100%;max-width:560px;margin:10px 0 6px">
<g font-size="13.5" text-anchor="middle" fill="#2b2f22">
<g transform="translate(10,0)"><circle cx="75" cy="80" r="62" fill="#fffdf7" stroke="#ddd2b4"/><circle cx="75" cy="80" r="40" fill="none" stroke="#ddd2b4"/><circle cx="75" cy="80" r="18" fill="none" stroke="#ddd2b4"/>
<g fill="#d9661a"><circle cx="74" cy="38" r="5"/><circle cx="77" cy="60" r="5"/><circle cx="73" cy="84" r="5"/><circle cx="76" cy="104" r="5"/><circle cx="75" cy="124" r="5"/></g><text x="75" y="168" font-weight="800">세로로 퍼짐</text><text x="75" y="186" fill="#5b604c">호흡 문제</text></g>
<g transform="translate(185,0)"><circle cx="75" cy="80" r="62" fill="#fffdf7" stroke="#ddd2b4"/><circle cx="75" cy="80" r="40" fill="none" stroke="#ddd2b4"/><circle cx="75" cy="80" r="18" fill="none" stroke="#ddd2b4"/>
<g fill="#d9661a"><circle cx="30" cy="80" r="5"/><circle cx="52" cy="78" r="5"/><circle cx="76" cy="82" r="5"/><circle cx="98" cy="79" r="5"/><circle cx="120" cy="81" r="5"/></g><text x="75" y="168" font-weight="800">가로로 퍼짐</text><text x="75" y="186" fill="#5b604c">방아쇠를 세게 당김</text></g>
<g transform="translate(360,0)"><circle cx="75" cy="80" r="62" fill="#fffdf7" stroke="#ddd2b4"/><circle cx="75" cy="80" r="40" fill="none" stroke="#ddd2b4"/><circle cx="75" cy="80" r="18" fill="none" stroke="#ddd2b4"/>
<g fill="#d9661a"><circle cx="40" cy="50" r="5"/><circle cx="110" cy="62" r="5"/><circle cx="60" cy="118" r="5"/><circle cx="98" cy="108" r="5"/><circle cx="78" cy="40" r="5"/></g><text x="75" y="168" font-weight="800">전체로 퍼짐</text><text x="75" y="186" fill="#5b604c">조준 흔들림</text></g>
</g></svg>'''
shooting = toc([('range', '사격장 종류'), ('cost', '준비물·비용'), ('safety', '사격 안전수칙'), ('pistol', '권총 사격'), ('rifle', '소총 사격'), ('jam', '총이 안 나갈 때'), ('miss', '안 맞을 때')]) + '''
<h2 id="range">사격장 종류</h2>
<p>주로 사당역, 도림천역 근처 비비탄 사격장에서 모입니다. 에어소프트 사격장은 크게 두 종류입니다.</p>
<div class="cards">
  <div class="card"><h4>사로 대여형</h4><p>칸막이 있는 사로를 시간 단위로 빌려서 쏘는 곳. 처음 가기 편합니다.</p></div>
  <div class="card"><h4>오픈 레인지형</h4><p>넓은 공간을 움직이면서 쏘는 곳. 이동 사격, 엄폐 사격 연습이 됩니다.</p></div>
</div>
<figure><img src="/img/range-open.jpg" alt="오픈 레인지형 사격장"><figcaption>오픈 레인지형 사격장</figcaption></figure>
<p>표적은 종이, 철제, <strong>전자 표적</strong>이 있습니다. 전자 표적은 불 들어온 표적을 맞히는 방식이라 반응 속도 대결이나 집탄 확인에 씁니다.</p>
<figure><img src="/img/e-target.jpg" alt="전자 표적" style="max-height:560px;object-fit:cover"><figcaption>빨간 불이 들어온 것이 전자 표적</figcaption></figure>

<figure><img src="/img/p/bang-table.jpg" alt="사로에 놓인 총" loading="lazy"><figcaption>사로 대여형 사격장. 각자 가져온 총을 테이블에 올려 두고 돌아가며 쏩니다.</figcaption></figure>
<h2 id="cost">준비물과 비용</h2>
<ul>
  <li><strong>사로·룸 대여료</strong>: 보통 1인 1시간 1만 원 안팎. 있었던 시간만큼 각자 냅니다.</li>
  <li><strong>총, 비비탄, 가스</strong>: 없으면 <a href="/gear/">공용 장비</a> 대여. 총 있는 부원이랑 같이 가면 대여료만 있으면 됩니다.</li>
  <li><strong>보안경</strong>: 필수. 없으면 공용 장비로 빌리세요.</li>
</ul>

<h2 id="safety">사격 안전수칙</h2>
<div class="box warn"><span class="t">모든 사람</span>
<ul>
  <li>쏘지 않을 때 <strong>손가락은 방아쇠울 밖</strong></li>
  <li><strong>총구 방향</strong> 항상 주의. 사람에게 겨누지 않기, 총구 들여다보지 않기</li>
  <li><strong>모든 총은 장전된 것</strong>으로 취급</li>
  <li><strong>표적과 그 뒤</strong>에 깨질 물건이 없는지 확인 후 사격</li>
  <li>사격 전 <strong>보안경</strong> 착용. 철망 고글은 안 됨</li>
  <li>실내 사격장에서 0.2g 초과 비비탄(중량탄) 사용 금지</li>
</ul></div>
<div class="box"><span class="t">사로에서</span>
<ul>
  <li>사로 안 출입 금지. 표적지 교체 중에는 전원 사격 중지</li>
  <li>장전, 사격은 운영진 안내에 따라서</li>
  <li>탄을 다 쓰거나 문제가 생기면 바로 운영진 호출</li>
</ul></div>
<div class="box"><span class="t">장비를 다루는 부원</span>
<ul>
  <li>(전동) 리포 배터리 과충전 금지, 리포백에 넣고 충전. 부풀면 바로 폐기</li>
  <li>(가스) 가스 든 탄창은 데우지 않기. 너무 차가워지면 가스를 빼고 데우기</li>
  <li>이동할 땐 케이스에 넣기. 칼라파트(주황, 파랑, 빨강 등) 필수</li>
</ul></div>

<h2 id="pistol">권총 사격</h2>
<p class="muted">오른손잡이, 오른눈 기준</p>
<h3>잡기</h3>
<ul>
  <li>오른손으로 손잡이를 쥐고 왼손으로 감쌉니다. 큰 틀은 다 비슷합니다.</li>
  <li>추천 파지: 왼손으로 오른손 세 손가락을 덮고, 왼손 엄지는 슬라이드 아래, 오른손 엄지는 왼손 엄지 위. 엄지 두 개가 앞을 향하게 됩니다.</li>
  <li><strong>슬라이드 위에 손 올리지 않기.</strong> 쏠 때 슬라이드가 뒤로 밀려서 다칩니다.</li>
  <li>눈과 권총 사이는 <strong>주먹 서너 개</strong> 정도. 너무 붙으면 슬라이드에 얼굴 맞습니다.</li>
</ul>
<figure><img src="/img/p/bang-pistol.jpg" alt="권총 사격" loading="lazy" style="max-height:560px;object-fit:cover"><figcaption>권총 사격</figcaption></figure>
<h3>조준</h3>
<ul>
  <li>눈 – 가늠자(뒤) – 가늠쇠(앞) – 표적을 일직선으로</li>
  <li><strong>가늠쇠에 초점, 표적은 흐리게.</strong> 아주 가까우면 상관없는데, 10m쯤에서 표적에 초점을 맞추면 탄이 위로 뜨기 쉽습니다.</li>
</ul>
''' + SIGHT + '''
<h3>호흡과 방아쇠</h3>
<ul>
  <li>숨 쉴 때마다 조준점이 위아래로 흔들립니다. 숨을 내쉬고 잠깐 멈춘 상태에서 쏘세요.</li>
  <li>천천히 쏠 땐 검지 끝마디, 빠르게 쏠 땐 둘째 마디로 당기면 편합니다.</li>
  <li>첫 발만 방아쇠가 무거운 권총이 있는데, 손을 느슨하게 쥐면 첫 발이 왼쪽으로 튑니다.</li>
</ul>

<h2 id="rifle">소총 사격</h2>
<p class="muted">오른손잡이, 오른눈 기준</p>
<h3>잡기</h3>
<ul>
  <li>오른손은 그립</li>
  <li>왼손은 핸드가드. 감아쥐든 받치든 탄창을 잡든 편한 대로</li>
  <li>개머리판은 어깨 안쪽에 붙이거나 살짝 걸쳐서 고정</li>
  <li>뺨은 개머리판에 붙여도 되고 헤드업으로 쏴도 됩니다.</li>
</ul>
<figure><img src="/img/p/ot2-shoot.jpg" alt="소총 사격" loading="lazy"><figcaption>거치대 사격 (2학기 OT)</figcaption></figure>
<h3>조준 · 호흡 · 방아쇠</h3>
<ul>
  <li>눈 – 가늠자 – 가늠쇠 – 표적 일직선. 레드도트면 점을 표적에 올리면 됩니다.</li>
  <li>호흡은 권총이랑 같고, 방아쇠는 걸리는 지점까지 부드럽게 당깁니다.</li>
</ul>
<p>탄착 모양을 보면 뭐가 문제인지 대충 나옵니다.</p>
''' + GROUPS + '''
<div class="box warn"><span class="t">주의</span>SCAR 같은 일부 총은 쏠 때 <strong>장전 손잡이가 앞뒤로 움직입니다.</strong> 손이 걸려 있으면 꽤 아픕니다.</div>

<h2 id="jam">총이 안 나갈 때</h2>
<ol class="steps">
  <li><strong>탄 확인</strong> 다 쓰면 노리쇠나 슬라이드가 뒤로 물린 채 멈춥니다. AK는 해머가 안 내려옵니다.</li>
  <li><strong>가스 확인</strong> 탄창을 빼서 금색 밸브를 눌러 보세요. 쑥 들어가면 가스가 없는 겁니다.</li>
  <li><strong>그래도 안 되면 고장</strong> 직접 분해하지 말고 운영진을 부르세요.</li>
</ol>

<h2 id="miss">안 맞을 때</h2>
<h3>영점 문제</h3>
<p>조준선과 탄이 떨어지는 지점이 만나는 곳이 영점입니다. 사람마다 체형이 다르고 총마다 오차, 마모가 있어서 남이 잡아 둔 영점이 나한테는 안 맞을 수 있습니다.</p>
<h3>홉업 문제</h3>
<p>에어소프트건은 강선 대신 <strong>홉업</strong>이라는 고무 부품으로 비비탄에 역회전을 걸어 띄워 보냅니다. 고무가 제자리를 못 누르면 탄이 좌우로 휩니다.</p>
<div class="box tip"><span class="t">오조준</span>탄이 맞는 위치 반대쪽으로 살짝 옮겨 겨누면 됩니다. 조준점보다 왼쪽 위에 맞으면 오른쪽 아래를 겨누는 식입니다.</div>
'''
p, n = neighbors('shooting')
page('shooting', '사격', '', '사격', '사격장 이용, 안전수칙, 권총·소총 기본 자세.', shooting, p, n)

# ---------------------------------------------------------------- 게임
game = toc([('what', '서바이벌 게임이란'), ('how', '세에모 게임 방식'), ('before', '게임 전'), ('during', '게임 중 규칙'), ('kit', '준비물'), ('hurt', '맞으면 아픈가')]) + '''
<figure><img src="/img/game-cqb.jpg" alt="실내 구역 게임"></figure>
<h2 id="what">서바이벌 게임이란</h2>
<p>6mm 비비탄을 쏘는 <strong>모형 총</strong>으로 팀을 나눠 하는 모의 교전입니다.</p>
<p>보통 <strong>한 발만 맞아도 전사</strong>입니다. 그 라운드에서 빠지거나 정해진 부활 지점에 갔다 와야 합니다. 깃발 점령, 섬멸 같은 목표를 정해 놓고 필드를 뛰어다니며 합니다.</p>

<h2 id="how">세에모 게임 방식</h2>
<ul>
  <li>지금은 <strong>타대 에어소프트 동아리·소모임과 같이</strong> 합니다. 건국대, 가천대 등과 했고 여주 대학 연합전에도 나갑니다.</li>
  <li>장소는 곤지암, 양주, 여주 같은 경기도 게임 필드</li>
  <li>대규모 오픈 게임, 다른 팀 주말 오픈 게임도 나가 볼 계획입니다.</li>
  <li>비비탄은 <strong>0.2g</strong></li>
</ul>
<figure><img src="/img/game-group-2501.jpg" alt="연합 게임 단체 사진"><figcaption>건국대 에어소프트 동아리 K.A.C 주관 게임 (2025년 1월)</figcaption></figure>

''' + gal([('yeoju5-run','야외 필드','여주 플레이그라운드'),('norimaru10-kneel','실내 필드','노리마루'),('yeoju11','팀 진입','여주 대학 연합전')],'tall') + '''
<h2 id="before">게임 전</h2>
<ol class="steps">
  <li><strong>규정 숙지</strong> 타대와 할 때는 호스트 학교와 필드의 탄종, 게임 규칙을 따릅니다.</li>
  <li><strong>장비 확인</strong> 필드 규정에 안 맞는 총은 그날 못 씁니다.</li>
  <li><strong>보호구 착용</strong> 보안경 필수. 장갑, 모자, 안면 마스크도 웬만하면 쓰세요.</li>
  <li><strong>준비 운동</strong> 위험한 곳 미리 확인하고, 손목·발목은 꼭 풀고 시작합니다.</li>
  <li><strong>모르면 질문</strong> 궁금한 건 시작 전에 운영진이나 호스트에게 물어보세요.</li>
</ol>
<div class="box warn"><span class="t">복장 금지</span>북한군, 구 일본군, 나치 등 논란이 될 복장은 금지입니다.</div>

<h2 id="during">게임 중 규칙</h2>
<div class="cards">
  <div class="card"><h4>맞으면 「전사」</h4><p>손 들고 「전사」 크게 외치고 퇴장 구역으로 이동</p></div>
  <div class="card"><h4>좀비 금지</h4><p>맞은 걸 알고도 계속 뛰는 「좀비」는 절대 금지</p></div>
  <div class="card"><h4>확인 사살 금지</h4><p>전사한 사람에게 일부러 여러 발 쏘면 퇴장될 수 있음</p></div>
  <div class="card"><h4>수류탄 판정</h4><p>호스트 규정대로</p></div>
</div>
<p>상대 팀 존중은 기본입니다.</p>

<h2 id="kit">준비물</h2>
<div class="cards">
  <div class="card"><span class="k">꼭</span><h4>장비</h4><p>주무장(소총), 탄창 2개 이상, 0.2g 비비탄, 비비로더, 배터리 또는 가스, 건 캐리어</p></div>
  <div class="card"><span class="k">꼭</span><h4>보호구</h4><p>보안경 + 철망 마스크, 모자(캡모자·등산모), 장갑, 편한 운동화·등산화</p></div>
  <div class="card"><span class="k">선택</span><h4>군장</h4><p>부무장(권총), 바라클라바, 전술 벨트, 플레이트 캐리어, 헬멧, 팔토시, 무릎·팔꿈치 보호대</p></div>
  <div class="card"><span class="k">개인 취향</span><h4>컨디션</h4><p>선크림, 얼음물, 보조배터리, 여벌 옷, 수건, 휴대용 선풍기</p></div>
</div>
<div class="box tip"><span class="t">처음엔 이 정도면 됩니다</span>집에 있는 모자, 장갑(다이소 1,000원짜리도 됨), 셔츠나 집업·바람막이, 청바지. 총이랑 보호구는 <a href="/gear/">공용 장비</a>로 빌리면 됩니다.</div>

<h2 id="hurt">맞으면 아픈가</h2>
<p>눈 말고 다른 곳에 0.2g 비비탄을 맞으면 보통 <strong>따끔한 정도</strong>입니다. 두꺼운 옷을 입으면 훨씬 덜합니다.</p>
<p>눈은 실명까지 갈 수 있지만 <strong>보안경만 쓰면 막을 수 있습니다.</strong> 그래서 보안경 착용과 0.2g 비비탄 사용은 필수입니다.</p>
'''
p, n = neighbors('game')
page('game', '서바이벌 게임', '', '서바이벌 게임', '게임 방식, 규칙, 준비물.', game, p, n)

# ---------------------------------------------------------------- 회칙
rules = toc([('safety', '기본 안전수칙'), ('basic', '에어소프트 기본'), ('club', '활동'), ('gear', '공용 장비'), ('detail', '세부 기준'), ('game', '서바이벌 게임')]) + '''
<p class="lead">2026년 1학기 개정 회칙입니다.</p>

<h2 id="safety"><span class="n">1</span>기본 안전수칙</h2>
<ol>
  <li>모든 총은 약실에 비비탄이 들어 있는 것으로 여긴다.</li>
  <li>늘 총구 방향을 신경 쓴다. 게임이 아니면 사람이나 깨질 수 있는 물건을 겨누지 않고, 표적 주변의 깨질 물건을 확인한다.</li>
  <li>쏘지 않을 때는 손가락을 방아쇠에서 뗀다(트리거 세이프티, 오발 예방).</li>
  <li>보안경을 반드시 쓴다(안전사고 예방).</li>
  <li>실내 사격장에서는 0.2g보다 무거운 비비탄(중량탄)을 쓰지 않는다(사격장 기물 파손 예방).</li>
  <li>가스를 넣은 가스건 탄창을 데우지 않는다(폭발 사고 예방).</li>
</ol>

<h2 id="basic"><span class="n">2</span>에어소프트 기본</h2>
<ol>
  <li>모든 총은 앞과 옆에서 잘 보이도록 총구 끝 약 0.5~1cm를 눈에 띄는 색으로 칠한다(칼라파트). 수정탄 총과 모델건도 같다. 단, 아크로 PPK처럼 KC 인증 때부터 매립식 칼라파트였던 총은 예외로 한다.</li>
  <li>사격장과 일반 게임에서 중량탄(0.2g 초과)을 쓰지 않는다. 게임 주최 측이 허가한 경우는 예외로 한다.</li>
  <li>총을 드러내고 들고 다니지 않는다(오픈 캐리 금지). 허가받은 사유지(사격장, 게임장 등)는 예외로 한다.</li>
  <li>쏴도 되는 대상(상대 팀, 표적)에게만 쏜다.</li>
</ol>

<h2 id="club"><span class="n">3</span>활동</h2>
<ol>
  <li>모든 부원은 가입할 때 가입비 5,000원을 한 번 낸다. 휴식 등의 이유로 내지 않은 기존 부원은 오픈채팅방(대기소)에 남아 활동할 수 있다.</li>
  <li>정기·번개 모임 비용은 참가자끼리 똑같이 나눈다.</li>
  <li>정기·비정기 모임을 한 달에 최소 한 번 열며, 참석 여부는 부원 자유다.</li>
  <li>에어소프트로 사회적 논란이 될 행동(오픈 캐리, 행인을 향한 사격, 동물 학대 등)을 금지한다.</li>
  <li>물의를 일으킨 부원에게는 운영진 논의를 거쳐 경고나 퇴출을 줄 수 있다.</li>
  <li>남의 장비를 주인 허락 없이 만지거나 작동하지 않는다.</li>
  <li>정치·종교 등 분란을 일으킬 수 있는 이야기를 모임이나 단톡방에서 하면 경고 없이 퇴출한다. 성향과 관계없이 같다.</li>
  <li>남의 장비를 쓰다 망가뜨리면, 주인이 직접 고칠 수 있을 때는 부품값과 약간의 사례를, 직접 고칠 수 없을 때는 부품값과 공임비를 변상한다.</li>
</ol>

<h2 id="gear"><span class="n">4</span>공용 장비</h2>
<ol>
  <li>공용 장비는 가입비로 마련한 소모임 장비로, 총이나 필수 장비가 없는 부원 누구나 사격장·게임장에서 무료로 빌릴 수 있다.</li>
  <li>공용 장비는 늘 깨끗하고 작동하는 상태로 유지한다.</li>
  <li>빌린 사람은 쓴 뒤 원래 상태로 돌려줄 의무가 있다.</li>
  <li>빌리는 기간은 최대 2일이며, 운영진 재량으로 달라질 수 있다.</li>
  <li>누구나 기증으로 공용 장비를 늘릴 수 있다.</li>
  <li>꼭 필요한 공용 장비(예: 메인 소총)는 회비로 산다.</li>
  <li>쓰다 망가뜨리면, 소모임에서 고칠 수 있을 때는 부품값·택배비·추가 수리비를, 고칠 수 없을 때는 부품값·택배비·공임비를 변상한다.</li>
</ol>
<p class="muted">장비 목록은 <a href="/gear/">공용 장비</a> 참고.</p>

<h2 id="detail"><span class="n">5</span>세부 기준</h2>
<h3>칼라파트</h3>
<ul>
  <li>총구 부분을 빨강·파랑·초록·형광색으로 칠하거나, 금색·은색으로 전체를 칠하는 것을 권장한다.</li>
  <li>레일 커버식 칼라파트는 인정하지 않는다.</li>
  <li>신품부터 매립된 칼라파트(아크로 PPK/S)나 정면에서 보이지 않는 핸드가드식 칼라파트(일부 국산 AK)는 KC 인증 여부를 확인하고 운영진과 당사자가 논의해 판단한다.</li>
</ul>
<h3>수정탄</h3>
<ul>
  <li>에어소프트건과 같은 기준을 적용하며, 사격장·게임장에서 따로 사용 허가를 받은 경우에만 쓸 수 있다.</li>
</ul>

<h2 id="game"><span class="n">6</span>서바이벌 게임</h2>
<ol>
  <li>다른 학교와 게임할 때는 호스트 학교의 탄종·게임 규정과 필드 규정을 따른다.</li>
  <li>세종대가 호스트일 때는 0.2g 비비탄을 기준으로 하며, 규정에 맞지 않는 총은 쓸 수 없다.</li>
  <li>보안경은 반드시 가지고 와서 쓰며, 장갑·모자·안면 마스크도 권장한다.</li>
  <li>게임 전에 위험 요소를 살피고 준비 운동을 한다(최소한 손목·발목 돌리기).</li>
  <li>사회적으로 논란이 될 복장(북한군, 구 일본군, 나치 등)은 금지한다.</li>
  <li>궁금하거나 이해되지 않는 점은 게임 전에 운영진이나 호스트에게 자세히 묻는다.</li>
  <li>탄에 맞으면 손을 들고 「전사」를 외치며 퇴장 구역으로 간다.</li>
  <li>맞은 것을 알고도 계속하는 「좀비」 행위는 엄격히 금한다.</li>
  <li>모든 게임은 상대를 존중하며 한다.</li>
  <li>이미 전사한 사람에게 일부러 여러 번 쏘면 퇴장 사유가 될 수 있다.</li>
  <li>수류탄 판정은 게임 호스트 규정을 따른다.</li>
</ol>
'''
p, n = neighbors('rules')
page('rules', '회칙', '', '회칙', '모든 부원이 지켜야 하는 안전수칙과 규정.', rules, p, n)

# ---------------------------------------------------------------- 가입·FAQ
join = toc([('who', '가입 대상'), ('how', '가입 절차'), ('fee', '비용'), ('after', '가입 후'), ('faq', '자주 묻는 질문')]) + f'''
<h2 id="who">가입 대상</h2>
<p class="lead">에어소프트, 사격, 밀리터리에 관심 있는 세종대 학우면 됩니다. 아무것도 몰라도 상관없습니다.</p>
<ul>
  <li>재학생, 휴학생, 대학원생, 졸업생 등 세종대 관련자</li>
  <li>군필 여부, 군종 무관</li>
  <li>장비 없어도 됨 (<a href="/gear/">공용 장비</a> 무료 대여)</li>
</ul>

<h2 id="how">가입 절차</h2>
<ol class="steps">
  <li><strong>입부 신청서 작성</strong> 신입 모집은 학기 초에 합니다.</li>
  <li><strong>카톡 연락</strong> 신청서 마지막에 적힌 대로 연락하면 소모임장과 간단히 비대면 상담을 합니다. 체력, 예산, 하고 싶은 활동 정도 얘기합니다.</li>
  <li><strong>단톡방 입장</strong> 공지방, 잡담방에 초대됩니다. 공지방 알림은 꼭 켜 두세요.</li>
  <li><strong>가입비 입금</strong> 안내받은 모임통장으로 5,000원 (입금자명은 본인 이름)</li>
</ol>
<p><a class="btn p" href="{FORM}" target="_blank" rel="noopener">입부 신청서 열기</a><a class="btn s" href="{INSTA}" target="_blank" rel="noopener">인스타그램으로 문의</a></p>
<p class="muted">신청서는 모집 기간에만 열려 있습니다. 기간이 아니면 인스타 DM 주세요.</p>

<h2 id="fee">비용</h2>
<div class="tblwrap"><table class="tbl">
  <tr><th>항목</th><th>금액</th><th>설명</th></tr>
  <tr><td>가입비</td><td>5,000원</td><td>가입 시 1회. 공용 장비 구입·유지, 모임 운영에 사용</td></tr>
  <tr><td>모임 비용</td><td>N분의 1</td><td>사로비, 게임비 등은 참가자끼리 나눔</td></tr>
  <tr><td>공용 장비 대여</td><td>무료</td><td>부원 누구나</td></tr>
</table></div>

<h2 id="after">가입 후</h2>
<ul>
  <li>게임, 정기 모임, 번개 일정은 공지방에 올라옵니다. 참석은 자유입니다.</li>
  <li>번개를 열고 싶으면 운영진한테 갠톡 주세요. 공지방 투표 올리는 걸 도와드립니다.</li>
  <li>운영진(총무, 운영부, 홍보부) 지원은 언제든 받습니다.</li>
  <li>처음 나오기 전에 <a href="/shooting/#safety">안전수칙</a>이랑 <a href="/rules/">회칙</a>은 꼭 읽고 와 주세요.</li>
</ul>

<h2 id="faq">자주 묻는 질문</h2>
<details><summary>세에모는 뭐 하는 모임인가요?</summary><div class="a">사격이나 에어소프트 좋아하는 학우들끼리 모여서 같이 즐기려고 만든 모임입니다.</div></details>
<details><summary>에어소프트가 뭔가요?</summary><div class="a">어릴 때 바닥에 굴러다니던 하얀 비비탄의 성인용 버전입니다. 압축 공기나 가스로 플라스틱 비비탄을 쏘는 총 모양 취미 용품이고, 자세한 건 <a href="/start/">입문 가이드</a>에 있습니다.</div></details>
<details><summary>얼마나 자주 모이나요?</summary><div class="a">시험 기간 빼고 월 1회 이상 정기 모임이 있고, 번개는 수시로 열립니다.</div></details>
<details><summary>총이나 장비가 꼭 있어야 하나요?</summary><div class="a">없어도 됩니다. 소총, 권총, 보안경, 군장까지 <a href="/gear/">공용 장비</a>로 무료 대여됩니다. 게임을 자주 나가게 되면 개인 장비를 맞추는 게 편합니다.</div></details>
<details><summary>활동은 어디서 하나요?</summary><div class="a">사격은 주로 사당역, 도림천역 근처 사격장이고, 게임은 곤지암, 양주, 여주 같은 경기도 필드로 갑니다.</div></details>
<details><summary>맞으면 다치지 않나요?</summary><div class="a">사격장에서는 맞을 일이 거의 없고, 다치는 건 대부분 보안경을 안 썼거나 부주의한 경우입니다. 게임에서 눈 말고 다른 데 0.2g 비비탄을 맞으면 보통 따끔한 정도고, 눈은 보안경으로 막습니다. 세에모는 보안경과 0.2g 비비탄이 필수입니다.</div></details>
<details><summary>휴학하거나 졸업해도 활동할 수 있나요?</summary><div class="a">네, 계속 활동할 수 있습니다. 졸업하면 명부 정리 때문에 운영진에게만 알려 주세요.</div></details>
<p class="muted" style="margin-top:20px">다른 질문은 <a href="{INSTA}" target="_blank" rel="noopener">인스타그램 @sejong_airsoftgroup</a> DM으로 주세요.</p>
'''
p, n = neighbors('join')
page('join', '가입·FAQ', '', '가입 안내', '가입 절차, 비용, 자주 묻는 질문.', join, p, n)
print('ok')

# ---------------------------------------------------------------- 메인
MAIN_CSS = '''<style>
.hero{background:var(--dark);color:#efe8d3;overflow:hidden;position:relative}
.hero .in{max-width:1080px;margin:0 auto;padding:64px 20px 72px;display:grid;grid-template-columns:1.1fr .9fr;gap:44px;align-items:center}
.hero .logo{width:96px;height:96px;border-radius:50%;box-shadow:0 0 0 4px rgba(255,255,255,.08)}
.hero h1{font-size:clamp(36px,5.6vw,60px);line-height:1.15;margin:18px 0 16px;color:#fff;letter-spacing:-.025em}
.hero h1 em{font-style:normal;color:var(--orange)}
.hero p{font-size:19px;color:#cfc8ae;margin:0 0 28px;max-width:520px}
.hero .ph{position:relative}
.hero .in > *{min-width:0}
.hero .ph img{border-radius:16px;width:100%;aspect-ratio:4/5;object-fit:cover;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.hero .ph .badge{position:absolute;left:-18px;bottom:26px;background:var(--orange);color:#fff;font-weight:800;padding:10px 16px;border-radius:10px;font-size:15px;box-shadow:0 8px 20px rgba(0,0,0,.25)}
.facts{background:var(--olive);color:#fff}
.facts .in{max-width:1080px;margin:0 auto;padding:22px 20px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.facts b{display:block;font-size:24px;line-height:1.3}
.facts span{font-size:14px;color:#dfe3c6}
.sec{max-width:1080px;margin:0 auto;padding:76px 20px}
.sec h2{font-size:clamp(26px,3.6vw,36px);letter-spacing:-.02em;margin:0 0 10px;line-height:1.3}
.sec .eb{font-size:13px;font-weight:800;letter-spacing:.16em;color:var(--orange)}
.sec .sd{color:var(--sub);font-size:18px;margin:0 0 34px;max-width:640px}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.tile{position:relative;border-radius:16px;overflow:hidden;min-height:380px;display:flex;align-items:flex-end;color:#fff;text-decoration:none;background:#333 center/cover}
.tile::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 30%,rgba(20,22,14,.88))}
.tile div{position:relative;z-index:1;padding:24px}
.tile h3{margin:0 0 6px;font-size:24px}
.tile p{margin:0 0 10px;color:#e7e2cf;font-size:15.5px;line-height:1.6}
.tile span{font-weight:800;color:#ffb27a;font-size:15px}
.tile:hover{color:#fff}
.tile:hover span{color:#fff}
.band{background:var(--sand)}
.split{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}
.nums{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.nums div{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:18px 20px}
.nums b{display:block;font-size:34px;color:var(--olive);line-height:1.2}
.nums span{color:var(--sub);font-size:15px}
.recent{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.recent li{background:var(--paper);border:1px solid var(--line);border-top:4px solid var(--olive2);border-radius:12px;padding:16px 18px}
.recent time{font-size:13.5px;font-weight:800;color:var(--orange)}
.recent b{display:block;font-size:16.5px;line-height:1.45;margin-top:4px}
.safe{background:var(--dark);color:#efe8d3}
.safe h2{color:#fff}
.safe .sd{color:#cfc8ae}
.rules4{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;counter-reset:r}
.rules4 div{border:1px solid #444b33;border-radius:12px;padding:18px;counter-increment:r}
.rules4 div::before{content:"0" counter(r);display:block;font-weight:900;color:var(--orange);font-size:20px;margin-bottom:6px}
.rules4 b{color:#fff;font-size:17px;display:block;margin-bottom:4px}
.rules4 p{margin:0;color:#bdb79e;font-size:15px;line-height:1.6}
.join{text-align:center}
.join .sd{margin-left:auto;margin-right:auto}
.more{display:inline-block;margin-top:22px;font-weight:800;text-decoration:none}
.sec h2 + .tiles,.sec h2 + .recent{margin-top:24px}
@media (max-width:900px){
  .hero .in{grid-template-columns:1fr;padding:44px 20px 52px;gap:30px}
  .hero .ph{max-width:420px}
  .hero .ph .badge{left:12px}
  .facts .in{grid-template-columns:repeat(2,1fr)}
  .tiles{grid-template-columns:1fr}
  .tile{min-height:300px}
  .split{grid-template-columns:1fr;gap:28px}
  .recent{grid-template-columns:repeat(2,1fr)}
  .rules4{grid-template-columns:repeat(2,1fr)}
  .sec{padding:56px 20px}
}
@media (max-width:480px){.recent,.rules4{grid-template-columns:1fr}}
</style>
'''
MAIN_JS = r'''<script>
/* 공용 장비 숫자: /data/gear.json(운영진 시트에서 2시간마다 자동 생성)으로 갱신. 실패하면 위 숫자 그대로 */
(function(){
function set(k,v){document.querySelectorAll('[data-g="'+k+'"]').forEach(function(e){e.textContent=v})}
fetch('/data/gear.json',{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){
  var rows=d.rows||[];if(rows.length<5)return;
  var c={rifle:0,pistol:0,goggle:0,battery:0},k={};
  rows.forEach(function(r){var q=parseInt(r[3],10);if(isNaN(q))q=r[0]=='소총'||r[0]=='권총'?1:0;var n=r[2]||'';
    if(r[0]=='소총'){c.rifle+=q;var h=(r[1]||'').trim()||'기타';k[h]=(k[h]||0)+q}
    else if(r[0]=='권총')c.pistol+=q;
    else if(n.trim()=='보안경')c.goggle+=q;
    else if(/배터리/.test(n))c.battery+=q;});
  set('sum','소총 '+c.rifle+' · 권총 '+c.pistol);set('rifle',c.rifle+'정');set('pistol',c.pistol+'정');
  set('goggle',c.goggle+'개');set('battery',c.battery+'개');
  set('rifle-k','소총 · '+Object.keys(k).sort(function(a,b){return k[b]-k[a]}).map(function(h){return h+' '+k[h]}).join(', '));
}).catch(function(){});
})();
</script>
'''
main = head('세에모 SAG | 세종대학교 에어소프트 소모임', '세종대 에어소프트 소모임 세에모(SAG). 비비탄 사격장, 타대 연합 서바이벌 게임, 축제 사격 부스. 공용 장비 무료 대여.', '').replace('</head>', MAIN_CSS + '</head>') + nav('') + f'''
<section class="hero"><div class="in">
  <div>
    <img class="logo" src="/img/logo.png" alt="세에모 로고">
    <h1>세종대<br><em>에어소프트</em> 소모임</h1>
    <p>비비탄 사격장 다니고, 타대 동아리랑 서바이벌 게임 뜁니다. 총 없으면 공용 장비 빌려 쓰면 됩니다.</p>
    <a class="btn p" href="/join/">가입 안내</a><a class="btn s" href="/start/" style="background:transparent;color:#efe8d3;border-color:#5a6146">입문 가이드 →</a>
  </div>
  <div class="ph"><img src="/img/lineup.jpg" alt="세에모 공용 장비"><div class="badge">공용 장비</div></div>
</div></section>

<div class="facts"><div class="in">
  <div><b>2024.05</b><span>창립</span></div>
  <div><b>월 1회 이상</b><span>정기 모임</span></div>
  <div><b data-g="sum">소총 6 · 권총 5</b><span>공용 장비</span></div>
  <div><b>재학·휴학·졸업생</b><span>가입 가능</span></div>
</div></div>

<section class="sec">
  <h2>주로 하는 것</h2>
  <div class="tiles">
    <a class="tile" href="/shooting/" style="background-image:url(/img/p/bang-pistol.jpg)"><div><h3>사격</h3><p>사당, 도림천, 역삼 쪽 사격장. 종이·철제·전자 표적</p><span>사격 →</span></div></a>
    <a class="tile" href="/game/" style="background-image:url(/img/p/yeoju5-run.jpg)"><div><h3>서바이벌 게임</h3><p>타대 동아리와 곤지암, 여주 필드에서</p><span>게임 →</span></div></a>
    <a class="tile" href="/activity/#booth" style="background-image:url(/img/p/fest26-booth.jpg)"><div><h3>축제 부스</h3><p>세종대 축제 사격 체험 부스 「세에모 레인지」</p><span>활동 기록 →</span></div></a>
  </div>
</section>

<div class="band"><section class="sec"><div class="split">
  <div>
    <h2>공용 장비</h2>
    <p class="sd" style="margin-bottom:18px">회비로 사고 부원들이 기증한 장비입니다. 부원이면 무료로 빌릴 수 있고, 소총·권총부터 보안경, 플레이트 캐리어까지 있습니다.</p>
    <a class="btn d" href="/gear/">장비 목록</a>
  </div>
  <div class="nums">
    <div><b data-g="rifle">6정</b><span data-g="rifle-k">소총 · 전동 4, 가스 2</span></div>
    <div><b data-g="pistol">5정</b><span>권총 · 가스, CO2, HPA</span></div>
    <div><b data-g="goggle">8개</b><span>보안경</span></div>
    <div><b data-g="battery">12개</b><span>전동건 리포 배터리</span></div>
  </div>
{MAIN_JS}</div></section></div>

<section class="sec">
  <h2>최근 활동</h2>
  <ul class="recent">
    <li><time>2026.11.14</time><b>여주 대학 연합전</b></li>
    <li><time>2026.07.04</time><b>노리마루 서바이벌 게임</b></li>
    <li><time>2026.05.20 – 22</time><b>세종대 축제 부스 「세에모 레인지」</b></li>
    <li><time>2026.05.09</time><b>여주 플레이그라운드 대학 연합전</b></li>
  </ul>
  <a class="more" href="/activity/">전체 기록 →</a>
</section>

<section class="safe"><div class="sec">
  <h2>기본 안전수칙</h2>
  <p class="sd">처음 나오는 날 운영진이 다시 설명합니다. 이 네 가지는 꼭 지켜 주세요.</p>
  <div class="rules4">
    <div><b>모든 총은 장전된 것으로</b><p>비비탄이 들어 있다고 생각하고 다룹니다.</p></div>
    <div><b>총구 방향 주의</b><p>게임 중이 아니면 사람에게 겨누지 않습니다.</p></div>
    <div><b>손가락은 방아쇠 밖</b><p>쏠 때만 방아쇠에 손가락을 넣습니다.</p></div>
    <div><b>보안경 필수</b><p>사격장이든 게임장이든 무조건 씁니다.</p></div>
  </div>
  <a class="more" href="/rules/" style="color:#ffb27a">회칙 →</a>
</div></section>

<section class="sec join">
  <h2>가입</h2>
  <p class="sd">에어소프트, 사격, 밀리터리에 관심 있는 세종대 학우면 됩니다(재학·휴학·졸업생). 가입비는 5,000원 한 번입니다.</p>
  <a class="btn p" href="/join/">가입 절차</a><a class="btn s" href="{INSTA}" target="_blank" rel="noopener">인스타그램</a>
</section>
''' + FOOT
open(f'{ROOT}/index.html', 'w').write(main)
print('main ok')
