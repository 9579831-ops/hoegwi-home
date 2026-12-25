# 복길이 매일 카드 만드는 법

부동산 초보를 위한 게임 "회귀했더니 내 집 마련"의 인스타 계정용 카드(1080×1350)를 만든다.
사기를 당하고 시간을 되돌린 주인과 고양이 복길이가 집 구하기 전에 볼 것을 3초 퀴즈로 알려주는 계정이다.

## 실행
```
npm i @expo-google-fonts/jua @expo-google-fonts/noto-sans-kr
python3 -c "import playwright" || pip install playwright --break-system-packages
python3 cards.py spec.json out     # out/<id>-1.jpg … 와 preview.png
```
크롬이 없으면 `playwright install chromium`. "넘친 칸"이 나오면 글을 줄여서 다시 만든다. 끝나면 preview.png를 눈으로 꼭 확인한다.

## 요일별 주제
| 요일 | 주제 | 카드 구성 |
|---|---|---|
| 월 | 계약 퀴즈 | cover(house) → pick → answer → end |
| 화 | 오늘의 집 소식 | cover(me) → pick 또는 big → answer 또는 list → end |
| 수 | 현장 점검 | room → end |
| 목 | 오늘의 집 소식 | 화요일과 같음 |
| 금 | 말속의 함정 | cover(agent·owner·proxy) → pick → answer → end |
| 토 | 저장용 목록 | cover → list → end |
| 일 | 가벼운 질문 | cover(cat) 한 장과 스레드 글 |

집을 구하는 사람에게 꼭 필요한 큰 소식이 있으면 요일과 상관없이 소식을 먼저 다룬다.

## 문제 고르기 (겹치지 않게)
기준일 2026-12-26부터 지난 날수 ÷ 7의 몫을 w라고 한다.
- 말속의 함정: bank.json의 말 24개에서 번호 `(w*3)%24+1`부터 세 개. 믿어도 되는 말이 정확히 하나가 되도록 순서대로 건너뛰며 고른다.
- 현장 점검: 방은 `['r','l','k','b'][w%4]`. 문제 세 개는 그 방의 번호 1~8에서 `(w//4)`만큼 밀어서 1·4·7번째. 방 문제의 뜻은 bank.json에 있다.
- 계약 퀴즈와 목록: 등기부, 신분과 계좌 대조, 위임장, 전입신고와 확정일자, 보증보험, 특약, 잔금 날 할 일, 관리비, 건축물대장, 신탁 등기, 다가구 선순위 보증금, 중개사 확인 순서로 w번째.

## 카드 종류 (spec.json)
`{"id":"2026-12-29","cards":[…]}`. 예시는 example.json.
- cover: tag, title(HTML, 강조는 `<em>`), say(말풍선), sayTop, size(기본 120), scene(house·agent·owner·proxy·boss·me·cat), mood(n·h·s·a·w), cat(''·wow·h·zz), time(bad·night), house(E 빌라·C·gC·pB·sA), seed
- pick: title, items(문장 3개), foot
- answer: title, items([{ok,q,why}]), src
- list: title, items([{ic,h,p,r}]) 3~4개, dark, src. ic는 won·site·ledger·safe·rec·map·bank·deed·price·box·tree·bolt·me
- big: title, from, to, fromLabel, toLabel, lines, src
- room: room(l 거실·k 주방·b 욕실·r 작은방), bad(문제 3개), n(벽 색 0~2) → 문제·정답·확인법 세 장이 나온다
- end: 늘 마지막에 붙이는 마무리 장

## 글 규칙
- 짧고 쉬운 말, "~해요"체. 겁주지 않는다. 복길이의 말은 "야옹"으로 끝낼 수 있다.
- 첫 줄은 질문이나 놀랄 만한 사실. 끝은 댓글을 부르는 질문 하나. 해시태그는 다섯 개까지.
- 글 끝에 "교육용으로 만든 상황이에요. 실제 계약은 전문가와 확인하세요. 그림은 AI를 활용해 만들었어요."를 붙인다. 소식이면 "○월 ○일 기준"과 출처 이름도 적는다.
- 소식은 사흘 안에 나온 것만. 정부나 공공기관 자료 또는 언론사 두 곳 이상에서 같은 내용을 확인한다. 기사 문장을 베끼지 않고 새로 쓴다. 확정과 추진 중을 구분한다. 확인이 안 되면 소식 대신 퀴즈를 만든다.
- 하지 않는다: 집값 전망, "사라·팔라"는 말, 정당이나 정치인 평가, 실제 중개사무소·아파트·사람 이름을 사기와 엮기, 복지 현장의 사례를 소재로 쓰기, 도박과 복권.
