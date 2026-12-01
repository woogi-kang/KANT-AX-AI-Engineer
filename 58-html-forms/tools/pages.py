"""Writes the HTML files the deck shows (tools/pages/<shot>/<file>), then demo.sh runs Prettier on them.

Every page is a whole document so Live Preview (or any server at 127.0.0.1:3000) can open it as is.
Usage: python3 tools/pages.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pages")


def doc(title, body):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<title>{title}</title>
</head>
<body>
{body}
</body>
</html>
"""


THANKS = doc("잘 받았어요", "<h1>잘 받았어요</h1>\n<p>보낸 값은 주소창에서 볼 수 있어요.</p>")
NAV = """<p>
<a href="index.html">홈</a> |
<a href="about.html">소개</a> |
<a href="index.html#contact">연락처</a> |
<a href="contact.html">메시지 보내기</a>
</p>"""

P = {}
P["why-about"] = {"about.html": doc("김하늘 소개", NAV.replace(' |\n<a href="contact.html">메시지 보내기</a>', "") + """
<h1>김하늘 소개</h1>
<p>AI 엔지니어를 꿈꾸는 김하늘이에요.</p>
<p>요즘은 HTML로 프로필 페이지를 만들고 있어요.</p>""")}
P["min"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<input type="text" name="nickname" />
<button>보내기</button>
</form>"""), "thanks.html": THANKS}
P["name"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p>별명 <input type="text" name="nickname" /></p>
<p>사는 곳 <input type="text" name="city" /></p>
<button>보내기</button>
</form>"""), "thanks.html": THANKS}
P["ph"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p>별명 <input type="text" name="nickname" placeholder="별명을 적어요" /></p>
<p>사는 곳 <input type="text" name="city" value="seoul" /></p>
<button>보내기</button>
</form>"""), "thanks.html": THANKS}
P["pw"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p>아이디 <input type="text" name="id" /></p>
<p>비밀번호 <input type="password" name="pw" /></p>
<button>보내기</button>
</form>"""), "thanks.html": THANKS}
P["email"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p>이메일 <input type="email" name="email" /></p>
<button>보내기</button>
</form>"""), "thanks.html": THANKS}
P["numdate"] = {"order.html": doc("카페 하루 주문", """<form action="thanks.html">
<p>수량 <input type="number" name="qty" min="1" max="10" value="1" /></p>
<p>찾으러 갈 날 <input type="date" name="day" /></p>
<button>주문하기</button>
</form>"""), "thanks.html": THANKS}
P["label"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p>
<label for="email">이메일</label>
<input type="email" id="email" name="email" />
</p>
<button>보내기</button>
</form>"""), "thanks.html": THANKS}
P["prettier"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p>
<label for="email">이메일</label>
<input type="email" id="email" name="email" placeholder="haneul@example.com" required />
</p>
<button>보내기</button>
</form>"""), "thanks.html": THANKS}
P["check"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p>관심 있는 것</p>
<label><input type="checkbox" name="like" value="ai" /> AI</label>
<label><input type="checkbox" name="like" value="web" /> 웹</label>
<label><input type="checkbox" name="like" value="data" /> 데이터</label>
<p><button>보내기</button></p>
</form>"""), "thanks.html": THANKS}
P["radio"] = {"order.html": doc("카페 하루 주문", """<form action="thanks.html">
<p>크기</p>
<label><input type="radio" name="size" value="small" /> 작게</label>
<label>
<input type="radio" name="size" value="medium" checked />
보통
</label>
<label><input type="radio" name="size" value="large" /> 크게</label>
<p><button>주문하기</button></p>
</form>"""), "thanks.html": THANKS}
P["select"] = {"order.html": doc("카페 하루 주문", """<form action="thanks.html">
<p>
<label for="menu">메뉴</label>
<select id="menu" name="menu">
<option value="americano">아메리카노</option>
<option value="latte">카페라테</option>
<option value="tea">유자차</option>
</select>
</p>
<button>주문하기</button>
</form>"""), "thanks.html": THANKS}
P["textarea"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p><label for="msg">하고 싶은 말</label></p>
<textarea id="msg" name="msg" rows="4" cols="30"></textarea>
<p><button>보내기</button></p>
</form>"""), "thanks.html": THANKS}
P["required"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p>별명 <input type="text" name="nickname" required /></p>
<p>답장 받을 곳</p>
<label>
<input type="radio" name="reply" value="email" required />
이메일
</label>
<label><input type="radio" name="reply" value="none" /> 안 받아요</label>
<p><button>보내기</button></p>
</form>"""), "thanks.html": THANKS}
P["get"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html" method="get">
<p>별명 <input type="text" name="nickname" /></p>
<p>사는 곳 <input type="text" name="city" /></p>
<button>보내기</button>
</form>"""), "thanks.html": THANKS}
P["e-radio"] = {"order.html": doc("카페 하루 주문", """<form action="thanks.html">
<p>크기</p>
<label><input type="radio" name="size" value="small" /> 작게</label>
<label><input type="radio" name="cup" value="large" /> 크게</label>
<p><button>주문하기</button></p>
</form>"""), "thanks.html": THANKS}
P["e-label"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p>
<label for="mail">이메일</label>
<input type="email" id="email" name="email" />
</p>
<button>보내기</button>
</form>"""), "thanks.html": THANKS}
P["e-name"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p>별명 <input type="text" /></p>
<p>사는 곳 <input type="text" name="city" /></p>
<button>보내기</button>
</form>"""), "thanks.html": THANKS}
P["e-value"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
<p>관심 있는 것</p>
<label><input type="checkbox" name="like" /> AI</label>
<label><input type="checkbox" name="like" /> 웹</label>
<p><button>보내기</button></p>
</form>"""), "thanks.html": THANKS}
P["e-outside"] = {"contact.html": doc("메시지 보내기", """<form action="thanks.html">
별명 <input type="text" name="nickname" />
</form>
<button>보내기</button>"""), "thanks.html": THANKS}
P["x-contact"] = {"contact.html": doc("메시지 보내기", NAV + """
<h1>메시지 보내기</h1>
<form action="thanks.html">
<p>
<label for="name">이름</label>
<input type="text" id="name" name="name" required />
</p>
<p>
<label for="email">이메일</label>
<input type="email" id="email" name="email" placeholder="haneul@example.com" required />
</p>
<p>
<label for="topic">무엇에 대한 이야기인가요</label>
<select id="topic" name="topic">
<option value="hello">인사</option>
<option value="study">같이 공부하기</option>
<option value="job">일 제안</option>
</select>
</p>
<p>
답장
<label>
<input type="radio" name="reply" value="yes" checked />
받을래요
</label>
<label><input type="radio" name="reply" value="no" /> 괜찮아요</label>
</p>
<p><label for="msg">하고 싶은 말</label></p>
<textarea id="msg" name="msg" rows="4" cols="40"></textarea>
<p><button>보내기</button></p>
</form>"""), "thanks.html": THANKS}
P["x-cafe"] = {"order.html": doc("카페 하루 주문", """<p>
<a href="index.html">홈</a> |
<a href="menu.html">메뉴</a> |
<a href="location.html">오시는 길</a> |
<a href="order.html">주문하기</a>
</p>
<h1>카페 하루 주문서</h1>
<form action="thanks.html">
<p>
<label for="menu">메뉴</label>
<select id="menu" name="menu">
<option value="americano">아메리카노 4000원</option>
<option value="latte">카페라테 4500원</option>
</select>
</p>
<p>
크기
<label>
<input type="radio" name="size" value="regular" checked />
보통
</label>
<label><input type="radio" name="size" value="large" /> 크게</label>
</p>
<p>
추가
<label><input type="checkbox" name="add" value="shot" /> 샷</label>
<label><input type="checkbox" name="add" value="syrup" /> 시럽</label>
</p>
<p>
<label for="qty">수량</label>
<input type="number" id="qty" name="qty" min="1" max="10" value="1" />
</p>
<p>
<label for="day">찾으러 갈 날</label>
<input type="date" id="day" name="day" required />
</p>
<p><button>주문하기</button></p>
</form>"""), "thanks.html": THANKS}

for shot, files in P.items():
    d = os.path.join(OUT, shot)
    os.makedirs(d, exist_ok=True)
    for name, text in files.items():
        with open(os.path.join(d, name), "w") as f:
            f.write(text)
print(len(P), "pages")
