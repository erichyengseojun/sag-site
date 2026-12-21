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
<meta name="robots" content="noindex">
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
  <div><a href="{INSTA}" target="_blank" rel="noopener">인스타그램 @sejong_airsoftgroup</a> · <a href="/join/">가입 안내</a> · <a href="/rules/">회칙</a><br>에어소프트건은 사격장·게임장에서만 사용해요.</div>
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
  <div class="eyebrow">{eyebrow}</div>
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
    return '<nav class="toc"><b>이 페이지</b><ol>' + ''.join(f'<li><a href="#{a}">{b}</a></li>' for a, b in items) + '</ol></nav>'



def gal(items, cls=''):
    out=f'<div class="gal {cls}">'
    for f,b,c in items:
        pic=f'<img src="/img/p/{f}.jpg" alt="{b}" loading="lazy">' if f else '<div class="ph">사진 준비 중</div>'
        out+=f'<figure>{pic}<figcaption><b>{b}</b>{c}</figcaption></figure>'
    return out+'</div>'

# ---------------------------------------------------------------- 소개
about = toc([('why', '세에모는 왜 만들었나'), ('what', '무엇을 하나'), ('safe', '안전한 기준'), ('org', '운영 방식'), ('mascot', '로고와 마스코트')]) + '''
<h2 id="why">세에모는 왜 만들었나</h2>
<p class="lead">세에모(세종대 에어소프트 소모임, SAG)는 에어소프트를 즐기는 세종대 학우와, 해 보고 싶은데 어디서 시작할지 모르는 학우를 잇기 위해 만든 모임이에요.</p>
<p>혼자 시작하면 장비, 장소, 규칙을 다 스스로 알아봐야 해서 입문 문턱이 높아요. 세에모는 그 문턱을 낮추고, <strong>학교 안에서 에어소프트와 서바이벌 게임이라는 레저 취미를 건전하게 나누는 자리</strong>를 만드는 것을 목표로 해요.</p>
<p>재학생, 휴학생, 대학원생, 졸업생 모두 함께할 수 있어요. 군 복무 여부나 출신 군종과도 상관없어요.</p>

<h2 id="what">무엇을 하나</h2>
<div class="cards">
  <div class="card"><span class="k">SHOOTING</span><h4>에어소프트 사격</h4><p>실탄 사격보다 훨씬 싸고 가까워요. 사당, 역삼, 신도림 등 서울 곳곳 사격장에서 종이·철제·전자 표적을 쏴요.</p></div>
  <div class="card"><span class="k">GAME</span><h4>서바이벌 게임</h4><p>교류하는 다른 대학 에어소프트 동아리와 함께 경기도 필드에서 팀 게임을 해요.</p></div>
  <div class="card"><span class="k">EVENT</span><h4>행사·전시</h4><p>플래툰 컨벤션, DX KOREA, KADEX 같은 에어소프트·방산 행사에 함께 가요.</p></div>
  <div class="card"><span class="k">FESTIVAL</span><h4>축제 사격 부스</h4><p>세종대 축제에서 사격 체험 부스 「세에모 레인지」를 운영해요.</p></div>
</div>
<p>자세한 기록은 <a href="/activity/">활동</a> 페이지에 있어요.</p>

<h2 id="safe">안전한 기준으로 해요</h2>
<p>사람이 많이 모이는 대규모 오픈 게임은 중량탄, 치팅 같은 위험이 있어 입문자가 처음부터 아프게 배우는 경우가 많아요.</p>
<p>세에모와 교류 동아리의 게임은 <strong>0.2g 비비탄</strong>을 쓰고 <strong>보안경 착용을 의무</strong>로 해서 비교적 안전하고 재미있게 즐길 수 있어요.</p>
<div class="box tip"><span class="t">처음이라면</span>총이나 장비가 없어도 돼요. <a href="/gear/">공용 장비</a>를 무료로 빌려 드리고, 처음 오는 날 운영진이 다루는 법과 안전수칙을 알려 드려요.</div>

<h2 id="org">운영 방식</h2>
<ul>
  <li><strong>운영진</strong>: 회장과 총무, 운영부, 홍보부로 나뉘어 있어요. 운영진은 언제든 지원할 수 있어요.</li>
  <li><strong>모임</strong>: 시험 기간을 빼고 한 달에 한 번 이상 정기 모임을 열어요. 부원이 여는 번개도 환영해요.</li>
  <li><strong>비용</strong>: 가입비는 가입할 때 한 번 5,000원이에요. 모임 비용(사격장 사로비, 게임비 등)은 참가자끼리 똑같이 나눠요.</li>
  <li><strong>단톡방</strong>: 공지방(운영진만 글 씀, 알림 켜 두기)과 잡담방으로 나뉘어 있어요.</li>
  <li><strong>졸업 후</strong>: 소모임이라 휴학하거나 졸업해도 계속 활동할 수 있어요. 졸업하면 명부 정리를 위해 운영진에게 알려 주세요.</li>
</ul>

<h2 id="mascot">로고와 마스코트</h2>
<div style="display:flex;gap:22px;align-items:center;flex-wrap:wrap">
  <img src="/img/logo.png" alt="KIRIN BERET 로고" style="width:180px;border-radius:50%">
  <p style="flex:1;min-width:220px;margin:0">베레모를 쓰고 M4를 든 기린이 세에모 마스코트예요. 패치에는 <strong>KIRIN BERET · SEJONG UNIVERSITY AIRSOFT TEAM</strong>이 새겨져 있어요. 마스코트는 2024년 7월에 정했어요.</p>
</div>
'''
p, n = neighbors('about')
page('about', '소개', 'ABOUT', '세에모를 소개해요', '사격과 에어소프트를 즐기는 세종대 학우들의 모임이에요.', about, p, n)

# ---------------------------------------------------------------- 활동
activity = toc([('y2026', '2026년'), ('booth', '축제 부스 「세에모 레인지」'), ('y2025', '2025년'), ('y2024', '2024년 · 창립')]) + '''

<h2 id="y2026">2026년</h2>
<h3>1학기</h3>
<ul class="tl">
  <li><time>3월</time>신입 부원 모집, 회칙 개편, 공용 장비 대여 시작</li>
  <li><time>봄</time>플래툰 컨벤션 참가</li>
  <li class="k"><time>5월 9일</time>여주 플레이그라운드 대학 연합전</li>
  <li class="k"><time>5월 20일 ~ 22일</time>세종대 축제 사격 부스 「세에모 레인지」</li>
  <li><time>6월</time>강남 실탄 사격장 방문</li>
  <li><time>1학기</time>사당 뱅브로스 사격장 모임</li>
  <li><time>7월 4일</time>노리마루 서바이벌 게임</li>
</ul>
''' + gal([('yeoju5-run','여주 대학 연합전','2026년 5월'),('norimaru7-team','노리마루 게임','2026년 7월'),('norimaru7-action','노리마루 게임','2026년 7월'),('bang-group','뱅브로스 사격장','1학기 사격 모임'),('platoon','플래툰 컨벤션','에어소프트 행사')]) + '''
<h3>2학기</h3>
<ul class="tl">
  <li><time>9월</time>2학기 OT</li>
  <li><time>10월 9일</time>한글날 노리마루 게임</li>
  <li class="k"><time>가을</time>KCTC 민간 마일즈 경연대회 참가</li>
  <li class="k"><time>11월 14일</time>여주 대학 연합전</li>
</ul>

''' + gal([('ot2-shoot','2학기 OT','사격장에서'),('norimaru10-kneel','한글날 노리마루 게임','2026년 10월'),('kctc-tank','KCTC 마일즈 경연대회','전시 전차'),('kctc-rpg','KCTC 마일즈 경연대회','2026년 가을'),('yeoju11','여주 대학 연합전','2026년 11월')]) + '''
<h2 id="booth">축제 부스 「세에모 레인지」</h2>
<p>세종대 축제 기간에 학우들이 직접 쏴 볼 수 있는 사격 체험장을 열어요. 오락실 사격 게임이나 문구점 딱총과는 다른 반동과 타격감을 느낄 수 있어요. 부스는 사전 안전성 테스트를 거치고, 부원이 사로마다 붙어 안전수칙을 지도해요.</p>
''' + gal([('fest26-poster','2026 SAG RANGE','부스 포스터'),('fest26-booth','세에모 레인지','비 오는 날에도'),('fest26-shoot','사격 체험','학우가 직접 쏴 봐요'),('fest26-price','가격표','2026년')]) + '''
<div class="tblwrap"><table class="tbl">
  <tr><th>체험</th><th>내용</th><th>2026년 가격</th></tr>
  <tr><td>가스건 소총</td><td>AK, M16 계열 등 30발</td><td>5,500원</td></tr>
  <tr><td>볼트액션 저격총</td><td>AWM 10발</td><td>4,500원</td></tr>
  <tr><td>가스건 권총</td><td>글록, 콜트 계열 등 20발</td><td>3,500원</td></tr>
  <tr><td>표적지</td><td>기념으로 가져가는 종이 표적</td><td>500원</td></tr>
</table></div>
<div class="box warn"><span class="t">부스에서 지키는 것</span>
<ul><li>보안경을 쓰고 쏴요.</li><li>사로 안으로 들어가거나 사람에게 총구를 겨누지 않아요.</li><li>장전과 사격은 부원 안내에 따라요. 완자동(연사)은 쓰지 않고 한 발씩 쏴요.</li><li>정해진 탄을 다 쓰거나 문제가 생기면 바로 부원을 불러요.</li><li>표적지를 바꾸는 동안에는 쏘지 않아요. 권총 슬라이드에는 손을 대지 않아요.</li></ul></div>

<h2 id="y2025">2025년</h2>
<ul class="tl">
  <li class="k"><time>1월 18일</time>건국대학교 주최 곤지암 게임</li>
  <li><time>4월 5일</time>NTF팀 주최 곤지암 게임</li>
  <li><time>4월 6일</time>사당 뱅브로스 사격장 모임</li>
  <li><time>5월 1일</time>공식 노션 개설</li>
  <li><time>5월 7일 ~ 16일</time>1주년 「총짤 이벤트」</li>
  <li class="k"><time>5월 14일 ~ 16일</time>세종대 축제 부스</li>
  <li><time>10월</time>사당 뱅브로스 사격장 모임</li>
</ul>
<figure><img src="/img/p/fest25-gear.jpg" alt="2025 축제 부스 전시 장비" loading="lazy"><figcaption>2025년 축제 부스에 전시한 장비</figcaption></figure>
<figure><img src="/img/game-group-2501.jpg" alt="곤지암 연합 게임 단체 사진" loading="lazy"><figcaption>2025년 1월, 건국대 에어소프트 동아리 K.A.C 주관 곤지암 연합 게임</figcaption></figure>

<h2 id="y2024">2024년 · 창립</h2>
<ul class="tl">
  <li class="k"><time>5월 7일</time>세에모 창립</li>
  <li><time>5월 11일</time>첫 활동</li>
  <li><time>6월 29일</time>사당 뱅브로스 사격장</li>
  <li><time>7월 20일</time>마스코트 선정</li>
  <li class="k"><time>7월 28일</time>가천대 · 세종대 연합 게임</li>
  <li><time>8월 29일</time>사당역 뱅브로스 사격장</li>
  <li><time>9월 28일</time>DX KOREA 방문</li>
  <li><time>10월 4일</time>KADEX 참석</li>
  <li><time>11월 26일</time>「세에모 에솦타임」 이벤트</li>
  <li><time>12월 27일</time>택티컬 모임</li>
</ul>
<p class="muted">더 많은 사진과 영상은 <a href="''' + INSTA + '''" target="_blank" rel="noopener">인스타그램</a>에 올라와요.</p>
'''
p, n = neighbors('activity')
page('activity', '활동', 'ACTIVITY', '이런 활동을 해 왔어요', '2024년 5월 창립부터 지금까지의 기록이에요.', activity, p, n)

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
  var n=document.getElementById('livenote');n.hidden=false;n.textContent='아래 목록은 운영진 장비 시트에서 자동으로 불러와요 (2시간마다 반영).';
}).catch(function(){});
})();
</script>
'''
gear = toc([('how', '빌리는 방법'), ('rifle', '소총 6정'), ('pistol', '권총 5정'), ('power', '배터리·충전기'), ('protect', '보호구·군장'), ('etc', '조준경·기타'), ('plan', '앞으로 살 것'), ('need', '게임 1인 준비물'), ('rule', '대여 규칙')]) + '''
<figure><img src="/img/lineup.jpg" alt="세에모 장비" style="max-height:520px;object-fit:cover"></figure>
<p class="muted" id="livenote" hidden></p>
<p class="lead">회비와 운영진·부원의 기증으로 마련한 장비예요. 세에모 부원이라면 사격장과 게임장에서 <strong>무료</strong>로 빌릴 수 있어요.</p>

<h2 id="how">빌리는 방법</h2>
<ol class="steps">
  <li><strong>일정 공지를 확인해요.</strong> 게임이나 사격 모임이 공지방에 올라오면 운영진이 공용 장비 수요 조사를 해요.</li>
  <li><strong>필요한 것을 알려 줘요.</strong> 아래 양식대로 내가 가진 것은 O, 없는 것은 X로 답해요.</li>
  <li><strong>현장에서 받아요.</strong> 운영진이 장비를 챙겨 오고, 쓰는 법을 알려 드려요.</li>
  <li><strong>끝나면 돌려줘요.</strong> 깨끗하고 작동하는 상태로 반납해요.</li>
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
<p class="muted">전동건은 배터리로, 가스건은 탄창에 넣는 가스로 쏴요. 차이는 <a href="/start/#types">입문 가이드</a>에 정리해 두었어요.</p>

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
<div class="box warn"><span class="t">리포 배터리 주의</span>과충전하지 말고 내열 용기(리포백)에 넣어 충전해요. 배터리가 부풀었다면 바로 쓰지 말고 운영진에게 알려 폐기해요.</div>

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
  <tr><td>비비로더</td><td>3개</td><td>탄창에 비비탄을 빠르게 넣는 도구</td></tr>
  <tr><td>0.2g 비비탄 · 12kg 가스</td><td>모임 때 준비</td><td>현장에서 나눠 쓰는 소모품</td></tr>
  <tr><td>VFC AR 노즐 스프링</td><td>7개</td><td>예비 부품</td></tr>
</table></div>

<h2 id="plan">앞으로 살 것</h2>
<ul>
  <li>체스트 리그 1개</li>
  <li>홀스터, 권총 파우치, 덤프 파우치가 달린 벨트 세트 2~3개</li>
  <li>G36·AR용 전동건 추가 탄창</li>
</ul>
<p class="muted">쓰지 않는 장비를 기증해 공용 장비를 늘릴 수도 있어요. 메인 소총처럼 꼭 필요한 장비는 회비로 사요.</p>

<h2 id="need">게임 1인 준비물</h2>
<p>서바이벌 게임에 한 사람이 뛰려면 아래가 필요해요. 없는 것은 공용 장비로 채워요.</p>
<div class="cards">
  <div class="card"><span class="k">필수</span><h4>총과 탄</h4><p>소총, 탄창, 가스 또는 배터리, 0.2g 비비탄, 비비로더, 건 캐리어</p></div>
  <div class="card"><span class="k">필수</span><h4>보호구</h4><p>보안경, 장갑, 안면 마스크, 모자</p></div>
  <div class="card"><span class="k">선택</span><h4>있으면 좋아요</h4><p>권총, 홀스터, 벨트, 플레이트 캐리어나 체스트 리그, 광학 조준경, 배터리 충전기</p></div>
  <div class="card"><span class="k">선택</span><h4>몸 챙기기</h4><p>선크림, 팔토시, 전투화, 컴뱃 셔츠, 무릎·팔꿈치 보호대, 얼음물, 수건, 에너지바, 바라클라바</p></div>
</div>

<h2 id="rule">대여 규칙</h2>
<ul>
  <li>빌리는 기간은 <strong>최대 2일</strong>이에요. 운영진 재량으로 바뀔 수 있어요.</li>
  <li>공용 장비는 늘 깨끗하고 작동하는 상태로 유지해요. 빌린 사람은 <strong>원래 상태로 돌려줄 의무</strong>가 있어요.</li>
  <li>쓰다가 망가지면, 소모임 안에서 고칠 수 있으면 <strong>부품값 + 택배비 + 추가 수리비</strong>를, 고칠 수 없으면 <strong>부품값 + 택배비 + 공임비</strong>를 변상해요.</li>
</ul>

''' + GEAR_JS + ''''''
p, n = neighbors('gear')
page('gear', '공용 장비', 'SHARED GEAR', '총이 없어도 괜찮아요', '세에모 부원이라면 누구나 무료로 빌릴 수 있는 공용 장비 목록이에요.', gear, p, n)

# ---------------------------------------------------------------- 입문 가이드
start = toc([('what', '에어소프트란'), ('types', '작동 방식 4가지'), ('choose', '갖고 싶은 총 찾기'), ('buy', '구하는 방법'), ('kit', '처음 챙길 것'), ('care', '쓰고 나서')]) + '''
<h2 id="what">에어소프트란</h2>
<p>어릴 때 바닥에 굴러다니던 하얀 비비탄, 기억나나요? 에어소프트건은 그 <strong>성인용 버전</strong>이에요. 압축 공기나 액화 가스가 팽창하는 힘으로 6mm 플라스틱 비비탄을 날리는, 총 모양의 키덜트 취미 용품이에요.</p>
<p>세에모에서는 이걸로 사격장에서 표적을 쏘고(<a href="/shooting/">사격</a>), 팀을 나눠 모의 교전을 해요(<a href="/game/">서바이벌 게임</a>).</p>

<h2 id="types">작동 방식 4가지</h2>
<div class="tblwrap"><table class="tbl">
  <tr><th>방식</th><th>원리</th><th>장점</th><th>단점</th></tr>
  <tr><td>에어코킹</td><td>손으로 피스톤을 당겼다 놓아 공기를 압축해요. 문방구 딱총의 성인판</td><td>구조가 단순하고, 부품이 좋으면 오래 써요. 볼트액션 저격총에 많아요</td><td>한 발마다 손으로 장전해요</td></tr>
  <tr><td>전동 (AEG)</td><td>배터리로 모터를 돌려 피스톤을 당기고, 방아쇠를 당기면 발사돼요</td><td>날씨 영향이 적고 약한 비에도 돌아가요. 브랜드끼리 부품 규격이 비슷해요</td><td>정비가 조금 복잡하고, 배터리·충전기 초기 비용이 들어요</td></tr>
  <tr><td>가스 (GBB)</td><td>탄창 속 압축 가스가 팽창하며 비비탄을 밀고, 노리쇠나 슬라이드도 움직여요</td><td>실총 같은 반동과 분해·결합. 실총 외장 부품이 맞는 경우도 많아요</td><td>추우면 성능이 떨어지고, 연사하면 탄창이 차가워져요. 부품 마모가 빠르고 회사마다 부품이 달라요</td></tr>
  <tr><td>HPA</td><td>외부 고압 공기통의 공기로 쏴요</td><td>–</td><td>고압이라 더 조심해야 해요</td></tr>
</table></div>
<div class="cards">
  <div class="card"><span class="k">전동의 한 갈래</span><h4>EBB (Electric BlowBack)</h4><p>전동건인데 반동이 있거나 노리쇠가 움직여요. 대신 구조가 복잡하고 부품 수명이 짧을 수 있어요.</p></div>
  <div class="card"><span class="k">가스의 한 갈래</span><h4>NBB (Non BlowBack)</h4><p>가스건인데 노리쇠·슬라이드가 움직이지 않아요. 반동은 줄지만 아주 조용해서 좋아하는 사람도 있어요.</p></div>
</div>

<h2 id="choose">갖고 싶은 총 찾기</h2>
<p>영화나 게임에서 본 총이 갖고 싶어졌다면, 먼저 그 총이 실제로 무엇인지 알아봐요.</p>
<ol class="steps">
  <li><strong>실총 이름을 찾아요.</strong> 게임 속 이름과 실총 이름이 다를 때가 많아요. 예를 들어 배틀그라운드의 「M416」은 실총 <strong>HK416</strong>이에요. 「게임 이름 + 총 이름」으로 검색해서 나무위키에서 원래 모델을 확인해요.</li>
  <li><strong>「실총 이름 + airsoft」로 검색해요.</strong> 예: <em>hk416 airsoft</em>. 그 총을 본뜬 에어소프트 모델이 나와요.</li>
  <li><strong>작동 방식을 고르고 브랜드를 비교해요.</strong> 같은 총도 전동·가스 등 방식이 여러 가지이고, 브랜드도 많아요(VFC, WE, 마루이 등). 내 용도와 예산, 그리고 커뮤니티의 사용 후기를 보고 골라요.</li>
</ol>
<div class="box tip"><span class="t">잘 모르겠으면</span>단톡방에 물어보세요. 오래 해 온 부원들이 모델과 브랜드를 같이 골라 드려요. 공용 장비로 여러 총을 먼저 써 보고 고르는 것도 좋아요.</div>

<h2 id="buy">구하는 방법</h2>
<h3>해외 직구를 많이 해요</h3>
<p>국내 매장은 빨리 받고 만져 볼 수 있지만, 해외 판매가보다 1.3~1.5배 이상 비싼 경우가 많고, 무상 A/S가 잘 안 되는 취미라 부원들은 보통 직구를 해요. 홍콩·대만·일본의 일부 매장(KIC Airsoft, WGC Shop, ORGA 등)은 한국 배송을 지원해요.</p>
<ol class="steps">
  <li>페이팔 계정을 준비해요.</li>
  <li>원하는 물건을 찾아 장바구니에 담아요.</li>
  <li>주소와 이름 등 배송 정보를 영문으로 적어요.</li>
  <li>한국 배송 옵션 중 <strong>부품별 분할 배송</strong>을 골라요.</li>
  <li>페이팔로 결제해요. 관세는 내야 해요.</li>
</ol>
<div class="box note"><span class="t">왜 나눠서 받나요?</span>완성품으로 들여오면 총포화약안전기술협회 검사(비용 5만 5천 원 안팎)를 받아야 하고, 검사 중 흠집이나 고장이 나도 보상이 거의 없어요. 부품은 검사 대상이 아니어서 나눠 받는 방식이 자리 잡았어요. 들여온 뒤에는 칼라파트 등 국내 기준에 맞게 써야 해요.</div>
<h3>중고는 처음엔 추천하지 않아요</h3>
<div class="tblwrap"><table class="tbl">
  <tr><th>어디서</th><th>특징</th></tr>
  <tr><td>국내 중고장터</td><td>당근, 중고나라, 네이버 카페. 사기 위험이 있고 가격이 조금 높아요</td></tr>
  <tr><td>매장 공식 중고장터</td><td>희귀 매물이 나와요. 가입이 필요해요</td></tr>
  <tr><td>인터넷 커뮤니티</td><td>매물과 거래 예절은 괜찮은 편이지만, 활동 이력이 없으면 안 팔아 주기도 해요</td></tr>
  <tr><td>오픈채팅방</td><td>바로 이용할 수 있어요</td></tr>
</table></div>
<p>입문 단계에서는 남이 쓰던 총에 무슨 부품이 들어갔는지, 상태가 어떤지 구별하기 어려워요. 처음에는 공용 장비로 충분히 써 보고, 살 때는 부원에게 물어본 뒤 사는 것을 권해요.</p>

<h2 id="kit">처음 챙길 것</h2>
<div class="cards">
  <div class="card"><span class="k">소모품</span><h4>비비탄 · 가스</h4><p>비비탄은 0.2g, BLS급 이상(퍼펙트힛, 브릴리언트 추천). 가스는 12kg, 14kg짜리가 있어요. 파는 곳은 운영진이 알려 드려요.</p></div>
  <div class="card"><span class="k">준필수</span><h4>관리 도구</h4><p>비비로더. 가스건이면 건 오일, 전동건이면 B6 NEO 같은 리포 충전기와 리포백.</p></div>
  <div class="card"><span class="k">게임장 필수</span><h4>보호구</h4><p>보안경, 철망 마스크, 장갑(다이소 것도 OK), 모자, 맞아도 덜 아픈 두꺼운 옷(후드티 등), 여분 탄창 1~3개.</p></div>
  <div class="card"><span class="k">게임장 준필수</span><h4>수납</h4><p>전술 벨트, 탄창 파우치, 권총 홀스터.</p></div>
</div>

<h2 id="care">쓰고 나서</h2>
<ul>
  <li>광학 장비(레드도트 등) 전원을 꺼요.</li>
  <li>약실에 남은 비비탄을 비워요. 공탄 상태에서 노리쇠를 앞으로 보내요.</li>
  <li>가스 탄창은 가스를 <strong>조금 채워서</strong> 보관해요.</li>
  <li>가스 탄창은 가스를 넣은 채로 데우지 않아요.</li>
  <li>집에서 너무 많이 쏘지 않아요. 가스건은 건 오일로 가끔 닦아 줘요.</li>
</ul>
'''
p, n = neighbors('start')
page('start', '입문 가이드', 'GETTING STARTED', '에어소프트, 처음이라면', '작동 방식부터 내 총 고르기, 구하는 방법까지 정리했어요.', start, p, n)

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
<g fill="#d9661a"><circle cx="74" cy="38" r="5"/><circle cx="77" cy="60" r="5"/><circle cx="73" cy="84" r="5"/><circle cx="76" cy="104" r="5"/><circle cx="75" cy="124" r="5"/></g><text x="75" y="168" font-weight="800">세로로 퍼짐</text><text x="75" y="186" fill="#5b604c">호흡 때문이에요</text></g>
<g transform="translate(185,0)"><circle cx="75" cy="80" r="62" fill="#fffdf7" stroke="#ddd2b4"/><circle cx="75" cy="80" r="40" fill="none" stroke="#ddd2b4"/><circle cx="75" cy="80" r="18" fill="none" stroke="#ddd2b4"/>
<g fill="#d9661a"><circle cx="30" cy="80" r="5"/><circle cx="52" cy="78" r="5"/><circle cx="76" cy="82" r="5"/><circle cx="98" cy="79" r="5"/><circle cx="120" cy="81" r="5"/></g><text x="75" y="168" font-weight="800">가로로 퍼짐</text><text x="75" y="186" fill="#5b604c">방아쇠를 세게 당겨요</text></g>
<g transform="translate(360,0)"><circle cx="75" cy="80" r="62" fill="#fffdf7" stroke="#ddd2b4"/><circle cx="75" cy="80" r="40" fill="none" stroke="#ddd2b4"/><circle cx="75" cy="80" r="18" fill="none" stroke="#ddd2b4"/>
<g fill="#d9661a"><circle cx="40" cy="50" r="5"/><circle cx="110" cy="62" r="5"/><circle cx="60" cy="118" r="5"/><circle cx="98" cy="108" r="5"/><circle cx="78" cy="40" r="5"/></g><text x="75" y="168" font-weight="800">전체로 퍼짐</text><text x="75" y="186" fill="#5b604c">조준이 흔들려요</text></g>
</g></svg>'''
shooting = toc([('range', '사격장은 이렇게 생겼어요'), ('cost', '준비물과 비용'), ('safety', '사격 안전수칙'), ('pistol', '권총 쏘는 법'), ('rifle', '소총 쏘는 법'), ('jam', '총이 안 나가요'), ('miss', '이상하게 안 맞아요')]) + '''
<h2 id="range">사격장은 이렇게 생겼어요</h2>
<p>세에모는 주로 서울의 비비탄 사격장(사당역, 도림천역 인근 등)에서 모여요. 에어소프트 사격장은 크게 두 가지예요.</p>
<div class="cards">
  <div class="card"><span class="k">TYPE 1</span><h4>사로 대여형</h4><p>칸막이가 있는 사로를 시간 단위로 빌려 개인 총으로 쏴요. 처음 오는 사람도 편해요.</p></div>
  <div class="card"><span class="k">TYPE 2</span><h4>오픈 레인지형</h4><p>넓은 공간을 움직이면서 쏴요. 이동 사격, 엄폐 사격을 연습할 수 있어요.</p></div>
</div>
<figure><img src="/img/range-open.jpg" alt="오픈 레인지형 사격장"><figcaption>오픈 레인지형 사격장</figcaption></figure>
<p>표적은 종이 표적, 철제 표적, <strong>전자 표적</strong>이 있어요. 전자 표적은 불이 켜진 표적을 맞히는 방식이라 반응 속도를 서로 겨루거나 집탄을 확인할 수 있어요.</p>
<figure><img src="/img/e-target.jpg" alt="전자 표적" style="max-height:560px;object-fit:cover"><figcaption>붉게 빛나는 것이 전자 표적이에요.</figcaption></figure>

<figure><img src="/img/p/bang-table.jpg" alt="사로에 놓인 총" loading="lazy"><figcaption>사로 대여형 사격장. 모임 때 가져온 총을 사로 테이블에 펼쳐 놓고 돌아가며 쏴요.</figcaption></figure>
<h2 id="cost">준비물과 비용</h2>
<ul>
  <li><strong>사로·룸 대여료</strong>: 보통 1인 1시간 1만 원 안팎이에요. 머문 시간만큼 각자 내요.</li>
  <li><strong>총, 비비탄, 가스</strong>: 없으면 <a href="/gear/">공용 장비</a>를 빌려요. 총이 있는 부원과 함께 가면 대여료만 챙기면 돼요.</li>
  <li><strong>보안경</strong>: 필수예요. 없으면 공용 장비로 빌려요.</li>
</ul>

<h2 id="safety">사격 안전수칙</h2>
<div class="box warn"><span class="t">모든 사람</span>
<ul>
  <li><strong>쏘지 않을 때는 손가락을 방아쇠울 밖에</strong> 둬요.</li>
  <li><strong>총구 방향</strong>을 늘 신경 써요. 사람에게 겨누지 않고, 총구를 들여다보지 않아요.</li>
  <li><strong>모든 총은 장전되어 있다</strong>고 생각해요.</li>
  <li><strong>표적과 그 뒤</strong>에 깨질 물건이 없는지 확인하고 쏴요.</li>
  <li>사격 전 <strong>보안경</strong>을 써요. 철망 고글은 안 돼요.</li>
  <li>실내 사격장에서는 0.2g보다 무거운 비비탄(중량탄)을 쓰지 않아요.</li>
</ul></div>
<div class="box"><span class="t">사로에서</span>
<ul>
  <li>사로 안으로 들어가지 않아요. 표적지를 바꾸는 동안에는 아무도 쏘지 않아요.</li>
  <li>장전과 사격은 운영진 안내에 따라요.</li>
  <li>정해진 탄을 다 쓰거나 문제가 생기면 바로 운영진을 불러요.</li>
</ul></div>
<div class="box"><span class="t">장비를 다루는 부원</span>
<ul>
  <li>(전동) 리포 배터리는 과충전하지 말고 내열 용기에 넣어 충전해요. 부풀면 바로 폐기해요.</li>
  <li>(가스) 가스를 넣은 탄창은 데우지 않아요. 쓰다가 너무 차가워지면 가스를 빼고 데워요.</li>
  <li>총을 옮길 때는 케이스에 넣어요. 칼라파트(주황, 파랑, 빨강 등)는 필수예요.</li>
</ul></div>

<h2 id="pistol">권총 쏘는 법</h2>
<p class="muted">오른손잡이, 오른눈 기준이에요.</p>
<h3>잡기</h3>
<ul>
  <li>오른손으로 손잡이를 쥐고, 왼손으로 오른손을 감싸요. 큰 틀에서는 다들 비슷하게 잡아요.</li>
  <li>추천하는 방법: 왼손으로 오른손 세 손가락을 덮고, 왼손 엄지를 슬라이드 아래에 둔 뒤, 오른손 엄지를 왼손 엄지 위에 얹어요. 두 엄지가 앞을 향하게 돼요.</li>
  <li><strong>슬라이드 위에 손이나 엄지를 올리지 않아요.</strong> 쏠 때 슬라이드가 뒤로 움직여 손을 다쳐요.</li>
  <li>눈과 권총 사이는 <strong>주먹 서너 개</strong> 정도 띄워요. 너무 가까우면 움직이는 슬라이드에 얼굴을 맞아요.</li>
</ul>
<figure><img src="/img/p/bang-pistol.jpg" alt="권총 사격" loading="lazy" style="max-height:560px;object-fit:cover"><figcaption>두 팔을 뻗어 권총을 쏘는 모습</figcaption></figure>
<h3>조준</h3>
<ul>
  <li>눈 – 가늠자(뒤쪽 가늠) – 가늠쇠(앞쪽 가늠) – 표적이 한 줄이 되게 맞춰요.</li>
  <li><strong>가늠쇠는 선명하게, 표적은 흐리게</strong> 봐요. 아주 가까우면 상관없지만, 10m쯤에서 표적에 초점을 맞추면 탄이 위로 뜨기 쉬워요.</li>
</ul>
''' + SIGHT + '''
<h3>호흡과 방아쇠</h3>
<ul>
  <li>숨을 쉴 때마다 조준점이 위아래로 흔들려요. 숨을 내쉬고 잠깐 멈춘 상태에서 쏴요.</li>
  <li>천천히 쏠 때는 검지 끝마디, 빠르게 쏠 때는 둘째 마디로 방아쇠를 당기면 편해요.</li>
  <li>어떤 권총은 첫 발만 방아쇠가 무거워요. 이때 손을 느슨하게 쥐면 첫 발이 왼쪽으로 튀어요.</li>
</ul>

<h2 id="rifle">소총 쏘는 법</h2>
<p class="muted">오른손잡이, 오른눈 기준이에요.</p>
<h3>잡기</h3>
<ul>
  <li>오른손으로 손잡이(그립)를 잡아요.</li>
  <li>왼손으로 총열 덮개(핸드가드)를 잡아요. 감아쥐든, 아래에 얹든, 탄창을 잡든 편한 대로 해요.</li>
  <li>개머리판을 어깨 안쪽에 밀착하거나 살짝 걸쳐 총을 고정해요.</li>
  <li>뺨은 개머리판에 붙여도 되고, 고개를 들어 쏴도(헤드업) 돼요.</li>
</ul>
<figure><img src="/img/p/ot2-shoot.jpg" alt="소총 사격" loading="lazy"><figcaption>거치대에 소총을 얹고 조준경으로 쏘는 모습 (2학기 OT)</figcaption></figure>
<h3>조준 · 호흡 · 방아쇠</h3>
<ul>
  <li>눈 – 가늠자 – 가늠쇠 – 표적을 한 줄로 맞춰요. 레드도트라면 점을 표적에 올려요.</li>
  <li>권총과 마찬가지로 숨을 멈추고 쏘고, 방아쇠는 걸리는 지점까지 부드럽게 당겨요.</li>
</ul>
<p>표적지를 보면 무엇이 문제인지 알 수 있어요.</p>
''' + GROUPS + '''
<div class="box warn"><span class="t">소총 주의</span>SCAR 같은 일부 총은 쏠 때 <strong>장전 손잡이가 앞뒤로 움직여요.</strong> 손이 닿아 있으면 맞아서 아파요.</div>

<h2 id="jam">총이 안 나가요</h2>
<ol class="steps">
  <li><strong>탄을 다 썼는지</strong> 봐요. 다 쓰면 노리쇠나 슬라이드가 뒤로 젖혀진 채 멈추거나, AK는 해머가 내려오지 않아요.</li>
  <li><strong>가스를 확인해요.</strong> 탄창을 빼서 금색 밸브를 눌러 봐요. 쉽게 쑥 들어가면 가스가 없는 거예요.</li>
  <li><strong>그래도 안 되면 고장</strong>이에요. 직접 분해하지 말고 운영진을 불러요.</li>
</ol>

<h2 id="miss">이상하게 안 맞아요</h2>
<h3>영점 문제</h3>
<p>눈으로 보는 조준선과 비비탄이 날아가 떨어지는 지점이 만나는 곳을 영점이라고 해요. 사람마다 체형이 다르고, 총마다 제조 오차와 마모가 있어서, 남이 맞춰 둔 영점이 나에게는 안 맞을 수 있어요.</p>
<h3>홉업 때문이에요</h3>
<p>에어소프트건은 실총의 강선 대신 <strong>홉업</strong>이라는 고무 부품으로 비비탄에 역회전을 걸어 멀리 띄워 보내요. 고무가 정확한 자리를 누르지 못하면 탄이 왼쪽이나 오른쪽으로 휘기도 해요.</p>
<div class="box tip"><span class="t">이럴 땐 오조준</span>탄이 맞는 위치를 보고 반대쪽으로 조금 옮겨 겨눠요. 예를 들어 탄이 조준점보다 왼쪽 위에 맞으면, 조준점을 오른쪽 아래로 살짝 옮겨 쏴요.</div>
'''
p, n = neighbors('shooting')
page('shooting', '사격', 'SHOOTING', '사격장에서 쏘는 법', '사격장 이용, 안전수칙, 권총·소총 기본 자세를 정리했어요.', shooting, p, n)

# ---------------------------------------------------------------- 게임
game = toc([('what', '서바이벌 게임이란'), ('how', '세에모의 게임'), ('before', '게임 전에'), ('during', '게임 중 규칙'), ('kit', '준비물'), ('hurt', '아프지 않나요?')]) + '''
<figure><img src="/img/game-cqb.jpg" alt="실내 구역 게임"></figure>
<h2 id="what">서바이벌 게임이란</h2>
<p>에어소프트 게임은 6mm 플라스틱 비비탄을 쏘는 <strong>모형 총</strong>으로 팀을 나눠 모의 교전을 하는 레저 스포츠예요.</p>
<p>보통 <strong>한 발만 맞아도 전사</strong>예요. 그 라운드에서 빠지거나, 정해진 부활 지점까지 갔다 와야 해요. 깃발 점령, 상대 팀 전멸 같은 목표를 정해 두고 필드를 뛰어다니며 겨뤄요.</p>

<h2 id="how">세에모의 게임</h2>
<ul>
  <li>지금은 <strong>다른 대학 에어소프트 동아리·소모임과 함께</strong> 게임을 해요. 건국대, 가천대 등과 함께했고, 여주 대학 연합전에도 나가요.</li>
  <li>장소는 수도권 게임 필드예요(경기도 곤지암, 양주, 여주 등).</li>
  <li>앞으로 대규모 오픈 게임이나 다른 팀의 주말 오픈 게임에도 나갈 계획이에요.</li>
  <li>비비탄은 <strong>0.2g</strong>을 써요.</li>
</ul>
<figure><img src="/img/game-group-2501.jpg" alt="연합 게임 단체 사진"><figcaption>건국대 에어소프트 동아리 K.A.C 주관 게임 (2025년 1월)</figcaption></figure>

''' + gal([('yeoju5-run','야외 필드','여주 플레이그라운드'),('norimaru10-kneel','실내 필드','노리마루'),('yeoju11','팀 진입','여주 대학 연합전')],'tall') + '''
<h2 id="before">게임 전에</h2>
<ol class="steps">
  <li><strong>규정을 익혀요.</strong> 다른 학교와 할 때는 호스트 학교와 필드의 탄종과 게임 규칙을 따라요. 시작 전에 꼭 숙지해요.</li>
  <li><strong>장비를 확인받아요.</strong> 필드 규정에 맞지 않는 총은 그날 쓸 수 없어요.</li>
  <li><strong>보호구를 써요.</strong> 보안경은 필수, 장갑·모자·안면 마스크도 강력히 권해요.</li>
  <li><strong>몸을 풀어요.</strong> 위험한 곳을 미리 살피고, 최소한 손목·발목은 돌리고 시작해요.</li>
  <li><strong>모르면 물어봐요.</strong> 궁금한 점은 운영진이나 호스트에게 시작 전에 물어봐요.</li>
</ol>
<div class="box warn"><span class="t">금지</span>사회적으로 논란이 될 복장(북한군, 구 일본군, 나치 등)은 입지 않아요.</div>

<h2 id="during">게임 중 규칙</h2>
<div class="cards">
  <div class="card"><span class="k">HIT</span><h4>맞으면 「전사!」</h4><p>손을 들고 「전사」라고 크게 외친 뒤 퇴장 구역으로 가요.</p></div>
  <div class="card"><span class="k">NO ZOMBIE</span><h4>좀비 금지</h4><p>맞은 걸 알면서도 계속 뛰는 「좀비」 행위는 엄격히 금지예요.</p></div>
  <div class="card"><span class="k">RESPECT</span><h4>확인 사살 금지</h4><p>이미 전사한 사람에게 일부러 여러 발 쏘면 퇴장될 수 있어요.</p></div>
  <div class="card"><span class="k">GRENADE</span><h4>수류탄 판정</h4><p>호스트의 규정을 따라요.</p></div>
</div>
<p>모든 게임은 상대를 존중하면서 해요.</p>

<h2 id="kit">준비물</h2>
<div class="cards">
  <div class="card"><span class="k">꼭</span><h4>장비</h4><p>주무장(소총), 탄창 2개 이상, 0.2g 비비탄, 비비로더, 배터리 또는 가스, 건 캐리어</p></div>
  <div class="card"><span class="k">꼭</span><h4>보호구</h4><p>보안경 + 철망 마스크, 모자(캡모자·등산모), 장갑, 편한 운동화·등산화</p></div>
  <div class="card"><span class="k">있으면 좋아요</span><h4>군장</h4><p>부무장(권총), 바라클라바, 전술 벨트, 플레이트 캐리어, 헬멧, 팔토시, 무릎·팔꿈치 보호대</p></div>
  <div class="card"><span class="k">개인 취향</span><h4>컨디션</h4><p>선크림, 얼음물, 보조배터리, 여벌 옷, 수건, 휴대용 선풍기</p></div>
</div>
<div class="box tip"><span class="t">처음이라면 이 정도면 충분해요</span>집에 있는 모자, 장갑(다이소 1,000원짜리도 OK), 셔츠나 집업·바람막이, 청바지. 총과 보호구는 <a href="/gear/">공용 장비</a>로 빌려요.</div>

<h2 id="hurt">아프지 않나요?</h2>
<p>눈을 뺀 곳에 0.2g 비비탄을 맞으면 보통 <strong>따끔한 정도</strong>예요. 두꺼운 옷을 입으면 훨씬 덜해요.</p>
<p>눈은 실명까지 갈 수 있지만, <strong>보안경을 쓰면 막을 수 있는 위험</strong>이에요. 그래서 세에모는 보안경 착용과 0.2g 비비탄 사용을 의무로 하고 있어요.</p>
'''
p, n = neighbors('game')
page('game', '서바이벌 게임', 'SURVIVAL GAME', '서바이벌 게임', '팀을 나눠 비비탄으로 겨루는 모의 교전이에요. 규칙과 준비물을 정리했어요.', game, p, n)

# ---------------------------------------------------------------- 회칙
rules = toc([('safety', '기본 안전수칙'), ('basic', '에어소프트 기본'), ('club', '활동'), ('gear', '공용 장비'), ('detail', '세부 기준'), ('game', '서바이벌 게임')]) + '''
<p class="lead">안전수칙과 규정을 지키며 즐겨 주세요. 2026년 1학기에 개정한 회칙이에요.</p>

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
<p class="muted">장비 목록은 <a href="/gear/">공용 장비</a> 페이지에 있어요.</p>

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
page('rules', '회칙', 'RULES', '세에모 회칙', '모든 부원이 지키는 안전수칙과 규정이에요. (2026년 1학기 개정)', rules, p, n)

# ---------------------------------------------------------------- 가입·FAQ
join = toc([('who', '누가 가입할 수 있나'), ('how', '가입 절차'), ('fee', '비용'), ('after', '가입하면'), ('faq', '자주 묻는 질문')]) + f'''
<h2 id="who">누가 가입할 수 있나</h2>
<p class="lead">에어소프트, 사격, 밀리터리에 관심 있는 세종대 학우라면 누구나 환영해요. 아예 처음이거나 아무것도 몰라도 괜찮아요.</p>
<ul>
  <li>재학생, 휴학생, 대학원생, 졸업생 등 세종대 관련자라면 누구나</li>
  <li>군 복무 여부, 출신 군종 상관없음</li>
  <li>장비가 없어도 괜찮아요. <a href="/gear/">공용 장비</a>를 무료로 빌려 드려요.</li>
</ul>

<h2 id="how">가입 절차</h2>
<ol class="steps">
  <li><strong>입부 신청서를 써요.</strong> 신입 부원 모집은 학기 초에 열려요.</li>
  <li><strong>카카오톡으로 연락해요.</strong> 신청서 끝에 안내된 대로 연락하면 소모임장과 짧은 비대면 상담을 해요. 체력, 예산, 어떤 활동을 좋아하는지 정도를 이야기해요.</li>
  <li><strong>단톡방에 들어와요.</strong> 공지방과 잡담방에 초대돼요. 공지방은 알림을 켜 두세요.</li>
  <li><strong>가입비를 내요.</strong> 안내받은 모임통장으로 5,000원을 입금해요(입금자명은 본인 이름).</li>
</ol>
<p><a class="btn p" href="{FORM}" target="_blank" rel="noopener">입부 신청서 열기</a><a class="btn s" href="{INSTA}" target="_blank" rel="noopener">인스타그램으로 문의</a></p>
<p class="muted">신청서는 모집 기간에만 열려 있어요. 기간이 아니면 인스타그램 DM으로 물어봐 주세요.</p>

<h2 id="fee">비용</h2>
<div class="tblwrap"><table class="tbl">
  <tr><th>항목</th><th>금액</th><th>설명</th></tr>
  <tr><td>가입비</td><td>5,000원</td><td>가입할 때 한 번. 공용 장비 마련·유지와 모임 운영에 써요.</td></tr>
  <tr><td>모임 비용</td><td>N분의 1</td><td>사격장 사로비, 게임비 등은 참가한 사람끼리 똑같이 나눠요.</td></tr>
  <tr><td>공용 장비 대여</td><td>무료</td><td>부원이라면 누구나</td></tr>
</table></div>

<h2 id="after">가입하면</h2>
<ul>
  <li>공지방에 게임, 정기 모임, 번개 일정이 올라와요. 참석은 자유예요.</li>
  <li>번개를 열고 싶으면 운영진에게 개인 톡을 주세요. 공지방에 투표를 올리는 걸 도와드려요.</li>
  <li>운영진(총무, 운영부, 홍보부)은 언제든 지원할 수 있어요.</li>
  <li>처음 오는 날에는 <a href="/shooting/#safety">안전수칙</a>과 <a href="/rules/">회칙</a>을 꼭 읽고 와 주세요.</li>
</ul>

<h2 id="faq">자주 묻는 질문</h2>
<details><summary>세에모는 무엇을 하려고 만든 모임인가요?</summary><div class="a">사격이나 에어소프트를 좋아하는 학우들을 서로 이어 주고, 학교 안에서 같은 취미를 가진 사람끼리 즐길 수 있는 판을 만들려고 만들었어요.</div></details>
<details><summary>에어소프트가 뭔가요?</summary><div class="a">어릴 때 바닥에 굴러다니던 하얀 비비탄의 성인용 버전이에요. 압축 공기나 액화 가스의 팽창력으로 플라스틱 비비탄을 날리는, 총 모양의 키덜트 취미 용품이에요. 자세한 건 <a href="/start/">입문 가이드</a>를 보세요.</div></details>
<details><summary>얼마나 자주 모이나요?</summary><div class="a">시험 기간을 빼고 한 달에 한 번 이상 정기 모임을 해요. 부원이 여는 번개도 수시로 있어요.</div></details>
<details><summary>총이나 장비가 꼭 있어야 하나요?</summary><div class="a">없어도 돼요. 소총, 권총, 보안경, 군장까지 <a href="/gear/">공용 장비</a>로 무료로 빌려 드려요. 게임을 자주 하게 되면 부피와 편의 때문에 개인 장비를 갖추는 걸 추천해요.</div></details>
<details><summary>활동은 어디서 하나요?</summary><div class="a">주로 서울의 비비탄 사격장(사당역, 도림천역 인근 등)에서 하고, 다른 대학과 게임할 때는 수도권 게임 필드(곤지암, 양주, 여주 등)로 가요.</div></details>
<details><summary>맞으면 다치지 않나요?</summary><div class="a">사격장에서는 맞을 일이 거의 없고, 다치는 경우는 대부분 보안경을 안 쓰거나 부주의해서예요. 게임에서는 맞게 되는데, 눈을 뺀 곳에 0.2g 비비탄을 맞으면 보통 따끔한 정도예요. 눈은 보안경으로 막아요. 세에모는 보안경 착용과 0.2g 비비탄 사용을 의무로 하고 있어요.</div></details>
<details><summary>휴학하거나 졸업해도 활동할 수 있나요?</summary><div class="a">네. 소모임이라 계속 활동할 수 있어요. 졸업하면 명부 정리를 위해 운영진에게 알려 주세요.</div></details>
<p class="muted" style="margin-top:20px">다른 질문은 <a href="{INSTA}" target="_blank" rel="noopener">인스타그램 @sejong_airsoftgroup</a> DM으로 보내 주세요.</p>
'''
p, n = neighbors('join')
page('join', '가입·FAQ', 'JOIN US', '세에모에 가입하기', '가입 절차, 비용, 자주 묻는 질문이에요.', join, p, n)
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
main = head('세에모 SAG | 세종대학교 에어소프트 소모임', '세종대 에어소프트 소모임 세에모(SAG). 사격장, 서바이벌 게임, 축제 사격 부스. 공용 장비로 몸만 와도 시작할 수 있어요.', '').replace('</head>', MAIN_CSS + '</head>') + nav('') + f'''
<section class="hero"><div class="in">
  <div>
    <img class="logo" src="/img/logo.png" alt="세에모 로고">
    <h1>세종대에서<br><em>에어소프트</em> 하는 사람들</h1>
    <p>사격장에서 표적을 쏘고, 다른 대학과 서바이벌 게임을 해요. 총이 없어도, 처음이어도 괜찮아요.</p>
    <a class="btn p" href="/join/">가입 안내</a><a class="btn s" href="/start/" style="background:transparent;color:#efe8d3;border-color:#5a6146">처음이라면 →</a>
  </div>
  <div class="ph"><img src="/img/lineup.jpg" alt="세에모 공용 장비"><div class="badge">공용 장비 무료 대여</div></div>
</div></section>

<div class="facts"><div class="in">
  <div><b>2024.05</b><span>창립</span></div>
  <div><b>월 1회 이상</b><span>정기 모임</span></div>
  <div><b data-g="sum">소총 6 · 권총 5</b><span>공용 장비</span></div>
  <div><b>누구나</b><span>재학·휴학·졸업생 가입 가능</span></div>
</div></div>

<section class="sec">
  <div class="eb">WHAT WE DO</div>
  <h2>세에모에서 하는 것</h2>
  <p class="sd">실탄보다 훨씬 싸고 가까운 취미예요. 세 가지를 주로 해요.</p>
  <div class="tiles">
    <a class="tile" href="/shooting/" style="background-image:url(/img/p/bang-pistol.jpg)"><div><h3>사격장</h3><p>사당, 도림천, 역삼 사격장에서 종이·철제·전자 표적을 쏴요.</p><span>사격 기초 보기 →</span></div></a>
    <a class="tile" href="/game/" style="background-image:url(/img/p/yeoju5-run.jpg)"><div><h3>서바이벌 게임</h3><p>다른 대학 동아리와 곤지암, 여주 필드에서 팀 게임을 해요.</p><span>게임 규칙 보기 →</span></div></a>
    <a class="tile" href="/activity/#booth" style="background-image:url(/img/p/fest26-booth.jpg)"><div><h3>축제 사격 부스</h3><p>세종대 축제에서 「세에모 레인지」를 열어 학우들에게 사격 체험을 선물해요.</p><span>활동 기록 보기 →</span></div></a>
  </div>
</section>

<div class="band"><section class="sec"><div class="split">
  <div>
    <div class="eb">SHARED GEAR</div>
    <h2>몸만 와도 괜찮아요</h2>
    <p class="sd" style="margin-bottom:18px">회비와 부원들의 기증으로 모은 장비를 부원이라면 누구나 무료로 빌려요. 소총부터 보안경, 플레이트 캐리어까지 있어요.</p>
    <a class="btn d" href="/gear/">공용 장비 목록 보기</a>
  </div>
  <div class="nums">
    <div><b data-g="rifle">6정</b><span data-g="rifle-k">소총 · 전동 4, 가스 2</span></div>
    <div><b data-g="pistol">5정</b><span>권총 · 가스, CO2, HPA</span></div>
    <div><b data-g="goggle">8개</b><span>보안경</span></div>
    <div><b data-g="battery">12개</b><span>전동건 리포 배터리</span></div>
  </div>
{MAIN_JS}</div></section></div>

<section class="sec">
  <div class="eb">RECENT</div>
  <h2>최근 활동</h2>
  <p class="sd">2026년에는 이런 것들을 했어요.</p>
  <ul class="recent">
    <li><time>2026.05.09</time><b>여주 플레이그라운드 대학 연합전</b></li>
    <li><time>2026.05.20 – 22</time><b>세종대 축제 부스 「세에모 레인지」</b></li>
    <li><time>2026.07.04</time><b>노리마루 서바이벌 게임</b></li>
    <li><time>2026.11.14</time><b>여주 대학 연합전</b></li>
  </ul>
  <a class="more" href="/activity/">2024년부터의 기록 전체 보기 →</a>
</section>

<section class="safe"><div class="sec">
  <div class="eb">SAFETY FIRST</div>
  <h2>안전이 먼저예요</h2>
  <p class="sd">처음 오는 날 운영진이 직접 알려 드려요. 이 네 가지는 꼭 기억해 주세요.</p>
  <div class="rules4">
    <div><b>항상 장전되어 있다</b><p>모든 총에는 비비탄이 들어 있다고 생각해요.</p></div>
    <div><b>총구는 사람 밖으로</b><p>게임이 아니면 사람에게 겨누지 않아요.</p></div>
    <div><b>손가락은 방아쇠 밖</b><p>쏘지 않을 때는 방아쇠에서 손가락을 떼요.</p></div>
    <div><b>보안경은 필수</b><p>사격장, 게임장 어디서든 꼭 써요.</p></div>
  </div>
  <a class="more" href="/rules/" style="color:#ffb27a">회칙 전체 보기 →</a>
</div></section>

<section class="sec join">
  <div class="eb">JOIN US</div>
  <h2>함께할래요?</h2>
  <p class="sd">에어소프트, 사격, 밀리터리에 관심 있는 세종대 학우라면 누구나 환영해요. 재학·휴학·졸업생 모두 가능해요. 가입비는 한 번 5,000원이에요.</p>
  <a class="btn p" href="/join/">가입 절차 보기</a><a class="btn s" href="{INSTA}" target="_blank" rel="noopener">인스타그램</a>
</section>
''' + FOOT
open(f'{ROOT}/index.html', 'w').write(main)
print('main ok')
