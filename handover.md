# AutoCalcHub 인수인계 문서 (2026-11-19 기준 · 구글 11/9자, Bing 11/13자 일별 추이)

> 이 문서는 새 대화 세션에서 이어받아 작업을 진행할 수 있도록 프로젝트 전체 맥락을 담은 통합 인수인계 문서입니다. Git 루트에 위치하며, 작업할 때마다 이 문서를 최신 상태로 갱신할 것.

---

## 1. 사이트 기본 정보
- 도메인: autocalchub.com / GitHub Pages 호스팅 / Cloudflare 관리, 연 $10.46
- 저장소: `github.com/canghun13/autocalchub` (public)
- GA4: G-ZH1JYG24PK
- 애드센스: ca-pub-5592663499707350
- 디자인: 다크 네이비 + 오렌지, 폰트는 Space Grotesk(제목) + Inter(본문)
- 월 운영비: 약 38,000원 (Claude Pro + 도메인 5개)

## 2. 콘텐츠 현황 (11/16 주간 세션 기준)
- 블로그 93개, 툴 47개 (index.html 제외). 11/2 블로그 1 + 툴 1 신규(코사이너 제거 리파이), 보강: 사전승인(중고차 섹션)·주유 클러스터 가격 갱신(블로그 1·툴 6).
- sitemap.xml 총 URL 153개. 홈 stat `47+`. (11/3 색인 점검: Sources 40페이지·홈 스키마·광고 자리표시 삭제 — 6-32)
- **작업 컨테이너가 바뀌면 scratchpad 스크립트가 사라짐.** 11/2에 재작성한 빌더/검증 스크립트 요지: 새 페이지는 같은 종류의 최신 페이지(툴=`tools/late-car-payment-cost-calculator.html`, 블로그=`blog/how-much-does-a-late-car-payment-cost.html`)를 템플릿으로 head(title·description·canonical·JSON-LD) 교체 + 인라인 헤더/푸터 재사용. Playwright는 전역 설치(`require('playwright')`, executablePath 불필요).
- **GitHub push는 Claude GitHub App 연결로 동작**(9/28부터). 세션 프록시가 토큰 직접 push를 막으므로 토큰이 아니라 앱 연결이 필요함. 커밋 작성자는 `Claude <noreply@anthropic.com>`.
- **블로그 태그 카테고리 13종** (10/22 `🚲 Car-Light Living` 추가, blog-tag 텍스트 "Car-Light Living", blog/index 섹션 id `section-carlight`, tools/index는 EV 앞 하위 헤더): `💰 Buying a Car`, `🏦 Financing`, `⛽ Running Costs`, `⚡ Electric Vehicles`, `📈 Ownership & Value`, `🤝 Selling &amp; Trade-In`, `🚕 Gig &amp; Rideshare`, `🚨 Accidents &amp; Claims`, `🚚 Moving &amp; Relocation`, `🔧 Repairs &amp; Reliability`, `🛻 Trucks &amp; Towing`, `💼 Business &amp; Tax`.
- **Related 링크 블록 헤딩 5가지 변형** — 통합 정규식 `<h[23][^>]*>Related (?:Guides|Tools)(?: &amp;| &)? ?(?:Tools|Guides)?</h[23]>` + h2는 들여쓰기 4칸 분기.
- **블로그 전체**에 바이라인, **블로그+툴 전체**에 BreadcrumbList JSON-LD. FAQPage/HowTo 추가 금지.

### 사이트 구조 관련 중요 변경사항
- **헤더 내비게이션**: 기존 "Calculators"/"Blog" 드롭다운 메뉴 → **단순 링크**로 전환. "Calculators" 명칭도 **"Tools"**로 변경됨. **7/17 세션에서 "Glossary" 항목 추가** — 현재 Tools / Blog / Glossary / About 4개. (`assets/partials/header.html`)
- **"← All tools" 백링크**: `assets/js/components.js`에서 관리, `tools/index.html`로 연결됨 (예전엔 홈페이지 `#tools` 앵커였는데 수정함). 툴 목록 페이지 자체에서는 이 링크가 안 뜨도록 처리돼 있음.
- 모든 페이지는 `assets/partials/header.html`, `footer.html`을 JS(`components.js`)로 fetch해서 공유 렌더링 — 헤더/푸터는 한 곳만 고치면 전체 사이트에 반영됨.
- footer에 `methodology.html`, `editorial-policy.html` 링크 상시 노출 중 (전체 페이지 공통).

## 3. 작업 규칙 (반드시 지킬 것)
1. **지시 있을 때만 작업, 먼저 진행하지 않음**
2. **작업 전 항상 저장소 최신 상태 확인 후 진행** (GitHub 토큰을 그때그때 받아서 clone/pull — 토큰은 작업 후 사용자가 즉시 revoke하는 방식으로 운영 중. 매번 새로 받아야 함)
3. **완료 후 GitHub에 직접 commit & push** (변경분 커밋 메시지에 상세 내역 기록)
4. **새 콘텐츠(블로그/툴) 작성 전 반드시:**
   - 기존 블로그/툴 전체와 중복 여부 확인 (`ls blog/`, `ls tools/`로 전수 대조)
   - 웹 검색으로 경쟁 강도 확인 — NerdWallet/Bankrate/Edmunds/ConsumerReports/보험사(Progressive·GEICO·Allstate)급이 상위 독점하면 피하고, 소형 계산기 사이트(carcalcpro.com, calculator.me 등)가 섞여서 나오면 기회로 판단
   - 신규 툴은 기존 툴과 **계산 로직 자체가 겹치지 않는지** 반드시 확인 (예: negative-equity-rollover-calculator는 gap-insurance-calculator와 달리 "롤인 시 새 대출에 미치는 영향"에 특화해서 차별화함)
   - 키워드 방향을 먼저 보고하고 확인받은 후 작성 시작
5. **콘텐츠 보강 시 공통으로 같이 처리해야 하는 것** (절대 빠뜨리지 말 것):
   - 해당 파일의 `dateModified` (JSON-LD) 최신 날짜로 업데이트
   - `blog-meta` 표시 (예: "10 min read · Updated July 2026") — 블로그만 해당, 툴 페이지는 없음
   - Related Guides 섹션 추가/보강 (내부링크 3~5개) — 툴/블로그 전부 필수
   - `blog/index.html`의 Latest 섹션 + 해당 카테고리 섹션 둘 다 업데이트 (Updated/New 배지 포함)
   - `index.html`의 메인 블로그 미리보기 섹션 (최신순 3개 유지)
   - 신규 페이지인 경우 추가로: `sitemap.xml`(신규 URL + lastmod), `llms.txt`, (툴이면) `index.html`의 tools 그리드 카드 + stat 숫자(현재 "21+") + `tools/index.html`, (블로그면) `blog/index.html` 해당 카테고리 섹션
6. **CTR이 낮은데 순위가 괜찮은 페이지는 본문 보강이 아니라 메타(title/description) 우선 점검** — 단, 노출수 자체가 10~20회 이하로 표본이 작으면 클릭 0인 게 통계적으로 정상일 수 있으니 성급하게 메타를 고치지 말 것 (7/12 세션에서 이 이유로 작업 보류한 사례 있음)
7. **작업 완료 후 반드시 검증**: div 태그 밸런스, JSON-LD 유효성, sitemap XML 유효성, 내부링크 실존 여부를 스크립트로 재확인 후 커밋. (특히 str_replace로 CTA 박스나 섹션 헤딩을 편집할 때 old_str/new_str 경계에서 태그를 통째로 날려먹는 실수가 반복적으로 발생했음 — 편집 직후 grep으로 즉시 재확인하는 습관 필요)
8. **대시보드나 시각화 자료는 만들지 말 것** (요청 시) — 분석 결과는 텍스트로만 전달
9. **작업할 게 없으면 억지로 만들지 말 것** — 노출/클릭 데이터가 통계적으로 무의미한 수준(표본 수십 건 이하)이면 "오늘은 작업 없음"이라고 솔직하게 보고하는 게 맞음. 신규 콘텐츠를 무리하게 늘리면 크롤링 예산만 분산됨.
10. **E-E-A-T/저자 신뢰도 작업 시 허위 경력·자격증 절대 지어내지 말 것** — "재무설계사 자격증을 가진 아무개" 같은 가짜 프로필은 Google 스팸 정책 위반이며 발각 시 페널티 리스크가 큼. 저자는 "AutoCalcHub Team"으로 익명 유지하고, 대신 방법론 투명성(`methodology.html`)·에디토리얼 정책(`editorial-policy.html`)·출처 표기 등 **조직 차원의 진짜 신뢰 신호**로 보강할 것.
11. **지금 바로 할 수 있는 작업을 "나중에"로 미루지 말 것** (8/7 세션에서 사용자가 직접 지적). 향후 필요할 걸 알고 있는 문구/정책 수정처럼 리스크 없이 지금 처리 가능한 항목은 "다음에 하겠다"고 보고만 하지 말고 그 자리에서 실행할 것. **공격적 확장 기조가 기본값** — 색인/트래픽이 더디다는 이유로 발행 속도나 작업 범위를 스스로 줄이자고 제안하지 말 것 (8/7 세션에서 이 방향 제안이 명시적으로 기각됨, 6-12 참고).

## 4. 주간 루틴 (정기 작업, 일요일)
- 매주 일요일: 블로그 3개 + 툴 1개 **신규 또는 보강**
- 작업 시작 전 GA4 + Search Console 리포트 캡처 받아서 방향 잡기
- **정기 루틴과 별개로**, 세션 여유가 있을 때 GSC 데이터 기반 추가 보강/신규 작업을 하기도 함 (7/8, 7/10 세션이 이 케이스) — 이건 "주간 루틴 소진"과 무관하게 별도로 카운트됨

## 5. SEO / Search Console 현황 (2026-11-02 확인 · 구글 10/23자, Bing 11/2자)

### 🚨 보강 전 필수 확인 절차 (10/19 확립, 계속 유효)
- **구글 대상 보강은 ① GSC `페이지.csv`(노출 발생 목록)에 있고 ② Coverage `테이블.csv`(미크롤링 목록)에 없는 페이지에만 의미가 있다.** 10/5에 이 확인 없이 미크롤링 상태인 TCO 계산기를 보강해 효과가 0이었던 사례가 있음.
- 미크롤링 페이지는 보강 대신 **색인된 페이지에서 내부링크를 걸어 크롤링을 유도**하는 것이 유일한 조치.

### 📥 11/2자 자료 요약 (11/2 세션)
- **구글**(Coverage 10/23자): 발견됨-색인안됨 111 → **118**(10/19·10/22 신규 7개가 그대로 추가, 10/26 신규 2개는 아직 미반영), 크롤링됨-색인안됨 2(사전승인·차량이력) 그대로, **탈출 0**. 노출 페이지 24, 클릭 0. 변화 없음 — 외부 링크 외 레버 없음.
- **Bing(누적 리포트, 1주 증분)**: 노출 9,299 → **10,728**(+1,429), 클릭 192 → **216**(+24), 페이지 59.
  - salary 2,127/**90**(+15클릭), MPG 2,051/7(0.34%, 메타 변경 금지 규칙 유지), fill-up 1,260/16(+0클릭), gas-tank 툴 867/23, put-down 846/15, **best-time 535/5(+173노출, 클릭 0 — 10/26 제목 변경 반영 대기)**, EV vs gas 522/8(18위), 판매세 509/4, 정비 블로그 426/5, 월 보유비용 369/6(6.3위), 사전승인 249/4, trade-in 추정기 208/8, **코사이너 계산기 12/6(1.25위, CTR 50%, "car payment calculator with cosigner" 류 클릭)**.
  - 10/22·10/26 신규 8페이지는 아직 Bing 리포트에 없음.
- **GA4(10/5~11/1)**: 활성 324, 참여 48.5초(41.6초에서 상승), bing 148세션·duckduckgo 67·yahoo 41(모두 Bing 인덱스 기반).
- **쿼리 모양**: ① 연봉 대비 비율("what percentage of salary to spend on car" 등 1~3위 클릭 다수 — salary 블로그 커버, 손대지 않음) ② **"read more about used car loan pre approval" 64노출 7.4위** → 사전승인 블로그에 중고차 섹션 보강 ③ 코사이너 계산기 쿼리 클릭 → 코사이너 클러스터 확장 ④ "is X mpg good" 다수(MPG 블로그 커버) ⑤ 부분 주유 쿼리 계속(gas-tank 툴 커버).

### 📥 10/26자 자료 요약 (10/26 세션)
- **구글**: Coverage 자료는 10/19자 그대로. 미크롤링 111 + 크롤링됨-색인안됨 2(사전승인·차량이력), 신규 추가 1(trade-in-vs-private-sale), 탈출 0. 노출 페이지 24, 클릭 1. **변화 없음 — 외부 링크 외 레버 없음(10/7 분석 유지).**
- **Bing(1주)**: 노출 7,840 → **9,299**, 클릭 160 → **192**, 페이지 58개.
  - salary 1,848/**75**(4.06%), MPG 1,816/7, fill-up 1,135/16, put-down 818/15, **gas-tank 툴 681/21(3.08%)**, EV vs gas 482/8(18위), 판매세 451/4(0.89%, 6.7위), best-time 362/5(6.1위), 정비 블로그 345/5, 월 보유비용 312/6(6.7위), 사전승인 208/4, trade-in 추정기 158/7(4.43%), **good-car-payment 54/2(3.4위, 11→54 상승)**, 코사이너 계산기 7/3.
  - 10/22 신규 6페이지는 아직 Bing 리포트에 없음(4일차).
- **GA4(9/28~10/25)**: 활성 319, 참여 41.6초, bing 148세션.
- **쿼리 모양**: ① 차량 총비용 vs 소득("is $680 too much ... car payment, gas, and car insurance if my annual salary is $40,000" 3위) — salary·affordability 페이지가 이미 커버, 신규는 카니발 위험이라 보류 ② 월 보유비용("cost of car per month" 9.5위, "average monthly car expenses" 10위, "average car cost per month" 13.5위) → 10/26 보강 ③ 구매 시기("best month to buy a car" 8.4위, "is it better to buy a car in nov"·"do car manufacturers offer better deals in november or december" 클릭) → 10/26 보강.

### 📥 10/19자 자료 요약 (10/19 세션)
- **구글 — 악화 신호**: "크롤링됨-색인 안 됨"에 **기존 색인 페이지 2개가 새로 들어감**(`how-to-get-pre-approved-car-loan`, `how-to-check-car-history-before-buying`, 최종 크롤 7/2~7/3). 즉 구글이 7월에 색인했던 페이지를 색인에서 뺐다. 미크롤링 109→111(10/5 신규 2개 추가), 탈출 0. 노출 페이지는 여전히 홈 위주, 클릭 1.
  - 해석: 10/7 원인 분석(사이트 단위 품질·크롤 수요 판단)과 일치. 페이지 단위 조치로는 못 돌림. **외부 링크 외엔 레버 없음**(사용자 몫). 사전승인 페이지는 Bing에선 169노출/4클릭으로 살아있음.
- **Bing(1주)**: 노출 6,220 → **7,840**, 클릭 125 → **160**, 페이지 54개.
  - salary 1,535/**61클릭**, fill-up 1,028/16, put-down 780/15, **gas-tank 툴 477/14(CTR 2.94%, 6→14클릭)**, EV vs gas 418/5, 판매세 389/3(CTR 0.77%, 6.57위), 정비 블로그 260/4, best-time 244/3, 월 보유비용 229/5, 사전승인 169/4, **trade-in 추정기 119/6(5.04%)**, 코사이너 계산기 7/3.
- **GA4(9/21~10/18)**: 활성 **308**(227), 참여 37.9초(50.5초에서 하락 — 툴 유입 증가 영향 추정), bing 127세션·구글 1. salary 85뷰/이탈 43%, trade-in 추정기 15뷰/이탈 31%.
- **신규 쿼리 모양**: ① **첫 차 예산**("is 32k for a first car ok" 1위/클릭, "what is a good amount to spend on a first car at 22", "how much money should i use to buy my first car", "how much should i spend on a car earning 36k") ② **부분 주유**("how many dollars to get from half a tank to 3/4"(1위/클릭), "fill a 2/4 tank to 3/4 in winter haven"(클릭), "quarter of tank for camry 2025"(클릭), "how much is half a tank" 4노출/2클릭, "should a hyundai accent be filled with $50 gas") → 둘 다 10/19 대응.

### 📥 10/12자 자료 요약 (10/12 세션, GA 자료 없음)
- **구글**: Coverage 차트가 10/4까지 갱신 — 미크롤링 109(9/28 신규 2개 추가), 탈출 0. 10/7 lastmod 정상화 효과는 10/4 이후 자료부터 확인 가능. 노출 페이지 24개, 클릭 1(홈).
- **Bing(1주)**: 노출 4,816 → **6,220**, 클릭 98 → **125**, 페이지 49개.
  - salary 1,120/**45클릭**(4.0%), fill-up 883/16, put-down 731/14, **gas-tank 툴 352/6(4.65위)**, EV vs gas 344/5, **판매세 계산기 89→215노출/2클릭/6.26위**, 정비 블로그 185/3, 정비 계산기 167/4, best-time 143/2, 사전승인 142/4, 월 보유비용 132/4, **trade-in 추정기 63/4(CTR 6.35%)**.
  - 10/5 신규 payment-to-income 툴 5노출/6.4위(1주차), 승인 블로그는 아직 0.
  - trade-in 관련 클릭 쿼리: "what will dealers typically pay for a trade in of a 2022 mercedes", "how much will auto dealership offer for 2024 ford maverick trade in", "dealer accurate trade in value", "when a car dealer offer $9,100-$10,500 how much can it sell in private"(1위/클릭).

### 📥 10/5자 자료 요약 (10/5 세션)
- **구글**: 미크롤링 107개 그대로(차트 9/21에서 멈춤), "크롤링됨-미색인" 0. 노출 페이지 25개, 클릭 1(홈). 변화 없음.
- **Bing(9/28→10/4, 1주)**: 총 노출 약 3,300 → **4,816**, 클릭 72 → **98**, 페이지 43개.
  - **salary 468→819노출, 19→35클릭(CTR 4.27%, 3.80위)** — 단독으로 클릭 36%. 최대 엔진.
  - put-down 622/14, fill-up 730/11, MPG 1,244/4, EV vs gas 229/5, 정비계산기 160/4, 정비비 블로그 158/3, 사전승인 100/4, 월 보유비용 82/4.
  - **9/28 신규 `gas-tank-fill-cost-calculator`가 1주 만에 213노출/3클릭/4.78위** — 툴 진입 적중. 분율 블로그는 아직 노출 없음.
  - 판매세 계산기 31→89노출(6.37위), "car sales tax calculator by state" 29노출/8.1위 — 헤드텀에 붙고 있음.
- **GA4(9/7~10/4)**: 활성 227(196), 참여 50.5초. salary 페이지 53뷰·**이탈률 30%**. fill-up 이탈률 79%(가격 수정 직후라 아직 판단 불가). bing 93세션·구글 1.
- **salary 클러스터 클릭 쿼리의 새 모양**: 연봉→차값이 아니라 **"이 할부금이 내 소득에 과한가"**("i make 3600 a month, is a 750 car payment too much", "is 680 a month for a car payment good or bad?"(클릭), "if my take home pay is $8,997 can i get a 47k car", "keep my payments under $600") + **대출 승인**("how much does cmb car loans give depending on your salary"(클릭), "can i finance a 50 percent car of my salary"). → 10/5 작업으로 대응.

### 📥 9/28자 자료 요약 (9/28 세션)
- **구글**: 미크롤링 104 → **107개**, 전부 1970-01-01. 3개월 노출 페이지 25개, 클릭 1(홈). running/expense·break-even 9쿼리 또 무변동(TCO 미크롤링, 예상대로). 구글 크롤링 확인 페이지 25개 목록은 이번 자료 `페이지.csv` 기준 — 연료 쪽은 `fuel-cost-calculator`(4.5위)·`mpg-calculator`·`road-trip-cost-calculator`·`gas-vs-ev-savings`·`ev-charging-cost`가 크롤링됨.
- **Bing(페이지 리포트)**: MPG 996/3, **fill-up 581/10(5.24위)**, put-down 491/11, **salary 468/19(CTR 4.06%)**, EV vs gas 141/2, 정비계산기 128/2, **사전승인 52/4(CTR 7.69%, 27→52노출)** — 10/26 딜러 마크업 내부링크 이후 사전승인 노출 2배.
- **GA4(8/31~9/27)**: 활성 사용자 **196**(한 달 전 73), 평균 참여 **54.7초**(29초), 세션 bing 71·duckduckgo 36·yahoo 16·구글 1. fill-up 페이지 **이탈률 80%**(salary 42%) → 원인 후보였던 낡은 $3.40 가격을 이번에 수정. 다음 GA에서 이탈률 재확인.
- **Bing 키워드**: 클릭된 fill-up 쿼리 전부가 ①차종 ②탱크 분율("1/2 of gas", "from a quarter tank", "only 50 miles in the tank") ③등급("primum fuel") ④지역 중 하나 이상을 포함 → 탱크 입력형 툴로 대응 완료.
- 신규 관찰: 대출 상환기간 쿼리("average amount of time it takes to pay off a car" 1위, "how long does it take to pay off 25k financed" 3위)가 `how-long-does-it-take-to-pay-off-car-loan`(12노출/0클릭/2.67위)에 몰림. 표본 작아 이번엔 보류.

### 구글 (9/21자) — 정체 지속
- **미색인 101 → 104개, 전부 최종크롤링 1970-01-01.** 차트가 9/4에서 9/18로 갱신된 것이 유일한 변화.
- 3개월 노출 128 → 126, 노출 페이지 24개, 클릭 1건(홈페이지). 사실상 무변동.
- **running/expense·break-even 군집 9쿼리 3주 연속 소수점까지 동일**("car break even calculator" 8노출/89.12위). 10/5 보강이 미크롤링 때문에 영원히 반영되지 않는 상태 — 추가 조치 불필요, 다음 자료에서도 확인만 할 것.
- 코사이너 페이지 13노출/84.08위 유지. 구글 쪽 코사이너 수요는 살아있으나 순위가 80위대라 단기 개선 여지 없음.

### 🎉 Bing 계속 급성장 (9/13 → 9/21, 8일)
- **노출 1,933 → 2,668(+38%), 클릭 38 → 51(+34%), 페이지 35개.**
- 클릭 기여 상위:
  | 페이지 | 노출 | 클릭 | 순위 |
  |---|---|---|---|
  | how-much-should-i-spend-on-a-car-based-on-salary | 363 | **14** | 3.73 |
  | how-much-should-i-put-down-on-a-car | 376 | **10** | 4.27 |
  | **how-much-does-it-cost-to-fill-up-a-car** | 421 | **9** | 5.30 |
  | how-to-get-pre-approved-car-loan | 27 | **3** | 3.59 |
  | what-is-a-good-mpg-for-a-car | 874 | 2 | 5.64 |
- **fill-up 페이지가 폭발적 성장**: 189 → 421노출(2.2배), 5 → 9클릭. **차종 특정 쿼리가 유입 중**("2026 buick envision", "2026 xc90", "midsize suv", "gmc suburban"). 연봉·다운페이먼트에 이은 3번째 전환 엔진.
- **사전승인 페이지 성장 확인**(10/19 이월과제 #3 적중): 11 → 27노출, 1 → 3클릭, 4.55 → 3.59위. 클릭 쿼리 4건 전부 1~8위.
- MPG 874노출(사이트 33%)/5.64위/클릭 2. CTR 0.23%. **3번째 메타 수정 금지 방침 유지.**
- salary + put-down + fill-up **3개 페이지가 클릭 51건 중 33건(65%)**.

### Bing 신규 신호 (10/26 분석)
- **차종·모델 특정 주유비 쿼리가 계속 늘어남**: "how much does it cost to fill of gas 2026 buick envison"(1위/클릭), "what does it normally cost to fill a 1/2 of gas in a 2026 xc[90]"(1위/클릭), "how much does it cost to fill up a tank of a midsize suv in [us]"(3위/클릭). **차종 입력형 도구 각도가 여전히 유효**(콘텐츠 팜 회피).
- 판매세 쿼리 클릭: "when you buy a new car is sales tax based off of the sales p[rice]"(1위/클릭) — 과세표준 질문.
- 다운페이먼트 금액 특정: "42210 is a car price how much should i put down"(3위/클릭).
- 연봉 특정: "if i make 165000 how much should i spend on a car"(2위/클릭).

### 📌 전략적 결론 (10/26 갱신)
1. **Bing 3대 엔진(연봉·다운페이먼트·주유비)이 클릭 65%.** 이 셋을 넓히는 것이 가장 확실한 투자.
2. **사전승인이 4번째 엔진으로 진입 중** — 27노출/3클릭/3.59위. 10/26에 딜러 마크업 각도로 확장함.
3. **콘텐츠 모양은 의사결정형 고정**(9/21 발견, 이후 매주 재확인).
4. **구글은 크롤링 병목으로 정체.** 색인된 24개 페이지 밖의 작업은 구글 쪽 효과를 기대하지 말 것.
5. **MPG 메타 재수정 금지**(3회째 금지).
6. **🚫 "GSC 색인 생성 요청 수동 제출" 제안 금지**(8/11 사용자 명시 기각).


### 🚫 sitemap lastmod 규칙 (10/7 확립 — 반드시 지킬 것)
- **lastmod·dateModified는 본문 내용이 실제로 바뀐 페이지만 갱신한다.** Related 링크 한 줄 추가, 카드 문구 수정, 날짜 표기 정정은 갱신 대상 아님.
- 이유: 구글은 lastmod가 실제 변경과 일관될 때만 크롤 우선순위 신호로 쓴다. 지금까지 세션마다 15~30개씩 링크만 넣고 lastmod를 올려와서(9/29엔 30개 일괄) 신호를 스스로 망가뜨렸음.
- 10/7에 git 이력으로 전 페이지 lastmod를 재계산함(링크·날짜·메타 줄만 바뀐 커밋은 제외, 생성/본문 변경 커밋 기준). 137개 중 109개 수정.
- 내부링크 스크립트(`/tmp/l.py` 패턴)에서 `dateModified` 치환 줄을 **빼고** 쓸 것. index 페이지(홈·blog/·tools/)는 카드 추가가 실제 변경이므로 갱신 OK.

### 🔍 구글 미크롤링 원인 분석 (10/7)
- 기술 문제 아님: GitHub Pages 직접 응답 200(Cloudflare 프록시 없음), robots 전체 허용, noindex·canonical 오류 0.
- 발견 문제 아님: 미크롤링 107개 중 **91개가 이미 크롤링된 페이지에서 정적 링크를 받음**(홈 직접 26개). → **"크롤링된 페이지에서 내부링크 걸어 크롤 유도" 처방은 소진됨. 더 이상 효과 기대하지 말 것.**
- 패턴: 구글은 5~7월에 25개만 가져간 뒤 신규 크롤링을 사실상 중단(마지막으로 크롤링된 신규 페이지가 8/11 생성분). 5월 초기 페이지도 31개 미크롤링 → "늦게 만들어서"가 아님.
- 판단: 신생 도메인 + 외부 백링크 ~0 + YMYL(금융) + 익명 저자 + 첫 달 49페이지 일괄 → 구글이 사이트 전체 크롤 수요를 낮게 둔 상태. 애드센스 "가치 없는 콘텐츠"와 같은 판단으로 보임.
- 판을 바꿀 수 있는 건 **외부 링크**뿐(사용자가 사이트 밖에서 해야 함). 확장 전략은 Bing 효과 때문에 유지.
- 10/7 조치: lastmod 정상화 + 홈에 `tools/` 정적 링크("View all tools") 추가(내비가 JS 주입이라 홈 정적 HTML에 툴 목록 링크가 없었음).


### 🚫 툴 결과 영역 간격 규칙 (10/19 확립 — 사용자 2회 지적)
- 계산 버튼 없이 입력 즉시 계산하는 툴은 `.results`가 `form-grid` 바로 아래에 붙어 **간격 0**이 됨(트레이드인 10/12, gas-tank·payment-to-income 10/19 지적).
- **새 툴은 반드시** `.results.show{display:block;margin-top:2.25rem;padding-top:2rem;border-top:1px solid var(--border)}` 사용.
- 검증 스크립트에 "RESULTS SPACING MISSING" 검사 추가(form-grid 다음에 버튼 없이 results가 오는데 margin 없는 경우 실패). 전 툴 40개 Playwright 실측: 나머지는 24px 이상으로 정상.


### 🔧 10/22 색인 대비 구조 정비 (사용자 지시: "문제 될 만한 건 다 고쳐")
- **헤더·푸터를 정적 HTML로 전 페이지 인라인**(139페이지 + 404). 이전엔 `components.js`가 JS로 fetch해 넣어서 **원본 HTML에 내비·푸터 링크가 0** → 정적 HTML 기준 홈·개인정보·글로서리 허브 인바운드 0, about·tools/·blog/·methodology 1~2개였음. 지금은 전부 138~141.
  - ⚠️ **헤더/푸터 수정 시**: `assets/partials/header.html`·`footer.html` 고친 뒤 **`python3 scripts/inline_partials.py` 실행 필수**(마커 `<!-- HEADER:START/END -->`, `<!-- FOOTER:START/END -->` 사이를 교체, 재실행 안전). 링크는 루트 절대경로(`/tools/` 등).
  - `components.js`는 placeholder가 없으면 fetch 없이 `initNav()`만 실행(햄버거·"← All tools" 유지). 신규 페이지 템플릿도 placeholder 대신 인라인 블록 사용할 것(placeholder로 만들면 JS 폴백은 되지만 원본 HTML에 링크 없음).
- **Related 목록 상한 10개 + 중복 제거**: 세션마다 누적돼 최대 24개(중고차 가치·사전승인·afford·대출계산기 등), 사전승인은 같은 링크 중복까지 있었음. 10페이지 트리밍, 무관 링크 5건 교체(예: 중고차 가치 툴의 '이자 공제' 링크). **앞으로 내부링크 추가 시 목록이 10개면 넣지 말 것.**
- **JSON-LD `datePublished` 추가**(Article·WebApplication 117페이지, git 최초 커밋일) + Article에 `mainEntityOfPage`.
- **커스텀 `404.html`** 신설(noindex, 주요 툴·가이드 링크).
- **blog/index Latest 48개 → 8개**(20세션 미결 처리), 30일 지난 글의 "New" 배지 제거(블로그 허브 99→7, 홈 툴카드 23→3).
- 인바운드 2개뿐이던 글 4개 보강: best-time-to-buy(Bing 244노출) +5, 0% vs 리베이트 +3, 대출 완납 후 +4, 구독 +3.
- sitemap lastmod는 **변경하지 않음**(본문 변경 아님 — 10/7 규칙).
- 검증: 태그·JSON-LD 전수 통과, 내부링크 3,281개 깨짐 0(검증 스크립트를 루트 절대경로 해석하도록 수정), Playwright로 홈·블로그·툴·글로서리·404 렌더 — nav/footer 각 1개, 모바일 메뉴 동작, JS 오류 0.
- **(10/22 추가) 툴 40개 JSON-LD `WebApplication` → `WebPage` 전환**: WebApplication(SoftwareApplication 계열)은 구글 리치결과 기준상 `aggregateRating` 또는 `review`가 필수라 GSC "소프트웨어 앱" 보고서에서 40개 전부 '잘못된 항목'으로 잡히는 구조였음. 가짜 평점은 정책 위반이라 넣지 않고 타입을 WebPage로 변경(applicationCategory·operatingSystem·offers 제거, provider→publisher). **신규 툴도 WebPage로 만들 것.**
- 구조화 데이터 전수 검증(브레드크럼 position·item·마지막 항목=canonical, Article headline·datePublished·author, url=canonical, 추가 필드 필요한 리치 타입 사용 여부) → 문제 0. http·www 내부링크 0, sitemap 139개 전부 실존·noindex 없음.
- **GSC 색인 "이유 4개" 중 2개는 아직 자료 미확인**(받은 건 '발견됨-미색인' 111, '크롤링됨-미색인' 2뿐). 나머지 2개 사유명을 받아서 확인할 것.
- **한계(솔직히)**: 이건 구글이 사이트를 다시 볼 때 걸림돌을 없애는 작업이지, 크롤 수요 자체를 만들지는 못함. 가장 큰 레버는 여전히 외부 링크.

## 5-1. 수익화 정책 (2026-08-07 사용자 지시로 확정 — 이후 세션 전부 이 기준 적용)

### 기본 방침
- **우리는 구글 애드센스에 의존하지 않는다.** 애드센스는 여러 수익화 옵션 중 하나일 뿐이며, 우선순위가 높은 것도 아니다.
- **수익이 되는 제휴/광고는 종류를 가리지 않고 다 한다.** 제휴 마케팅, 광고 네트워크, 리드젠, 스폰서십 등 전부 검토 대상.
- **애드센스 게시 탈락 시 재심사 여부는 Opus가 판단한다.** 자동으로 재심사를 넣지 말고, 재심사 비용(시간·콘텐츠 수정 부담) 대비 실익을 따져서 판단할 것. 다른 제휴사·광고사도 마찬가지로 가입/유지/철수를 판단할 것.
- **애드센스보다 다른 제휴/광고가 이득이라고 판단되면 그 방향을 사용자에게 추천할 것.** 기존에 애드센스를 깔아놨다는 이유로 관성적으로 유지하지 말 것.

### 현재 인프라 상태 (8/7 기준 확인)
- `index.html` 등에 애드센스 스크립트(`ca-pub-5592663499707350`) 1줄 삽입돼 있으나, **실제 광고 유닛은 하나도 배치돼 있지 않음.** 페이지의 `<div class="ad-banner">Advertisement · Google AdSense</div>`는 전부 **플레이스홀더 텍스트일 뿐 실제 광고가 아님.** 즉 현재 사이트 수익은 구조적으로 $0이며, 애드센스 승인 여부와 무관하게 그렇다.
- 7/13 애드센스 "가치가 별로 없는 콘텐츠" 정책 위반 → 재심사 제출 후 **결과 미확인 상태가 3주 이상 지속 중.**
- `editorial-policy.html`에 현재 "제휴 마케팅을 하지 않는다"고 명시돼 있음 → **제휴 도입 시 이 문구를 반드시 먼저 수정해야 함**(안 고치면 자기모순 + 신뢰도 훼손). 동시에 FTC 제휴 고지 문구를 해당 페이지들에 넣어야 함.

### 수익모델 판단 근거 (8/7 리서치)
- 오토 파이낸스 제휴 단가(웹서치 확인): 오토 리파이낸스 성사당 $60~150, LendingTree 리드당 최대 $70, myAutoloan 신청당 $4~15(볼륨 티어), 서브프라임 리드젠은 리드당 $300까지도 있음.
- **애드센스는 세션당 몇 센트 수준이라 월 수천~수만 방문이 있어야 의미가 생김. 반면 제휴는 "고의도 방문자 100명"이 "일반 방문자 5,000명"보다 나을 수 있음.** 우리 사이트의 초장꼬리 전략은 필연적으로 저볼륨·고의도 트래픽을 만들기 때문에 **구조적으로 제휴 쪽이 궁합이 맞음.**
- 단, **트래픽이 0이면 제휴도 $0이다.** 제휴 전환은 수익모델 문제가 아니라 여전히 색인/권위 문제 뒤에 있음 — 제휴 세팅 자체를 서두를 이유는 없고, 트래픽이 붙기 시작하는 시점에 맞춰 준비하면 됨.

### 권장 우선순위 (Opus 판단, 8/7)
1. **애드센스 재심사는 지금 넣지 말 것.** 색인 21% 상태에서 재심사를 넣으면 "가치가 별로 없는 콘텐츠" 판정이 반복될 가능성이 높고, 승인돼도 현재 트래픽에선 월 $0~1 수준이라 실익이 없음. 색인률과 오가닉 트래픽이 의미 있게 올라온 뒤에 재검토.
2. **제휴는 트래픽이 붙은 뒤 도입.** 다만 어떤 프로그램을 쓸지는 미리 정해둘 가치 있음 — 우선 후보: 오토 리파이낸스(Caribou, RefiJet — 단가 최상위), 오토론 마켓플레이스(myAutoloan, LendingTree), 중고차 인스턴트 오퍼(Peddle, CarMax), 연장보증(Endurance, CarShield). **대부분 최소 트래픽 요건이 있어서 지금 신청하면 거절될 수 있으니 서두르지 말 것.**
3. **보험 제휴는 단가가 가장 높지만(리드당 $10~50) 우리 보험 페이지가 85위라 현실성 없음** — 보험 방치 정책과 동일하게 판단.

## 6. 이번 대화 세션들에서 진행한 작업 전체 이력

### 6/29 세션 이전 (이전 세션 요약, 원본 인수인계 문서 기준)
- 6/22: 색인 문제 대응으로 툴 9개 + 블로그 7개 콘텐츠 보강 (단어수 부족이 원인)
- 6/29: 신규 5개(툴3+블로그2), 콘텐츠 보강 7개, 메타 CTR 개선 2개, blog/index.html·index.html·sitemap.xml·llms.txt 갱신

### 7/4 세션: 표 반응형 수정 + is-72-month/car-affordability 차별화
- Search Console에서 색인 미생성 47개 확인 → 재조사 결과 `is-72-month-car-loan-bad-idea.html`, `tools/car-affordability-calculator.html`가 사이트 내 다른 페이지(GAP보험, 20/4/10 규칙 등)와 콘텐츠 중복(캐니벌라이제이션)되어 있던 게 색인 안 되는 원인으로 판단 → 중복 섹션 제거하고 고유 앵글로 교체
- 단어수 부족 7개(블로그2+툴5) 보강, sitemap lastmod 전체 추가
- **표(`<table>`) 반응형 처리 누락 발견** → 표 있는 블로그 30개 전체에 `.table-wrap`(overflow-x:auto) + 모바일 미디어쿼리 일괄 적용

### 7/6 세션: GitHub 토큰 직접 작업 방식 시작 + Negative Equity 클러스터 (주간 루틴)
- 이때부터 **사용자가 GitHub PAT를 직접 발급해서 주고, 작업 완료 후 즉시 revoke하는 방식**으로 전환됨. 매 세션 토큰을 새로 받아야 함.
- 헤더 내비게이션 드롭다운 → 링크 전환, Calculators→Tools 명칭 변경, `tools/index.html` 신규 생성 (이번 문서 2장 참고)
- 신규 툴: **Negative Equity Rollover Calculator** (기존 gap-insurance-calculator와 차별화 — "롤인 시 새 대출 영향"에 특화)
- 신규 블로그 3개: "What Is Negative Equity on a Car Loan?", "Should You Roll Negative Equity Into a New Car Loan?", "What Is Loan-to-Value (LTV) Ratio?"

### 7/8 세션: 사이트 전체 콘텐츠 기초체력 진단 및 보강 (주간 루틴과 별개)
- 노출수 급감 이슈로 전체 39블로그+20툴 전수 스캔 진행
- **Related Guides 섹션이 아예 없던 페이지 7개** 발견 → 신설 + 단어수 보강 (블로그 6개 + 툴 1개)
- **JSON-LD에 dateModified 필드가 아예 없던 툴 12개** 발견 → 전체 추가
- Related Guides가 2~3개로 얕던 툴 4개 → 4~5개로 보강
- blog/index.html, sitemap.xml(17개 lastmod 갱신) 반영

### 7/10 세션: 금리표 리프레시 + Bi-Weekly 클러스터 (주간 루틴과 별개, "업그레이드" 성격)
- Search Console 키워드 데이터에서 "auto loan rates 2026 by credit tier" 계열이 이미 17~20위로 잘 나오는 걸 확인 → `what-is-good-interest-rate-car-loan.html`의 금리표를 Experian Q4 2025 기준 신용등급 구간으로 리프레시 + 출처 명시
- 웹 검색으로 "bi-weekly car payment calculator" 키워드가 대형 사이트 없이 소형 계산기 사이트들만 상위권인 걸 확인 → 신규 클러스터로 결정
- 신규 툴: **Bi-Weekly Car Payment Calculator** (기존 car-early-payoff-calculator와 메커니즘 다르게 차별화 — 목돈 추가납입 vs 격주납 전환)
- 신규 블로그 2개: "Bi-Weekly vs Monthly Car Payments", "How to Set Up Bi-Weekly Car Payments With Your Lender" (3번째 블로그는 억지로 안 채우고 2개로 마무리 — "확실한 것만 하고 없으면 스톱" 원칙 적용)

### 7/12 세션 (1차): GSC 데이터 재확인, 작업 없음으로 결론
- Performance + Coverage 리포트 확인. Coverage는 6/30 데이터까지만 반영(지연), Performance는 7/10 세션과 거의 동일한 패턴(노출 여전히 하루 0~4건, 신규 콘텐츠는 아직 노출 0건 — 정상적으로 너무 이름)
- **신규 이슈 2건 조사**: "리디렉션 포함 페이지(실패함)" 1건, "적절한 표준 태그 대체 페이지" 1건 → 코드 전체 검증(http:// 하드코딩, www. 절대경로, 잘못된 canonical) 결과 전부 없음 확인 → **호스팅 레벨(Cloudflare/GitHub Pages)의 정상적인 http→https 리디렉션으로 판단, 코드 수정 불필요**
- 수익화(AdSense) 관점에서 냉정하게 판단: 3개월 누적 클릭 0건인 상황에서 신규 콘텐츠를 더 만들어도 단기 매출 영향 없음 → **오늘은 작업 없음으로 결론**, 억지로 일 만들지 않음

### 7/12 세션 (2차): E-E-A-T 개선 (장기 레버 관점)
- "장기적으로 추가할만한 것" 질문에서 시작 — 백링크(이미 어느정도 있음, 우선순위 아님), FAQPage/HowTo 스키마(0% 사용 중, 다음 후보), **E-E-A-T 저자 신뢰도 부재**(3가지 중 최우선으로 결정) 발견
- 원칙: **허위 경력/자격증 절대 지어내지 않음** (스팸 정책 위반 리스크). "AutoCalcHub Team"으로 익명 유지, 대신 조직 차원 투명성/전문성 신호로 보강
- **신규 페이지 2개**: `methodology.html`(계산 공식·가정·데이터 출처 전체 공개, Experian/Bankrate/Edmunds/EIA/KBB 명시), `editorial-policy.html`(콘텐츠 제작/검수 기준, 광고-콘텐츠 분리 원칙, 제휴 관계 없음 명시, 정정 정책)
- footer.html에 두 페이지 링크 추가 (전체 페이지에 자동 반영) + 오래된 저작권 연도(2025→2026) 수정
- about.html에도 상호 링크 추가
- **블로그 44개 전체**에 안전한 정규식 일괄 처리로 "· Written by AutoCalcHub Team" 바이라인을 기존 blog-meta 줄에 통합 (str_replace 개별 편집 대신 python 스크립트로 일괄 처리 — 44개 파일 각각 blog-meta div가 정확히 1개씩인지 사전 확인 후 처리, 태그 유실 리스크 회피)
- **`car-insurance-estimator.html`(사이트 내 노출 1위, 1,074회) 보험료 평균치 갱신**: $1,700-2,100 → $2,200-2,600 (2026년 최신 데이터, U.S. News/ValuePenguin 출처 명시) — 방치 정책 유지하되 정확성/신뢰도는 유지
- sitemap.xml(+2 URL, 73개), llms.txt("About This Site" 섹션 신규) 반영
- 커밋 `31ee7fc`, 51개 파일

### 7/12 세션 (3차): E-E-A-T 나머지 작업 — BreadcrumbList 스키마 + 출처 보강
- **중요 정정**: 웹 검색 결과 Google이 2026-05-07에 FAQ 리치 리절트를 완전히 폐지한 것 확인 (HowTo는 2023년에 이미 폐지). 2차 세션에서 "FAQ/HowTo 스키마 = CTR 개선 레버"라고 안내한 게 최신 정보 기준 틀림 → **FAQ/HowTo 스키마 작업 후보에서 제외**
- 대신 **BreadcrumbList 스키마**로 대체 진행 — Google이 여전히 지원하고 모바일 CTR 5~10% 개선 효과가 있다고 알려진 타입인데 사이트 전체 사용률 0%였음
- **블로그 44개 + 툴 21개 = 65개 페이지 전체**에 BreadcrumbList JSON-LD 일괄 삽입 (Home > Blog/Tools > 페이지명, 각 페이지 기존 canonical URL/title 재사용, python 스크립트로 안전하게 일괄 처리 후 130개 JSON-LD 블록 전체 유효성 검증)
- `tools/car-depreciation-calculator.html`의 "연간 15-25% 감가" 통계에 출처(KBB/Edmunds/iSeeCars) 추가
- `tools/car-maintenance-cost-calculator.html`은 이미 RepairPal/AAA 출처 명시돼 있어서 손 안 댐
- 커밋 `fa60353`, 66개 파일

### 7/13 세션: AdSense "가치가 별로 없는 콘텐츠" 정책 위반 대응 (전체 사이트 콘텐츠 점검)
- **트리거**: 7/11 AdSense가 사이트를 "가치가 별로 없는 콘텐츠(low value content)"로 플래그. 스크린샷 확인 후 즉시 전체 사이트 점검 지시받음.
- **진단**: 65개 페이지(블로그44+툴21) 전수 단어수 스캔. 블로그는 전부 900~2,400단어로 양호. **툴 21개 중 11개가 800단어 미만**으로 확인 — 특히 `car-loan-calculator.html`(사이트 내 순위 1위, 4.07위, 트래픽 최상위)이 317단어로 최악. 계산기 위젯 + 짧은 설명 3~4문단짜리 "실속 없는 유틸리티 페이지" 패턴이 원인으로 판단. 광고 밀도·중복 콘텐츠는 스캔 결과 문제 없음으로 배제.
- **조치**: 800단어 미만 툴 11개 전부를 900~1,040단어 수준으로 보강 (계산 공식/방법론 설명, 실제 숫자로 계산한 예시, 흔한 실수, 트레이드인/세금/신용점수 영향 등 엣지케이스 섹션 추가). `tools/index.html`도 인트로 문단 + 카테고리별 설명 추가 (451→650단어).
  - car-loan-calculator.html: 317 → 1042
  - car-early-payoff-calculator.html: 513 → 826
  - car-refinance-calculator.html: 514 → 807
  - car-total-cost-of-ownership-calculator.html: 587 → 940
  - car-down-payment-calculator.html: 621 → 940
  - car-trade-in-value-estimator.html: 662 → 919
  - gap-insurance-calculator.html: 664 → 945
  - biweekly-car-payment-calculator.html: 673 → 916
  - car-maintenance-cost-calculator.html: 679 → 885
  - fuel-cost-calculator.html: 746 → 971
  - negative-equity-rollover-calculator.html: 774 → 1011
- **부수적으로 발견한 오류 수정**: 콘텐츠 보강 과정에서 기존 예시 수치들을 실제 상환 공식으로 재검증하다가 오류 2건 발견해 수정함 — `car-refinance-calculator.html`(월 $80/총이자 $3,800 절감이라고 써있었는데 실제 계산은 월 $38/총이자 $1,800), `car-down-payment-calculator.html`(총이자 $2,400 절감이라고 써있었는데 실제는 $1,200). 새로 추가한 예시 수치도 전부 파이썬으로 실제 상환 공식 검증 후 게재.
- **검증**: 12개 파일 전체 div 태그 밸런스, JSON-LD 유효성, 내부링크 실존 여부를 스크립트로 확인 후 커밋 (작업 중 gap-insurance-calculator.html에서 str_replace로 닫는 div 하나가 실제로 유실되는 사고 발생 → 즉시 재확인 습관 덕분에 커밋 전 잡아냄, 규칙 7의 사례 재확인됨).
- sitemap.xml 12개 URL lastmod 갱신, dateModified(JSON-LD) 12개 파일 전체 갱신.
- 커밋 `6a38ed2`, 13개 파일. **결과: 800단어 미만 페이지 11개 → 0개, 사이트 전체 최저 단어수 807단어.**
- footer-links 반응형 오버플로우 버그도 같은 세션에서 추가로 발견/수정 (`flex-wrap` 누락, 커밋 `9107cd4`) — 콘텐츠 이슈와 무관한 별개 CSS 버그.
- **7/13 사용자가 AdSense 재검토(검토 요청) 버튼 직접 제출함 — 현재 심사 대기 중.** 심사 결과 나올 때까지 통상 며칠~1-2주 소요.

### 7/13 세션에서 갱신된 콘텐츠 볼륨 기준
- 65개 페이지 전체 800단어 이상. 블로그 900~2,442단어, 툴 807~1,163단어.
- 신규 툴/블로그 작성 시 최소 800단어, 가급적 900단어 이상을 목표로 할 것 (7/13 사건 이후 새 기준).

### 7/15 세션: 색인 미생성 원인 진단 + 내부링크 구조 보강 (AdSense 재검토 대기 중, 신규 콘텐츠 없이 진행)
- **AdSense 재검토 여전히 대기 중** (7/13 제출, 결과 안 나옴). 이번 세션 시작 시점 기준 상태 미확인 — 다음 세션 시작 시 먼저 확인할 것.
- **트리거**: 최신 GSC 리포트(7/15) 확인 결과 sitemap 73개 URL 중 실제 색인 16개, 미색인 55개("발견됨-크롤링대기" 53 + "크롤링됨-미생성" 2)로 지난 세션(7/12, 47개) 대비 오히려 악화. "새 도메인이라 정상"이라는 기존 결론을 재검증하라는 지시에 따라 원점에서 재조사.
- **재조사 방법**: sitemap 73개 vs GSC Performance에서 노출 1회 이상 있었던 16개 URL을 대조해 미색인 55개(정적 페이지 제외 시 블로그 24개 + 툴 다수)의 실제 목록을 확보. 이후 각 페이지의 git 최초 커밋일을 대조해 "아직 크롤링 대기 중이라 정상"인 케이스(7/6·7/10 게시분)와 "8~9주 지난 구관인데도 미색인"인 케이스(5/11~5/26 게시분, 이게 다수)를 분리.
- **가설 검증 1 — 템플릿/스팸성 중복 콘텐츠 여부**: 미색인 블로그 44개 전체의 도입부 문단을 전수 대조. 전부 서로 다른 통계·다른 서두로 작성돼 있어 find-replace형 양산 콘텐츠 패턴 없음 확인. 이 방향은 배제.
- **가설 검증 2 — 기술적 차단 여부**: robots.txt(Allow: / 정상), noindex 메타 태그(전체 없음), canonical 태그(전 페이지 자기 자신 참조, 중복 없음) 전수 확인 — 문제 없음. 7/12에 확인된 리디렉션 1건·대체 캐노니컬 1건은 호스팅 레벨 이슈로 재차 배제.
- **가설 검증 3 (채택) — 색인된 페이지로부터의 내부링크 결손**: 전체 사이트 73개 페이지의 href를 상대경로까지 정확히 정규화해서 "이미 색인된 16개 페이지"가 각 미색인 페이지로 몇 개의 링크를 보내는지 전수 계산. 결과: **색인된 페이지로부터 링크를 0개 받는 페이지 9개는 예외 없이 100% 미색인**. 반대로 3개 이상 받는 페이지는 대부분 색인됨. 이 상관관계는 웹서치로 교차 검증한 2026년 기준 최신 SEO 자료(Search Engine Journal의 John Mueller 인용 포함)와도 일치 — "이미 색인된 고권위 페이지發 contextual 내부링크가 discovered-currently-not-indexed 해소의 가장 확실한 레버"라는 게 정설로 재확인됨.
- **결론 및 조치**: 신규 콘텐츠 작성은 보류(크롤 신뢰만 더 분산시키는 역효과 우려, rule 9 적용). 대신 색인된 허브 페이지 7개(`car-loan-calculator`, `car-down-payment-calculator`, `how-much-car-can-i-afford`, `how-to-get-pre-approved-car-loan`, `what-is-good-interest-rate-car-loan`, `used-car-value-calculator`, `car-depreciation-calculator`)의 Related Guides 섹션에, 링크 0개였던 미색인 페이지 9개(`what-is-a-good-car-payment-per-month`, `how-to-get-out-of-a-car-lease-early`, `what-happens-when-car-loan-is-paid-off`, `how-long-does-it-take-to-pay-off-car-loan`, `how-much-does-car-maintenance-cost-per-year`, `what-is-cheapest-car-to-maintain`, `how-to-sell-car-privately-vs-trade-in`, `should-i-buy-or-lease-a-car`, `should-you-roll-negative-equity-into-a-new-car-loan`)를 주제 관련성 기준으로 배분 삽입. 9개 중 7개는 색인된 페이지로부터 2개씩, 2개는 1개씩 링크를 받도록 처리(작업 후 스크립트로 재검증 완료).
- **검증**: 7개 파일 전체 div/li 태그 밸런스 확인, JSON-LD 유효성 확인, 신규 삽입 링크 9개 전부 실제 파일 존재 확인(깨진 링크 없음), sitemap.xml XML 유효성 확인 완료.
- dateModified(JSON-LD) 7개 파일 갱신(2026-07-15), sitemap.xml 7개 URL lastmod 갱신.
- 커밋 `(해시는 push 후 기록)` — 7개 파일 변경.
- **⚠️ 다음 세션 필독**:
  1. AdSense 재검토 결과 먼저 확인.
  2. **(최종) 미색인 페이지 55개(정적 페이지 제외 50개) 전수 처리 완료.** 1차(0링크 9개) → 2차(1링크 23개 중 18개) → 3차(남은 1링크 5개, 자연스러운 연결점 재발굴해서 전부 처리) 순으로 3차례 반복 보강. **최종 결과: 미색인 50개 전부 색인된 페이지로부터 2개 이상 내부링크 확보(2개 41개, 3개 5개, 4개 4개), 0개·1개 링크는 0개.** 링크 실존 여부·중복 여부·태그 밸런스·JSON-LD 전부 스크립트로 최종 재검증 완료, 깨진 링크 없음.
  3. **재점검 과정에서 헛다리짚을 뻔한 사례**: `car-lease-vs-buy-calculator.html`을 246단어로 잘못 측정해서 "이것도 원인인가" 싶었는데, 추출 스크립트 버그였고 실제로는 1005단어로 정상이었음(재확인 후 폐기). 콘텐츠 분량 자체는 사이트 전체에서 문제 없는 것으로 재확인(최저 824단어).
  4. 이번 조치의 효과가 1~2주 후 Coverage 리포트에 반영되는지 다음 세션에서 먼저 확인할 것. 효과가 있으면(색인 개수 16→상승) 이 방법론이 확정되는 것이고, 효과가 없으면 "내부링크 결손" 가설도 기각하고 원점 재검토 필요.
  5. Related Guides 리스트에 항목을 추가할 때는 사이드바 리스트 삽입 방식(이번 세션)보다 본문 내 contextual 링크가 이론상 더 강한 시그널이라는 점 참고 — 리스트 삽입으로 효과가 부족하면 다음 단계로 본문 내 링크 삽입 고려.
  6. `car-loan-calculator.html`의 Related Guides가 이번 세션 두 차례 보강으로 8개→14개까지 늘어남 — 사이트 평균(5~8개)보다 확연히 김. 다음 세션에서 시각적으로 리스트가 과하게 길어 보이지 않는지 한 번 확인할 것(기능상 문제는 없으나 UX 관점에서 카드형 레이아웃으로 리팩터링을 고려할 수도 있음). `how-much-car-can-i-afford.html`(8→11), `tools/car-down-payment-calculator.html`(5→9), `tools/used-car-value-calculator.html`(5→10)도 같은 이유로 늘어났음 — 다음 세션에서 시각 확인 권장.

## 6-1. 7/17 세션: 색인 진행상황 확인(아직 미반영) + 롱테일 금리 쿼리 보강
- **AdSense 재검토 결과 여전히 미확인** — 이번 세션에서도 확인 안 됨, 다음 세션 시작 시 최우선으로 확인할 것.
- **Coverage 데이터**: 7/17 리포트도 7/10 데이터까지만 반영(항상 있는 1~2주 지연). 색인 16개/미색인 55개 그대로 — **7/15 내부링크 보강의 효과는 이번에도 판단 불가**. 최소 다음다음 세션(1~2주 후) 확인 필요.
- **Performance 데이터**: 여전히 16개 페이지, 클릭 0건 유지. 통계적으로 무의미한 수준 그대로(규칙 9).
- **신규 발견 — 쿼리 레벨 분석에서 롱테일 기회 확인**: "best/average car loan rates 2026 (excellent/good/strong/great credit)" 계열 쿼리 7개가 전부 17~20위(2페이지 끝, "거의 다 온" 구간)에 몰려있음. 담당 페이지는 `what-is-good-interest-rate-car-loan.html`.
- **원인 진단**: 웹서치로 Experian 원본 리포트 재확인 결과, 페이지가 Q4 2025 range 데이터("4.5-6.0%" 식)를 쓰고 있었고, 검색어에 실제로 쓰이는 "excellent/good/strong/fair credit" 같은 일상 표현이 페이지엔 "Super Prime/Prime" 전문용어로만 존재 — 검색 의도와 미세하게 어긋나 있었음. 경쟁 강도 자체는 Experian/Bankrate/LendingTree/U.S.News/Credit Karma급 대형 사이트가 많이 나오지만(보험 카테고리처럼 완전 독점은 아님), otdcheck.com/caralpha.org 같은 소형 사이트도 섞여서 상위권에 있는 걸 확인 — 완전히 승산 없는 영역은 아니라고 판단.
- **조치**: 신규 콘텐츠 대신 기존 페이지 보강 선택(7/15 내부링크 작업 이틀밖에 안 지나서 크롤 신뢰 회복 중인데 새 페이지 만들면 크롤 예산 분산 우려 — rule 9). Q1 2026 Experian 정확한 수치(Super Prime 4.55%/6.30% 등)로 표 갱신 + "everyday terms" 열 추가해서 전문용어·일상표현 병기 + 전국 평균 수치(6.39%/11.43%)도 최신화 + 상단에 "Quick answer" 콜아웃 박스 신규 추가(AI검색/스니펫 추출 대응, 기존 highlight-box 클래스 재사용해서 신규 CSS 없이 처리).
- **"car refinance pre approval" 쿼리(3.33위)는 판단 보류**: 노출 3회뿐이라 규칙 6에 따라 표본 부족으로 손대지 않음.
- **검증**: div/tr/table 태그 밸런스, JSON-LD 유효성, sitemap XML 유효성 전부 스크립트로 확인 완료. dateModified/sitemap lastmod 갱신.
- 커밋 `962af3a`, 2개 파일 (`blog/what-is-good-interest-rate-car-loan.html`, `sitemap.xml`).
- **⚠️ 다음 세션 필독**:
  1. AdSense 재검토 결과, 7/15 내부링크 보강 효과(색인 수 16→?), 이번 금리 페이지 보강 효과(17~20위→?) 전부 아직 미확인 상태 — 다음 세션에서 최소 2주 경과 후 재확인.
  2. **오늘 적용한 패턴("Quick answer" 콜아웃 + 검색어 실사용 표현 병기)은 다른 페이지에도 확장 적용할 만한 템플릿**임. 사용자가 "AI검색은 도메인 권위보단 콘텐츠 내용, 문제해결/비교분석이 유리하다"고 언급한 방향과 일치. 근거가 확실한 페이지(순위 데이터로 뒷받침되는 곳)부터 순차 확장할 것 — 65개 페이지 전체에 한 번에 적용하지 말고, 이번처럼 데이터 근거 있는 곳부터 하나씩.
  3. 이번 세션은 신규 콘텐츠 없이 종료 — 사용자가 신규도 검토해보라고 했지만, 조사 결과 새로 만들 가치가 검증된 롱테일 기회를 못 찾았고(기존 페이지들이 이미 잘 커버 중), 크롤 예산 우려도 있어서 보강으로 결론. 다음 세션에서 색인 회복이 확인되면 그때 신규 콘텐츠 재검토 여지 있음.

## 6-2. 7/17 세션(2차): 신규 콘텐츠 1건 + 미색인 페이지 콘텐츠 품질 재점검
- **사용자 피드백**: "신규 콘텐츠 너무 안 한 지 오래됐다, 롱테일 선점 필요" + "보강도 한 페이지만 하지 말고 확실하게" → 두 가지 다 대응. (바로 위 6-1 세션에서 "신규 콘텐츠 없이 종료"라고 결론 냈던 걸 사용자가 반려한 상황.)
- **미색인 페이지 콘텐츠 품질 재점검(보강 관련)**: 수익화 가치 높은 미색인 페이지 5개(`should-i-buy-or-lease-a-car`, `how-long-does-it-take-to-pay-off-car-loan`, `how-to-sell-car-privately-vs-trade-in`, `should-you-roll-negative-equity-into-a-new-car-loan`, `what-is-a-good-car-payment-per-month`) 콘텐츠 상태 전수 확인 → **전부 1,000~2,000단어, 비교표 1~2개, Side-by-Side 섹션까지 이미 갖춘 양호한 콘텐츠로 확인**. 콘텐츠 품질은 문제가 아니라는 7/15 진단이 재확인됨 — 억지로 더 손대지 않음(규칙 9, 이미 좋은 콘텐츠에 손대는 건 불필요한 리스크). **7/15에 이미 미색인 50개 전부 내부링크 보강 완료했다는 점을 사용자에게 명확히 재설명함** — 오늘 "한 페이지만" 한 건 그와 별개로 이미 색인된 페이지의 순위를 밀어올리는 다른 종류의 보강이었음.
- **신규 콘텐츠**: `blog/should-you-pay-cash-or-finance-a-car.html` — "현금 완납 vs 대출로 구매" 의사결정 가이드.
  - **중복 확인**: 기존 65개 전체 리스트 대조 결과, 리스vs구매(`should-i-buy-or-lease-a-car`)와 금리 자체(`what-is-good-interest-rate-car-loan`)는 있었지만 "현금이냐 대출이냐" 자체를 다루는 페이지는 없었음 — 진짜 갭 확인.
  - **경쟁강도 확인**: 웹서치 결과 KBB/Experian/CarEdge 같은 대형사이트와 Jalopnik/financetothetop.com 같은 중소 사이트가 섞여서 상위권 — 보험 카테고리처럼 완전 독점 구조 아님, 승산 있다고 판단.
  - **AI검색 대응 구조** (사용자가 이번에 요청한 방향): 상단 Quick answer 콜아웃 + Pros/Cons 비교표 3개 + Side-by-Side 요약표. 문제해결·비교분석 위주로 구성.
  - **수치 검증**: 모든 예시(6.39% Q1 2026 평균 신차금리로 $30k/60개월 상환, 4.0% HYSA로 5년 복리, 0% APR vs 리베이트 비교)는 파이썬으로 실제 공식 계산 후 게재. HYSA 금리는 Bankrate/Fortune 7월 데이터로 교차 확인(4-4.5% 상위권 확인 후 보수적으로 4.0% 사용).
  - 1,241단어 (900단어 이상 기준 충족).
  - **7/15 교훈 적용**: 발행 즉시 이미 색인된 페이지 3곳(홈페이지, `what-is-good-interest-rate-car-loan`, `car-down-payment-calculator`)에서 링크를 걸어서 0링크로 시작하지 않게 처리 — 다음에도 신규 페이지 만들 때 이 패턴 유지할 것.
  - 사이트 전체 반영: `blog/index.html`(Latest+Financing 섹션 둘 다), `index.html`(홈페이지 최신 3개 미리보기 갱신 — 가장 오래된 항목 하나 교체), `sitemap.xml`, `llms.txt`.
- **검증**: div/a 태그 밸런스, JSON-LD 유효성, 신규 페이지 포함 전체 내부링크 실존 여부, sitemap XML 유효성 스크립트로 전부 확인.
- 커밋 `6eeae82`, 7개 파일.
- **⚠️ 다음 세션 필독**:
  1. 이 신규 페이지도 색인 여부를 1~2주 후 확인 대상에 포함시킬 것 (다른 지표들과 함께).
  2. 사용자가 롱테일 선점을 계속 원하는 방향이므로, 색인 회복이 확인되면 다음 세션에 신규 콘텐츠 1~2개 정도 추가로 검토 — 단, 이번처럼 진짜 갭인지 매번 반드시 확인 후 진행.

## 6-3. 7/17 세션(3차): 신규 툴 1건 (사용자 지시로 경쟁 다소 있어도 진행)
- **사용자 판단**: "현금 vs 대출 계산기" 툴을 제안하면서 경쟁이 블로그보다 세다고 보고했는데, 사용자가 "롱테일 선점은 늦어질수록 불리하다"며 진행 지시 — 확인 후 바로 제작.
- **신규 툴**: `tools/cash-vs-finance-car-calculator.html` — 오늘 만든 블로그(`should-you-pay-cash-or-finance-a-car.html`)의 짝 계산기.
  - 계산 로직: 대출 상환식 + 투자 복리식을 파이썬으로 먼저 검증한 뒤 JS로 이식(기본값 시나리오 재검증 결과 블로그 글의 예시 수치와 정확히 일치 — 6.4%/4.0% 조합에서 대출+투자가 약 $1,495 유리, 12% 고금리 시나리오는 현금이 $3,410 유리). node로 JS 문법 오류 여부도 확인.
  - 804단어 (900단어 권장 기준엔 살짝 못 미치지만 800단어 하한 충족 — 계산기 위젯 비중이 큰 툴 페이지 특성상 기존 툴들도 800대 초반이 여럿 있어 정상 범위).
  - 오늘 만든 블로그와 강하게 상호링크: 블로그 "기회비용 계산" 섹션 바로 아래에 본문 내 CTA 버튼 추가(사이드바보다 강한 신호, 7/15 교훈 적용), 사이드바 Related Guides도 양쪽에 서로 추가.
  - **7/15 교훈 재적용**: 발행 즉시 색인된 페이지 3곳(홈페이지 툴 그리드, `car-down-payment-calculator`, `what-is-good-interest-rate-car-loan`)에서 링크 확보 — 0링크로 시작하지 않음.
  - 사이트 전체 반영: `tools/index.html`(Financing 섹션), `index.html`(툴 그리드 카드 추가 + "21+"→"22+" 스탯 카운터 2곳 갱신), `sitemap.xml`, `llms.txt`.
- **검증**: div/a/ul/li 태그 밸런스, JSON-LD 유효성, 사이트 전체 깨진 링크 0건, sitemap XML 유효성 전부 스크립트로 확인. JS 계산 로직은 파이썬 사전검증 + node 문법검증 이중 확인.
- 커밋 `005107b`, 8개 파일.
- **⚠️ 다음 세션 필독**:
  1. 이번 세션에서 만든 블로그 1개 + 툴 1개 모두 색인 여부를 1~2주 후 확인 대상에 포함. 사이트는 이제 블로그 45개 + 툴 22개 = 67개 페이지, sitemap 총 URL 75개.
  2. 툴 페이지 하단 "21+"였던 스탯이 "22+"로 바뀐 것도 화면 확인 대상에 포함하면 좋음(숫자만 바뀐 텍스트라 레이아웃 깨질 요소는 없음).

## 6-4. 7/17 세션(4차): 백로그 후보 2건, 같은 세션에서 바로 발행으로 전환
- 6-4 최초 버전에서는 "조사만 해두고 발행은 페이스 조절" 방침이었으나, 사용자가 "크롤 예산 걱정은 지금 사이트 규모(69페이지)엔 크게 해당 안 되는 얘기 아니냐"고 반박 — 맞는 지적이라 인정하고 **같은 세션에서 바로 발행**으로 전환. (크롤 예산 이슈는 통상 수천 페이지급 대형 사이트에 적용되는 개념이라 69페이지 사이트에는 과도한 걱정이었음.)
- **신규 블로그 2개 발행 완료**:
  - `blog/is-certified-pre-owned-worth-it.html` — CPO 프리미엄(\$1,000-3,000) 실제 상환 비교(8.77% Q1 2026 중고차 프라임 금리 기준 파이썬 검증), 1060단어. `used-car-value-calculator`, `car-trade-in-value-estimator`와 연결.
  - `blog/is-extended-car-warranty-worth-it.html` — 자가보험(self-insure) vs 워런티 구매 비교(4% APY 복리 파이썬 검증), 932단어. `car-maintenance-cost-calculator`와 연결.
  - 두 글 상호 링크 + `should-you-pay-cash-or-finance-a-car.html`과도 교차 링크(같은 세션 3차에서 만든 글).
- **7/15 교훈 재적용**: 각각 색인된 페이지 3곳에서 링크 확보(홈페이지 latest-3 미리보기 + 전용 허브 2곳씩 — CPO는 `used-car-value-calculator`/`how-to-check-car-history-before-buying`, 워런티는 `car-insurance-estimator`/`how-to-negotiate-car-price-at-dealership` — 후자는 F&I 오피스 워런티 업셀이라는 자연스러운 연결 고리로 선정).
- 사이트 전체 반영: `blog/index.html`(Latest + 각 카테고리 섹션), `index.html`(홈페이지 latest-3 전부 교체), `sitemap.xml`, `llms.txt`.
- **작업 중 실수 1건 발견·수정**: 홈페이지 latest-3 교체 편집 중 str_replace 경계 문제로 이전 3번째 카드의 잔여 마크업(고아 태그)이 남는 사고 발생 → 재검증 스크립트(div/a 태그 밸런스)로 커밋 전 즉시 발견해서 수정 (규칙 7 사례 재확인).
- **검증**: 태그밸런스/JSON-LD/사이트 전체 깨진링크 0건/sitemap 유효성/신규 페이지 참조횟수 전부 스크립트로 확인 완료.
- 커밋 `ab80787`, 10개 파일.
- **최종 결과**: 오늘 하루에 블로그 3개(cash-vs-finance, CPO, extended warranty) + 툴 1개(cash-vs-finance-calculator) 신규 발행. 사이트는 이제 블로그 47개 + 툴 22개 = 69개 페이지, sitemap 총 URL 77개.
- **⚠️ 다음 세션 필독**: 오늘 신규 발행한 4개 전부(블로그 3개+툴 1개) 색인 여부를 1~2주 후 확인 대상에 포함. 색인된 페이지 발 링크는 전부 3개씩 확보된 상태로 시작했으니, 7/15에 검증된 방법론이 맞다면 무리 없이 색인될 것으로 예상 — 안 되면 "3링크로도 부족하다"는 신호이므로 원점 재검토 필요.


## 6-5. 7/17 세션(5차): "Selling & Trade-In" 카테고리 신설 (사용자 지시, 롱테일 초기 선점)
- **배경**: 사용자가 "낱개 콘텐츠 하나 더 늘리기"가 아니라 "새 카테고리 추가"를 제안(헤더 내비게이션 얘기 아니라 블로그 태그 카테고리 얘기였음, 스크린샷으로 확인). "개수 픽스하지 말고 최대한, 100페이지도 환영"이라는 방향으로 승인.
- **카테고리 선정 근거**: 기존 블로그 태그 분포(Financing/Buying/Running Costs/Ownership/EV) 확인 결과, "판매/처분" 콘텐츠가 Buying·Ownership에 흩어져 있고 독립 카테고리가 없었음 — "내 차를 사는 것"과 "내 차를 처분하는 것"은 다른 의사결정이라 분리가 타당하다고 판단, 제안 후 승인받고 진행.
- **신규 4개 콘텐츠** (전부 웹서치로 경쟁강도 확인 + 기존 콘텐츠와 중복 확인 완료 후 작성, 900단어 내외):
  - `carmax-vs-carvana-which-pays-more.html` (957단어) — 기존 `how-to-sell-car-privately-vs-trade-in.html`에 2문단짜리 "third-party buyer" 언급이 있었지만 CarMax/Carvana를 묶어서만 다뤘음 → 이번 글은 각 회사 프로세스를 개별적으로 깊게 비교(감정방식, 페이오프 처리속도 차이 등)해서 중복 아님.
  - `how-to-price-car-for-private-sale.html` (896단어) — 기존 가치평가 계산기(`used-car-value-calculator`)와 다른 각도(가격 전략/네고 여지), 실제 검증된 예시표 포함.
  - `how-to-sell-car-with-loan-still-on-it.html` (874단어) — 기존 글에 100단어짜리 "You still owe money" 시나리오박스가 있었지만 이번 글은 10일 페이오프 견적, 리엔 해제, 사설 매매 시 에스크로 처리 등 훨씬 깊게 다뤄서 중복 아님.
  - `how-to-avoid-scams-selling-car-privately.html` (917단어) — 기존 `how-to-buy-used-car-without-getting-ripped-off.html`은 "구매자가 당하는 사기"였고 이번 글은 "판매자가 당하는 사기"라 반대 관점, 중복 아님.
- **기존 2개 재분류(콘텐츠 변경 없음, 태그만 정정)**: `how-to-sell-car-privately-vs-trade-in.html`(Buying→Selling), `when-to-trade-in-your-car.html`(Ownership→Selling) — 새 카테고리가 첫날부터 6개 항목으로 시작하도록.
- **7/15 교훈 재적용**: 신규 4개 전부 색인된 페이지 3곳씩 링크 확보(스크립트로 재검증 완료) — `used-car-value-calculator`(4개 전부), `car-depreciation-calculator`(2개), `how-much-car-can-i-afford`(2개), `how-to-check-car-history-before-buying`(1개), 홈페이지 latest-3(3개).
- **사이트 전체 반영**: `blog/index.html`(Latest 섹션 최상단 갱신 + 신규 "🤝 Selling & Trade-In" 카테고리 섹션 신설, 기존 2개 카드는 원래 섹션에서 제거하고 이동), `index.html`(홈페이지 latest-3 전부 교체), `sitemap.xml`(81개 URL), `llms.txt`(신규 "Selling & Trade-In" 섹션 신설, 기존 2개 항목 이동).
- **검증**: 태그밸런스(div/a/ul/li)·JSON-LD 유효성·사이트 전체 깨진링크(0건)·sitemap XML 유효성·신규 4개 전부 색인페이지 링크 3개씩 확보 여부를 전부 스크립트로 확인 완료.
- 커밋 `226f6f9`, 14개 파일.
- **최종 결과**: 사이트는 이제 블로그 51개 + 툴 22개 = 73개 페이지, sitemap 81개 URL. 오늘 하루 총 신규 발행: 블로그 7개(cash-vs-finance, CPO, extended warranty, CarMax vs Carvana, 가격책정, 대출차량판매, 사기예방) + 툴 1개(cash-vs-finance-calculator) = 8개.
- **⚠️ 다음 세션 필독**:
  1. 오늘 신규 발행한 8개 전부(+재분류 2개) 색인 여부를 1~2주 후 확인 대상에 포함. 특히 "Selling & Trade-In" 카테고리 전체(6개)가 하나의 신호 세트로 묶여서 움직이는지(전부 색인되거나 전부 안 되거나) 관찰하면 "카테고리 단위로 신뢰도가 쌓이는지" 여부에 대한 힌트가 될 수 있음.
  2. 사용자가 "카테고리를 늘리는 게 색인에 도움될 것"이라는 가설을 갖고 있음 — 다음 세션에서 색인 데이터로 이 가설이 맞는지 실제로 검증할 것. 맞으면 카테고리 확장을 계속할 근거가 되고, 안 맞으면(콘텐츠 양보다 역시 링크/권위가 핵심이라면) 방향을 다시 사용자와 논의할 것.
  3. `blog/index.html`의 Latest 섹션이 이제 13개 항목으로 늘어남(원래 11개 안팎이었음) — 다음 세션에서 시각적으로 너무 길어 보이지 않는지 확인 권장. 카드 그리드라 무한정 늘어나도 레이아웃 자체는 깨지지 않지만, UX 관점에서 "Latest"를 최근 N개로 캡핑하는 정책을 도입할지 사용자와 논의해볼 만함.
  4. 다른 카테고리(신규 운전자, 차종별 가이드 등)도 사용자가 관심 보이면 같은 방식(경쟁강도 확인 → 기존 콘텐츠 재분류 가능 여부 확인 → 4개 내외로 시작)으로 확장 가능.

## 6-6. 7/17 세션(6차): "Glossary" 신설 — Tools/Blog와 나란한 3번째 최상위 섹션
- **배경**: 6-5에서 만든 게 Blog 하위 카테고리인 걸 사용자가 확인하면서 "Tool/Blog 외의 것"을 원한다는 게 명확해짐 — 헤더 내비게이션(Tools|Blog|About)에 새 항목이 생기는 수준의 진짜 3번째 섹션을 요청.
- **방향 결정**: Glossary(용어사전)/State Guides(주별 가이드)/Reviews(차량 리뷰) 3개 옵션을 장단점과 함께 제시 → Reviews는 Edmunds/KBB급 완전 독점 + 사이트 정체성과 안 맞아 배제 추천, State Guides는 정확도 리스크+경쟁 문제로 2순위, Glossary를 1순위로 추천하고 승인받음.
- **콘텐츠 설계 방향 수정**: 사용자가 "용어별로 낱개 페이지 만들면 또 저가치 콘텐츠 문제(7/13 AdSense 플래그 재발 우려)"를 정확히 짚음 → 용어 하나=페이지 하나 대신 **카테고리별로 묶어서 페이지당 여러 용어**로 설계 변경. 결과적으로 4페이지(재무/구매/소유가치/판매) 전부 800단어 이상 확보.
- **신규 구조**: `/glossary/` 폴더 신설 — `index.html`(카테고리 랜딩), `financing-terms.html`(13개 용어, 825단어), `buying-terms.html`(10개 용어, 805단어), `ownership-value-terms.html`(9개 용어, 823단어), `selling-terms.html`(8개 용어, 812단어). 각 용어는 사전적 한 줄 정의가 아니라 맥락 설명(1~3문장) + 관련 있으면 기존 전체 가이드/계산기로 링크 — 그냥 정의만 나열하는 대신 사이트 내 기존 콘텐츠로 트래픽을 분산시키는 허브 역할도 겸함.
- **사이트 구조 변경 (중요, 전체 페이지 영향)**:
  - `assets/partials/header.html`에 "Glossary" 내비게이션 항목 추가 (Tools/Blog/**Glossary**/About) — 공유 파샬이라 전체 사이트에 자동 반영됨.
  - `assets/partials/footer.html`에도 Glossary 링크 추가 — 이 덕분에 **glossary/index.html은 사이트의 모든 페이지(색인된 16개 포함)에서 자동으로 링크를 받음**, 별도 작업 불필요.
  - `assets/js/components.js`의 `isToolPage` 판별 로직에 `/glossary/` 제외 조건 추가 — 안 했으면 글로서리 페이지에 엉뚱하게 "← All tools" 백링크가 뜰 뻔했음(배포 전 직접 발견하고 수정, 실제 사이트에 반영 안 됨).
- **7/15 교훈 적용**: 카테고리 페이지 4개(index 제외, index는 푸터로 이미 충분) 전부 색인된 페이지로부터 링크 2개씩 확보 — `financing-terms`(car-loan-calculator, how-to-get-pre-approved-car-loan), `buying-terms`(how-to-negotiate-car-price-at-dealership, how-to-check-car-history-before-buying), `ownership-value-terms`(car-depreciation-calculator, how-much-car-can-i-afford), `selling-terms`(used-car-value-calculator, car-insurance-estimator).
- **검증**: 태그밸런스(div/a/ul/li)·JSON-LD 유효성·헤더/푸터 파샬·`components.js` 문법(node로 검증)·사이트 전체 깨진링크(0건)·sitemap XML 유효성 전부 스크립트로 확인 완료.
- sitemap.xml(+5 URL, 86개), llms.txt(신규 "Glossary" 섹션) 반영.
- 커밋 `a41d617`, 18개 파일.
- **최종 결과**: 사이트는 이제 Tools(22) + Blog(51) + **Glossary(4, 신규)** = 77페이지 + 정적페이지, sitemap 86개 URL. 헤더 내비게이션이 Tools\|Blog\|About 3개에서 Tools\|Blog\|**Glossary**\|About 4개로 늘어남 — **오늘 세션 중 유일하게 사이트 전체 헤더/푸터에 영향을 준 변경**이라 다음 세션에서 반드시 화면으로 확인할 것.
- **⚠️ 다음 세션 필독**:
  1. **최우선**: 헤더 내비게이션에 "Glossary"가 정상적으로 뜨는지, 모바일 햄버거 메뉴에서도 정상 작동하는지 화면으로 직접 확인. 오늘 세션 중 유일한 사이트 전체(헤더/푸터) 변경이라 다른 신규 페이지 확인보다 우선순위 높음.
  2. 용어사전 4개 페이지도 색인 여부 확인 대상에 포함(1~2주 후).
  3. 사이트에 이제 **3개의 신규/확장 축**이 동시에 진행 중: (a) 기존 미색인 50개 링크 보강(7/15), (b) Selling & Trade-In 블로그 카테고리(7/17 5차), (c) Glossary 섹션(7/17 6차). 다음 색인 데이터 확인할 때 이 세 가지를 각각 분리해서 어떤 게 효과 있었는지 비교해볼 것 — 한꺼번에 너무 많이 바뀌어서 "무엇 때문에 좋아졌는지" 헷갈릴 수 있으니 이 기록을 참고할 것.
  4. Glossary도 사용자가 "확장 원한다"고 하면 같은 패턴(카테고리 묶음, 800단어 이상, 관련 가이드로 링크)으로 용어 추가 가능 — 예: EV 관련 용어, 보험 관련 용어(단, 보험은 이미 "방치 정책" 영역이라 우선순위 낮음).
  5. **(7차 추가)** Glossary 4페이지에 기술적 보강 완료: 용어 40개 전체 h2에 anchor id 추가(딥링크 가능) + DefinedTermSet JSON-LD에 hasDefinedTerm 배열로 용어 40개 개별 구조화 데이터 추가. 개별 용어 키워드 경쟁강도는 체크 안 함(Investopedia/NerdWallet급이 이미 장악, 개별 용어로 순위 경쟁은 비효율 판단) — 이건 신규 트래픽용이 아니라 검색엔진/AI검색이 페이지를 더 잘 파싱하게 하는 기술적 보강. 커밋 `a1d224f`.

## 6-7. 7/19 세션: Quick answer 템플릿 확장 보강 + 신규 콘텐츠 2건(0% APR vs 리베이트, 리스 바이아웃)

- **⚠️ 첨부파일 미수신**: 사용자가 서치콘솔 스크린샷을 첨부했다고 언급했으나 실제로는 업로드되지 않음(uploads 폴더 빈 상태로 확인). AdSense 재검토 결과도 여전히 미확인(7/13 제출 이후 계속). 이번 세션은 handover 7/17 시점의 마지막 확인된 GSC 데이터를 기준으로 판단해서 진행 — **다음 세션 시작 시 실제 GSC 스크린샷/자료 재요청 필요, AdSense 상태도 재확인 필요**.
- **작업 우선순위 판단 기준**: 사용자가 "AI검색은 도메인 권위보다 콘텐츠 내용, 문제해결/비교분석이 유리"라고 명시적으로 언급 → (1) 이미 순위가 검증된 최상위 페이지들에 AI검색 대응 보강(Quick answer 콜아웃) 확장 적용, (2) 신규 롱테일 갭 발굴 두 트랙으로 진행.

### 트랙 1 — Quick answer 콜아웃 확장 적용 (5개 페이지, 신규 콘텐츠 아님)
7/17-1차 세션에서 만든 "Quick answer" 패턴(문제해결형 요약 박스, highlight-box 재사용)이 사이트 최상위 랭킹 페이지들엔 적용 안 돼 있던 것을 발견 — grep으로 전수 확인 후 다음 5개에 확장 적용. **전부 본문에 이미 있는 검증된 수치를 파이썬으로 재검증해서 그대로 인용**(신규 수치 추측 없음):
- `tools/car-loan-calculator.html` (사이트 1위, 4.07위)
- `tools/car-down-payment-calculator.html` (7.75위)
- `tools/road-trip-cost-calculator.html` (7.44위)
- `blog/how-to-check-car-history-before-buying.html` (9.6위)
- `blog/how-to-negotiate-car-price-at-dealership.html` (27.5위)

각각 dateModified(JSON-LD)와 sitemap lastmod 갱신, 태그밸런스 스크립트로 재검증 완료.

### 트랙 2 — 롱테일 키워드 리서치 (웹서치로 경쟁강도 확인, 기존 콘텐츠 전수 대조)
아래 5개 후보를 조사했고, 3개는 기각·2개는 채택:
- ❌ **"credit union vs bank car loan"**: 개별 신협·은행들이 각자 자체 발행하는 초포화 주제(Broadview FCU, Solarity CU, Focus FCU 등 전부 동일한 글 발행) — 승산 없음, 기각.
- ❌ **"차량 압류(repossession)"**: CFPB·FTC(정부)·Upsolve·Justia(법률구조단체)가 독점 + YMYL 리스크 높고 계산기 사이트 정체성과 안 맞음 — 기각.
- ❌ **"gap insurance is it worth it"**: 보험 카테고리(기존에 "의도적 방치" 결정된 영역과 동일 성격) — 기각.
- ❌ **"trade-in 세금 크레딧"**: `tools/car-sales-tax-calculator.html`에 이미 2,253단어로 충분히 다뤄짐 — 중복 확인, 기각.
- ✅ **"0% APR financing vs cash rebate"**: Edmunds가 자체 계산기를 갖고 있지만(진짜 경쟁자), realcartips.com·mortgagecalculator.org·carleases.org 같은 소형 사이트도 섞여 있어 승산 있음. 기존 사이트에 "현금 vs 대출"(`should-you-pay-cash-or-finance-a-car`), "리파이낸스"(`car-refinance-calculator`)는 있지만 "0% APR vs 리베이트" 자체를 다루는 콘텐츠는 없음 — 진짜 갭 확인.
- ✅ **"리스 만료 시 바이아웃 여부"**: leaseend.com(전용 계산기 보유한 소형 특화 사이트)이 섞여 있어 승산 있음. 기존 `should-i-buy-or-lease-a-car`(초기 리스 vs 구매 결정)·`how-to-get-out-of-a-car-lease-early`(조기 해지)와 겹치지 않는 "만료 시점 바이아웃 여부" 진짜 갭 확인.

### 신규 콘텐츠 3건 (전부 900단어 이상 기준 충족, 파이썬/node로 수치·문법 이중 검증)
- **`tools/zero-percent-apr-vs-rebate-calculator.html`** (871단어, 신규 툴): 0% APR 노선과 리베이트+시중금리 노선을 동시 amortize해서 비교. 두 노선 다 표준 상환공식 사용, JS 로직을 node로 별도 재계산해서 본문 수치와 일치 확인.
- **`blog/zero-percent-apr-vs-cash-rebate-which-is-better.html`** (1,062단어, 신규 블로그, Financing 태그): 위 툴의 짝 콘텐츠. Quick answer 콜아웃 + Two Worked Examples + 비교표. **작업 중 발견한 실수**: Example 2의 이자 수치를 처음에 "$2,001"로 잘못 기재했다가 파이썬 재검증 과정에서 실제값 "$4,001"과 다른 것을 발견해 즉시 수정함(규칙 7 재확인 사례 — 발행 전 전수 재계산 습관이 실제로 오류를 잡아낸 케이스).
- **`blog/should-you-buy-out-your-car-lease.html`** (955단어, 신규 블로그, Buying 태그): 리스 바이아웃 여부를 "잔존가치 vs 시장가치" 비교로 판단하는 가이드. 신규 전용 계산기는 만들지 않고 기존 `car-loan-calculator`(바이아웃 대출 시)·`used-car-value-calculator`(시장가치 확인)로 연결(CPO worth-it 글이 신규 계산기 없이 기존 `used-car-value-calculator`와 연결된 패턴과 동일).

### 사이트 전체 반영
- **내부링크(7/15 교훈 재적용)**: 신규 3개 전부 이미 색인된 페이지로부터 링크 확보. 단, `car-loan-calculator`(Related Guides 15개)·`used-car-value-calculator`(18개)·`how-much-car-can-i-afford`(16개)는 이미 리스트가 길다고 7/17 세션에서 지적된 페이지라 **의도적으로 제외**하고, 상대적으로 짧은 페이지 위주로 배분: `what-is-good-interest-rate-car-loan`(10→11)·`car-down-payment-calculator`(13→14) → 0% APR 툴 / `how-to-negotiate-car-price-at-dealership`(7→8)·`how-to-get-pre-approved-car-loan`(12→14) → 0% APR 블로그 / `car-depreciation-calculator`(13→14)·`how-to-check-car-history-before-buying`(7→8)·`how-to-get-pre-approved-car-loan` → 리스 바이아웃 블로그. 신규 3개 전부 인바운드 링크 4개 이상(홈페이지 포함) 확보 완료, 스크립트로 재확인.
- **`blog/index.html` Latest 섹션 정리**: 신규 2개 추가 전 확인해보니 Latest가 이미 19개 항목까지 늘어나 있었음(7/17 5차 세션 예상치인 13개보다 훨씬 많음 — 그 뒤 세션들에서 계속 추가되며 누적된 것으로 보임). 사용자 지시 없이 큰 구조 변경은 하지 않되, "Latest"가 실제로 최신 항목만 보여주는 취지에 맞게 **6월 게재분(Updated 배지) 4개를 Latest 하이라이트에서만 제외**(카테고리 섹션에는 그대로 유지, 삭제 아님)하고 신규 2개를 최상단에 추가 — 최종 15개. **이건 제 판단으로 진행한 가벼운 정리라 다음 세션에서 사용자 확인 권장** (7/17 5차 세션에서 이미 "너무 길어지면 캡핑 정책 논의" 필요성이 언급된 바 있음).
- `blog/index.html` Financing/Buying 카테고리 섹션에도 신규 2개 각각 최상단 추가.
- `tools/index.html` Financing 섹션에 신규 툴 추가.
- `index.html`: 툴 그리드에 신규 카드 추가, "22+"→"23+" 스탯 2곳(Free tools, Tools available) 갱신, 홈페이지 최신 블로그 3개 미리보기를 신규 2개 + 기존 최신 1개(CarMax vs Carvana)로 교체.
- `sitemap.xml`: 신규 3개 URL 추가(89개), 보강 5개 페이지 lastmod 갱신.
- `llms.txt`: 신규 3개 항목 각 카테고리에 추가.
- **검증**: 태그밸런스(div/p/h1-3/ul/li/table/tr/th/td) 전체 스크립트 확인, JSON-LD 유효성 전체 확인, 사이트 전체 818개 href 전수 스캔(실제 깨진 링크 0건 — {{BASE}} 템플릿 플레이스홀더 관련 false positive 11건만 있었고 이는 header/footer partial이 JS로 처리되는 정상 패턴), sitemap XML 유효성(89 URL) 확인, 신규 3개 전부 인바운드 링크 4개 이상 확인. 전부 스크립트로 재확인 완료.
- **최종 결과**: 블로그 51→53개, 툴 22→23개, sitemap 86→89 URL.
- **⚠️ 다음 세션 필독**:
  1. **최우선**: 실제 서치콘솔 자료 재요청, AdSense 재검토 결과 재확인 — 둘 다 이번 세션에서도 확인 못 함.
  2. 오늘 신규 발행한 3개(0% APR 툴/블로그, 리스 바이아웃 블로그) 색인 여부 1~2주 후 확인 대상 포함.
  3. `blog/index.html` Latest 섹션에서 뺀 6월 게재분 4개(`how-to-get-out-of-a-car-lease-early`, `what-happens-when-car-loan-is-paid-off`, `best-time-of-year-to-buy-a-car`, `what-credit-score-do-you-need-to-buy-a-car`) — 카테고리 섹션엔 남아있어 사이트에서 사라진 건 아니지만, 이 판단(Latest는 최근 N개로 캡핑)에 대해 사용자 확인 받을 것. 동의하면 이후 세션에도 이 방식(신규 추가 시 가장 오래된 것부터 정리) 유지, 반대하면 원복.
  4. 트랙 2에서 기각한 3개 주제(신협 vs 은행, 압류, 갭보험 worth-it)는 향후에도 재검토 불필요 — 각각 이유가 구조적(초포화/YMYL/보험 방치정책)이라 시간이 지나도 안 바뀔 가능성 높음.

## 6-8. 7/19 세션 후속: 실제 GSC export 확인 + `how-much-car-can-i-afford.html` Quick answer 보강

- 사용자가 깜빡했던 실제 서치콘솔 export(Coverage + Performance zip)를 뒤늦게 전달 — 압축 해제해서 전수 확인함. 상세 수치는 위 5번 섹션에 전부 반영 완료.
- **핵심 결론**: 6-7 세션(같은 날 앞서 진행)의 판단 방향은 이 실제 데이터와 어긋나지 않음. 다만 실제 노출 데이터로 재확인하는 과정에서 **`how-much-car-can-i-afford.html`이 노출 110회로 사이트 전체 1위이고, 그 안의 "rules of thumb 2026" 쿼리 클러스터가 2~6위까지 나오는 확인된 사이트 최고 성과 페이지인데도 6-7 세션에서 Quick answer 보강 대상 5개에서 빠졌던 것**을 발견 → 이번에 추가로 보강함.
- `blog/how-much-car-can-i-afford.html`: 인트로 문단 바로 뒤(첫 H2 앞)에 Quick answer 콜아웃 추가. 이미 본문에 있던 20/4/10 규칙 + "$5,000/월 소득 → $500/월 상한" 예시를 그대로 재사용(새 수치 추측 없음), 태그밸런스·JSON-LD 검증 완료, dateModified·sitemap lastmod 갱신.
- **⚠️ 다음 세션 필독 추가**: 이 페이지 보강 효과는 다음 GSC 확인(최소 7/22 이후, Coverage 리포트 지연 감안) 때 "rules of thumb" 클러스터 순위·노출이 유지/개선됐는지로 판단할 것. 참고로 이 페이지는 노출 표본이 이미 110회로 사이트에서 가장 크기 때문에, 다른 소표본 페이지들과 달리 이번엔 순위 변화가 있다면 통계적으로 의미 있게 읽어도 됨(rule 6과 별개 취급).

## 6-9. 7/21 세션: 연방 EV 세금혜택 오류 정정(최우선) + 신규 EV 리스vs구매 블로그 + 코사이너 클러스터(블로그+툴)

- **작업 트리거**: 사용자가 일요일 주간 루틴을 앞당겨 진행 지시. 첨부 자료(보고서 개요 CSV + Coverage/Performance zip, 2026-07-21 export)로 시작.
- **GSC 재확인**: Coverage는 여전히 7/10 데이터까지만 반영(1~2주 지연 계속), **색인 생성됨 16개가 6/6부터 지금까지 7주 이상 정체 그대로** — 7/15 내부링크 보강의 효과는 이번에도 판단 불가(데이터 컷오프가 그 이전). Performance도 지난 세션(7/19)과 사실상 동일한 패턴(클릭 0, "car affordability rules of thumb 2026" 클러스터 2~4위 유지, 노출 표본 대부분 여전히 작음) — 새로운 액션 시그널 없음.
- **⚠️ 중대 발견 (이번 세션 최우선 작업으로 전환)**: 사이트 내 EV 관련 페이지 3개가 **이미 종료된 연방 EV 세금혜택을 여전히 유효한 것처럼 서술 중**이었음.
  - 웹서치로 IRS.gov 등 다수 독립 출처 교차검증 결과: $7,500(신차)/$4,000(중고) 연방 EV 세금혜택(30D/25E)과 리스 시 활용되던 상업용 크레딧 루프홀(45W)이 **2025년 7월 4일 서명된 One Big Beautiful Bill Act(OBBBA)로 2025년 9월 30일부로 전부 종료**됨(구매/계약+결제를 9/30 이전에 마친 경우만 Form 8936으로 예외 청구 가능). 대체 성격으로 **자동차 대출 이자공제**(연 $10,000 한도, 미국산 신차 한정, 2025~2028년 한시, 소득에 따라 phase-out) 신설됨. **홈 EV충전기 세액공제(Section 30C, 30%/$1,000 한도)도 2026년 6월 30일 종료** — 오늘(7/21) 기준 이미 지난 상태.
  - `blog/ev-tax-credit-2026.html` **전면 재작성**: 혜택 종료 사실, 유일한 예외조항, 리스 루프홀 종료, 실제 남은 혜택(대출이자공제/홈충전기 상태/주별 인센티브/제조사 자체 인센티브) 정리. 1,401단어.
  - `tools/gas-vs-ev-savings-calculator.html`: "연방 세금혜택이 가격차를 좁혀준다"는 구절 수정, 현재 남은 혜택으로 대체.
  - `blog/electric-vs-gas-car-true-cost.html`: **5년 총비용 예시를 크레딧 제외하고 파이썬으로 재계산 — 결론이 "EV가 $1,400 저렴"에서 "가스차가 약 $6,100 저렴"로 뒤바뀜**(같은 조건, 20,000mi/yr 고주행에서도 가스차가 여전히 ~$3,165 저렴, 15,000mi/yr·8년 보유 시에만 격차 ~$800로 근접). "누가 EV로 이득 보는가" 리스트도 "연방 세금혜택 대상자" 항목 제거하고 현실적 기준으로 교체. 홈충전기 세액공제(Section 30C) 만료 사실도 반영.
  - 사이트 전체에서 "$7,500"/"federal ev tax credit"/"clean vehicle credit" 언급 전수 재확인 — 위 3개 파일 외에는 전부 무관한 문맥(보험료, 주행거리 할인 기준 등)으로 확인, 추가 수정 불필요.
- **신규 블로그 1건 — `blog/ev-lease-vs-buy-2026.html`** (1,381단어, EV 태그): 위 세금혜택 정정과 직접 연결되는 시의성 있는 진짜 갭(리스 루프홀 종료로 리스vs구매 계산법 자체가 바뀜). **경쟁강도 확인**: 웹서치 결과 US News/Experian/Consumer Reports/NerdWallet급 대형사이트와 함께 thechargeport.com 같은 소형 EV 전용 계산기 사이트도 상위권에 섞여 있어 승산 있다고 판단. 기존 `should-i-buy-or-lease-a-car.html`(일반 차량, EV 언급 전무 확인)과 겹치지 않는 EV 특화 콘텐츠. 구매측 수치는 파이썬 상환공식으로 검증, 리스측은 가상의 money factor/잔존율을 지어내는 대신 **Experian의 실제 발표 통계(리스가 평균 $88~175/월 저렴)**를 인용해 과장된 정밀도를 피함.
- **신규 클러스터 — 코사이너(공동서명)**: 사이트 전체 검색 결과 코사이너 관련 콘텐츠 전무 확인(진짜 갭). **경쟁강도 확인**: LendingTree/Bankrate 등 대형 매체와 함께 소형 계산기 사이트도 혼재해 승산 있다고 판단.
  - `tools/auto-loan-cosigner-calculator.html` (1,077단어): 솔로 APR vs 코사인 APR 상환 비교. 파이썬으로 사전 검증 후 JS 이식, node로 문법 검증.
  - `blog/do-you-need-a-cosigner-for-a-car-loan.html` (1,105단어, Financing 태그): 코사이너의 실제 절감액(예시 2건, 파이썬 검증) + 코사이너가 지는 실제 리스크(전액 법적 책임, 신용보고서 반영, 제거의 어려움) 균형 있게 서술.
- **기각한 후보 4건 (경쟁강도/적합성 문제로)**:
  - ❌ 신용 없는 첫차 구매자: BHPH 딜러·서브프라임 렌더 리드젠 사이트로 완전 포화, YMYL 성격도 있어 기존에 기각된 "신협 vs 은행"과 동일 구조 판단.
  - ❌ 코사이너 제거 방법: JD Power/Experian/LendingTree/Bankrate급 대형 금융매체가 완전 독점 — "권위도 문제로 콘텐츠로 해결 안 되는" 기존 판단 사례(`how-to-get-pre-approved-car-loan`)와 동일 패턴.
  - ❌ 신차 vs 중고차 총비용 비교: 웹서치 결과 ampauto.io/carcostbreakdown.com/wealthvieu.com/digitalcalculator.info 등 **우리와 동급인 소형 계산기 사이트들이 이미 여러 개 이 주제를 선점**해 과포화 — 신규 진입 실익 낮다고 판단.
  - ❌ EV 홈충전기 설치비용: 홈 임프루브먼트/전기공사 소형 사이트(usecalcpro.com, ibelectric.com 등)로 과포화 + 사이트 정체성(자동차 금융 계산기)과 결이 다른 주제라 배제.
- **내부링크(7/15 교훈 재적용)**: 신규 3개 페이지 전부 기존 페이지에서 링크 확보 — `should-i-buy-or-lease-a-car`·`how-to-negotiate-car-price-at-dealership`(EV 리스vs구매), `car-refinance-calculator`·`how-to-refinance-a-car-loan`(코사이너), 홈페이지 최신 3개 미리보기·툴 그리드(둘 다). 스크립트로 재확인한 인바운드 링크 수: `ev-lease-vs-buy-2026`(9), `do-you-need-a-cosigner`(5), `auto-loan-cosigner-calculator`(6), `ev-tax-credit-2026`(10, 정정 후 기존 링크 유지).
- **사이트 전체 반영**: `blog/index.html`(Latest + EV/Financing 카테고리 섹션), `tools/index.html`(Financing 섹션), `index.html`(latest-3, 툴 그리드, 스탯 "23+"→"24+" 2곳), `sitemap.xml`(+3 URL, 92개, 정정 3개+링크 추가 4개 파일 lastmod 갱신), `llms.txt`(신규 항목 추가, EV 세금혜택 설명 정정).
- **검증**: div/p/ul/li/a/table/tr/td/th 태그밸런스, JSON-LD 유효성, sitemap XML 유효성을 스크립트로 전체 재확인. **사이트 전체 .html 링크 전수 스캔 — 깨진 링크 0건** 확인.
- 커밋 `ea1a870`, 15개 파일 (신규 3 + 수정 12).
- **최종 결과**: 블로그 51→53개, 툴 23→24개, sitemap 89→92 URL.
- **⚠️ 다음 세션 필독**:
  1. **AdSense 재검토 결과 여전히 미확인** — 7/13 제출 이후 계속 확인 안 됨, 다음 세션 최우선으로 확인할 것.
  2. 색인 생성 수(16개, 7주 정체)가 이번에도 최신 데이터로 확인 안 됨 — Coverage 리포트 지연이 계속 1~2주라 다음다음 세션쯤 봐야 함. 7/15 내부링크 보강 효과 판단이 계속 미뤄지고 있다는 점 인지할 것.
  3. 오늘 신규 발행 3개(EV 리스vs구매, 코사이너 블로그·툴) + 전면 재작성 1개(ev-tax-credit-2026) 전부 색인 여부 확인 대상에 포함.
  4. **오늘 발견한 "이미 종료된 혜택을 유효한 것처럼 서술" 패턴은 EV 세금혜택에 국한되지 않을 수 있음** — 다음 세션에서 여유 있으면 다른 시효성 있는 법/제도 언급(예: 주별 세율, 신용점수 기준, 인플레이션 관련 수치)이 있는 페이지들도 최신성 재확인 가치 있음. AdSense 저가치 콘텐츠 플래그(7/13)의 재발을 막는 차원에서도 정확성 점검은 지속 우선순위로 둘 만함.
  5. EV 카테고리가 이제 4개(electric-vs-gas, ev-lease-vs-buy, how-much-does-ev-cost-to-charge, ev-tax-credit)로 늘어남 — Selling/Glossary처럼 별도 카테고리로 분리할 만큼 커졌는지는 아직 판단 보류.
  6. 코사이너 관련 후속 콘텐츠(코사이너 제거 방법 등)는 대형 금융매체 독점 확인됨 — 향후에도 재검토 불필요, 구조적 이유(권위도 격차)라 시간 지나도 안 바뀔 가능성 높음.


- ~~FAQPage/HowTo 구조화 데이터~~ — **2026-05-07 Google이 FAQ 리치 리절트 완전 폐지 확인, 후보에서 제외됨** (7/12 3차 세션에서 정정)
- 통계치 들어가는 나머지 페이지(유지비 외 다른 페이지들)의 출처 표기 추가 확대 여지는 남아있음 — 이번엔 최고 트래픽 페이지 1개 + 감가상각 계산기만 처리

negative-equity/LTV/bi-weekly 클러스터(7/6·7/10 게시)의 색인·노출 여부 1~2주 후 재확인 필요
- 색인 생성 수가 7/6~7/10 보강분 이후 실제로 늘었는지 Coverage 리포트로 확인 (지연 감안, 최소 2주 후)
- `how-to-get-pre-approved-car-loan.html`처럼 "콘텐츠는 완벽한데 권위도 때문에 순위 안 나오는" 페이지들은 콘텐츠 작업 대신 **백링크/외부 채널 확대**가 근본 해법일 가능성 — 아직 미착수 영역 (단, 7/12 세션에서 "백링크는 이미 어느정도 있다"는 피드백 있었음, 우선순위 아님)

## 6-10. 7/22 세션: 광범위 키워드 리서치(3라운드) → 신규 클러스터 4개 + 신규 카테고리 1개 + 보강 1개 발행

- **작업 트리거**: 사용자가 "오늘은 신규를 좀 해볼까" 하며 순수 리서치부터 시작 지시. "바로 작업하지 말고 정리만" → 이후 세 차례에 걸쳐 "더 깊게 파봐", "클러스터끼리 연결해서 찾아봐", "신규 카테고리에서 또 파생 없는지" 요청받아 총 3라운드 리서치 진행 후 승인받고 실행.
- **리서치 방법론**: 1라운드(광범위 키워드 브레인스토밍+경쟁강도 확인) → 2라운드(1라운드에서 찾은 것들의 파생/유사 롱테일 재탐색 + 기각 항목 재검토) → 3라운드(신규 클러스터끼리 교차 조합 + 신규 카테고리 자체 확장 가능성 탐색). 총 20개 이상의 후보 키워드를 웹서치로 실제 경쟁사 문서수/퀄리티 확인 후 최종 4개 클러스터로 압축.
- **최종 승인된 신규 클러스터 4개 + 보강 1개**를 이번 세션에 전부 발행 완료 (수치 검증 → 작성 → 사이트 반영 → 검증 → 커밋/푸시까지 원샷 진행, 사용자가 "애드센스 심사 중이니 퀄리티 있게" 명시적으로 강조함).

### 신규 클러스터 1 — 카 서브스크립션 vs 리스 vs 구매
- `tools/car-subscription-vs-lease-vs-buy-calculator.html` + `blog/is-a-car-subscription-worth-it.html`
- 3자 실비용(보험+유지비 포함) 비교 계산기. 리스/서브스크립션 쪽은 가상의 money factor를 지어내는 대신 **실제 입력값(직접 견적 입력) 방식** 유지(기존 `car-lease-vs-buy-calculator.html`와 동일 컨벤션).
- **파이썬 검증 중 발견한 중요한 점**: 36개월 기준 예시 수치를 돌려보니 "구매가 장기적으로 항상 저렴하다"는 통념과 달리 **보조금 낀 리스가 구매보다 저렴하게 나옴**(리스는 감가상각분만 파이낸싱하기 때문) — 처음 작성했던 "퀵앤서"와 "예시 문단"이 이 계산 결과와 모순되길래 **과장 주장을 걷어내고 계산기 실제 출력과 일치하도록 카피 전면 수정**함. (품질 관리 차원에서 중요한 케이스로 기록)

### 신규 클러스터 2 — 2026 관세 영향 계산기
- `tools/car-tariff-impact-calculator.html` + `blog/how-do-tariffs-affect-your-car-payment-2026.html`
- VIN 첫 글자(국제 ISO 3779 WMI 표준) → 조립국 판정 → 국가별 관세 영향 추정치(Cox Automotive/AEG/JPMorgan 2026 리포트 출처) → 대출 상환액 재계산.
- **리서치로 확인된 사실**: "지금 사야 하나" 식 일반론은 KBB/Experian/CarEdge/AAA/딜러블로그로 완전 포화 — 반드시 "내 VIN + 내 대출액 기준 계산"이라는 좁은 각도만 유지해야 승산 있음(3라운드 교차탐색에서도 이 결론 재확인됨).
- **강한 디스클레이머 포함**: 국가별 수치는 전국 평균 추정치일 뿐 개별 차량 정확한 수치 아님, USMCA 재검토 진행 중이라 캐나다/멕시코 조립 차량 수치는 특히 변동 가능성 명시.

### 신규 클러스터 3 — 라이드셰어/긱워커 (신규 카테고리 "🚕 Gig & Rideshare" 신설)
- `tools/rideshare-car-cost-per-mile-calculator.html` + `blog/should-you-buy-a-car-for-uber-lyft-2026.html`
- **신규 카테고리를 만든 이유**: 3라운드 교차탐색 결과 이 클러스터만 유일하게 "개인 소비자"가 아닌 "소득창출용 차량 구매자"라는 완전히 다른 오디언스를 대상으로 함 — blog/index.html과 tools/index.html 양쪽에 "🚕 Gig & Rideshare" 카테고리 신설.
- buy/rent/lease 3자 비교, **리스 마일리지 초과료를 명시적으로 반영**(연 1만~1.2만 마일 캡 vs 풀타임 드라이버 실제 주행거리 3.5만~4.5만 마일 — 초과료 포함하면 리스가 가장 비싸짐, 파이썬+node로 재검증: buy $0.30/mi, rent $0.43/mi, lease $0.445/mi).
- **저경쟁 앵글로 확인된 부분**: 오토론 약관의 "영업용 사용 금지" 조항 — 우버/리프트로 돈 벌다가 대출 계약 위반이 될 수 있다는 파이낸싱 리스크는 검색 결과 autoloanrate.com/finhy.com 단 2곳만 다루고, 나머지는 전부 "보험" 얘기만 함. 이 각도를 블로그 핵심 섹션으로 반영.
- **신규 카테고리 자체 확장 시도는 전부 기각**: Turo 호스팅(수익화)은 Turo 공식 계산기+ROI 전용툴(rentscout.io)까지 있어 포화, Section 179 사업용 차량 세금공제는 section179.org(원출처, 자체 계산기 보유)가 이미 장악 — "Gig & Rideshare"는 이번 1세트로 시작, 무리한 확장 자제.

### 신규 클러스터 4 — 부부 공동명의(Joint) 오토론 vs 코사이너
- `blog/joint-auto-loan-vs-cosigner.html` — 7/21 세션에서 만든 코사이너 클러스터의 자연스러운 후속 확장.
- 이혼 시 조인트론 제거 관련 파생은 이번에 재확인 결과 RateGenius(2건)/RefiJet/CarsDirect/로펌 등으로 포화 확인 — 별도 페이지 대신 본문 내 짧은 리스크 섹션으로만 처리.

### 보강 1건 — 신규 자동차 대출 이자공제($10,000, OBBBA, 2025-2028) 반영
- 단독 신규 페이지는 기각(TurboTax/H&R Block/Jackson Hewitt/TaxAct + 니치 계산기 2개까지 이미 포화 확인) — 대신 **기존 3개 페이지에 단락 추가**: `tools/car-loan-calculator.html`, `blog/should-you-pay-cash-or-finance-a-car.html`, `blog/how-much-car-can-i-afford.html`.

### 이번 세션에서 리서치 후 최종 기각한 항목 (총 20개 이상, 사유는 커밋 메시지와 이전 대화 로그 참고)
84개월 대출(기존 72개월 글 자기잠식 우려), EV배터리 교체비용(10개+ 페이지 포화), 개인대출vs오토론(니치 계산기까지 존재), HELOC vs오토론, 하이브리드vsPHEVvsEV(Recharged 독점), 관세→중고차리플이펙트, 긱워커 마일리지세금공제(8개+ 포화), 서브스크립션 리스팅형, 주별판매세없는곳(기존 툴에 이미 있음), Repair vs Replace(계산기까지 이미 존재), 차색깔리세일, 가족증여/타이틀이전, 온라인구매(Carvana 특정브랜드), 관세×EV배터리광물(정책저널리즘 장르 불일치), EV트레이드인(Recharged 2건 선점), 이혼+조인트론제거(RateGenius 등 포화), Turo호스팅수익(공식계산기 존재), Section179사업용차량공제(원출처 사이트 장악), Turo vs Zipcar단기렌탈(장르 불일치).

### 사이트 전체 반영 내역
- `blog/index.html`: 신규 카테고리 "Gig & Rideshare" 섹션 신설, Buying/Financing 카테고리에 신규 4건 추가, Latest 섹션 최상단 갱신(현재 21개 항목 — 다음 세션에서 정리 검토 여지 있음, 7/19 세션에서 논의된 "오래된 것부터 트리밍" 방식 적용 안 함, 이번엔 그대로 둠).
- `tools/index.html`: 신규 카테고리 "Gig & Rideshare" 섹션 신설(라이드셰어 계산기), Financing 카테고리에 관세/서브스크립션 계산기 추가.
- `index.html`: 홈페이지 최신 블로그 미리보기 3개 전면 교체, 툴 그리드 카드 3개 추가, 스탯 카운터 "24+"→"27+" 2곳.
- `sitemap.xml`: 신규 URL 7개 추가(99개), 보강 3개 + 링크 추가 7개 = 총 10개 파일 lastmod 갱신.
- `llms.txt`: Tools/Buying/Financing 섹션에 신규 항목 추가, 신규 "Guides: Gig & Rideshare" 섹션 신설.
- **내부링크(7/15 교훈 재적용)**: 7개 기존 페이지(best-time-of-year-to-buy-a-car, car-lease-vs-buy-calculator, car-affordability-calculator, car-refinance-calculator 등)에서 신규 콘텐츠로 링크 추가. 스크립트로 재확인한 인바운드 링크 수: joint-auto-loan-vs-cosigner(3), car-subscription-vs-lease-vs-buy-calculator(6), is-a-car-subscription-worth-it(4), car-tariff-impact-calculator(4), how-do-tariffs-affect-your-car-payment-2026(5), rideshare-car-cost-per-mile-calculator(5), should-you-buy-a-car-for-uber-lyft-2026(4).

### 검증
- 전체 신규/변경 파일: div/p/ul/li/a/table/tr/td/th/select/option 태그밸런스, JSON-LD 유효성 스크립트로 확인.
- 신규 계산기 3개: JS 문법 node -c로 검증 + 파이썬/node로 실제 로직 재실행하여 카피 문구와 계산 결과 일치 재확인(특히 서브스크립션 계산기는 카피 수정까지 발생).
- sitemap.xml 유효성(99 URL), 사이트 전체 .html 링크 전수 스캔(깨진 링크 0건) 확인.
- 커밋 `7e04dd0`, 19개 파일 (신규 7 + 수정 12).
- **최종 결과**: 블로그 55→59개, 툴 24→27개, sitemap 92→99 URL, 카테고리 6→7개(Gig & Rideshare 신설).

### ⚠️ 다음 세션 필독
1. **AdSense 재검토 결과 여전히 미확인** — 7/13 제출 이후 계속 확인 안 됨, 다음 세션 최우선.
2. 오늘 신규 발행 7개 + 보강 3개 + 링크만 추가한 7개, 총 17개 파일의 색인 여부를 향후 GSC 확인 시 포함해서 볼 것.
3. blog/index.html Latest 섹션이 21개 항목으로 길어짐 — 트리밍 여부 사용자 확인 필요(7/19 세션에서 한 번 제안했다가 보류된 사안, 이번엔 손 안 댐).
4. **신규 카테고리 "Gig & Rideshare"는 현재 1세트(블로그+툴)만 있음** — 이 카테고리 확장 시도(Turo 호스팅, Section 179)는 이번에 전부 포화로 기각했으니 향후에도 무리하게 확장하지 말 것. 다만 완전히 새로운 긱워커 앵글(예: 다른 배달앱, 새로운 플랫폼 인센티브 변화)이 생기면 재검토 가치는 있음.
5. 관세 계산기의 국가별 추정 범위는 2026년 7월 시점 리서치 기준 — 특히 USMCA 재검토가 진행 중이라 캐나다/멕시코 조립 차량 관련 수치는 몇 달 내 실제로 바뀔 수 있음, 분기별로 재확인 권장.
6. 서브스크립션 계산기의 "quick answer" 카피는 이번에 실제 계산 결과에 맞춰 신중하게 수정함 — 향후 계산기 기본값(디폴트 입력값)을 바꾸는 경우, 카피에 있는 워크드 이그잼플 수치도 반드시 재검증할 것(이번처럼 계산기 출력과 카피 문구가 모순되지 않도록).
7. **7/22 세션 후속: UI 정렬 버그 수정** — 사용자가 스크린샷으로 `rideshare-car-cost-per-mile-calculator.html`의 "Your Driving Profile" 공유입력 행(4컬럼)이 데스크톱/모바일 둘 다 라벨 줄바꿈 길이가 달라 인풋박스가 삐뚤어져 보인다고 지적. 원인: 각 필드가 독립된 flex column이라 라벨이 1줄/2줄로 다르게 wrap되면 같은 행의 인풋 시작 높이가 달라짐. `.shared-grid label`에 `min-height`(2줄 분량)+`align-items:flex-end`로 라벨 높이를 통일해서 수정. **같은 패턴이 `car-subscription-vs-lease-vs-buy-calculator.html`의 "Shared Costs" 3컬럼 행에도 있어서 동일하게 수정**(`.shared-costs-row` 클래스 추가). 이번에 만든 계산기 3개 전체 재검사 결과 이 두 곳 외에는 동일 패턴 없음(다른 계산기들은 카드가 독립적으로 세로 스택되는 구조라 이 문제 자체가 발생 안 함). **다음에 "여러 필드가 한 행을 공유하는" 새 계산기 UI를 만들 때는 라벨 길이 편차를 미리 고려해서 이 min-height 패턴을 처음부터 적용할 것.** 커밋 `1148230`.


- 25개 사이트 등록 완료, footer 뱃지 6개 (NewTool, FoundrList, Fazier, Findly.tools, twelve.tools, PitchWall)
- **사용자가 총 11개 사이트를 운영 중** (autocalchub 포함). 필요시 본인 소유 다른 사이트에서 autocalchub로 상호링크 가능 — 7/15 세션에서 언급됨, **아직 착수 안 함, 지금 우선순위 아니라고 사용자가 명시적으로 보류함**. 다음에 백링크 관련 작업할 때 이 옵션 먼저 검토할 것. 단, 진행 시 유의점: (1) 상호링크가 명백히 기계적/전면적이면 Google 링크 스킴으로 인식될 리스크 있음 — 문맥상 자연스러운 곳에만 소량으로. (2) 나머지 10개 사이트가 뭔지, 주제가 얼마나 관련 있는지 다음 세션에서 먼저 파악 필요(사용자에게 목록 요청).

## 6-11. 7/27 세션 (일요일 주간 루틴 앞당김): EV 등록세 신규글+보강, 리스 테이크오버 신규 블로그+계산기

- **⚠️ 첨부파일 미수신**: 사용자가 서치콘솔+애널리틱스 자료를 첨부했다고 언급했으나 uploads 폴더 확인 결과 실제로는 업로드되지 않음 (7/19 세션과 동일 패턴, 이번이 두 번째). AdSense 재검토 결과도 여전히 미확인(7/13 제출 이후 계속). 이번 세션은 handover 7/21~7/22 시점의 마지막 확인된 GSC 데이터를 기준으로 판단해서 진행 — **다음 세션 시작 시 실제 GSC 자료 재요청 필요, AdSense 상태도 계속 재확인 필요**.
- **작업 우선순위 판단 기준**: 사용자가 "AI검색은 도메인 권위보다 콘텐츠 내용, 문제해결/비교분석이 유리"라고 재차 강조 + 애드센스 수익화(트래픽/클릭) 관점 우선순위 지시 → 리서치로 확인한 진짜 갭 위주로 문제해결/비교분석 구조 콘텐츠 작성.

### 리서치 (총 8개 후보 웹서치로 경쟁강도 확인, 6개 기각·2개 채택)
- ❌ **차량수당(Car Allowance) vs 마일리지 상환**: MileIQ/CompanyMileage/mBurse/Cardata/Timeero/TripLog 등 B2B 마일리지 추적 SaaS 업체들이 완전 장악 + 오디언스도 "개인 차량 구매자"가 아닌 "회사 정책 설계자" 위주라 사이트 성격과 불일치 — 기각.
- ❌ **리파이낸싱 없이 페이먼트 낮추기**: Bankrate/LendingTree/Experian/Kiplinger/Yahoo Finance급 대형 금융매체가 상위 완전 독점 — 기각.
- ❌ **벌룬페이먼트 자동차 대출**: SoFi/LendingTree/Motley Fool(fool.com)/Car and Driver 등 대형 사이트 위주 — 기각.
- ❌ **긱워커 1099 소득 대출승인**: Miramar Car Center/Dallas Lease Returns/Credit Acceptance/Auto Hive Direct 등 서브프라임 딜러 리드젠 사이트로 완전 포화(기존 "BHPH/신협vs은행" 기각 사례와 동일 구조) — 기각.
- ❌ **오토론 조기상환 페널티**: `tools/car-early-payoff-calculator.html`과 `blog/how-does-car-loan-interest-work.html`(Rule of 78s/precomputed interest 섹션)에 이미 충분히 다뤄짐 확인 — 중복, 기각.
- ❌ **리빌트/살비지 타이틀 파이낸싱**: `blog/is-it-worth-buying-car-with-rebuilt-title.html`에 "Financing a Rebuilt Title" 섹션으로 이미 다뤄짐 확인 — 중복, 기각.
- ✅ **EV 주별 등록세**: freedomforallamericans.org/SlashGear/costtocharge.com(소형 EV 계산기 사이트)/vehicletaxcalculator.com 등 소형 사이트 위주 + 정부 1차 출처(afdc.energy.gov) 혼재, NerdWallet급 대형매체 없음 — 채택. 사이트 내 기존 EV 콘텐츠 4건(electric-vs-gas/ev-lease-vs-buy/ev-charging/ev-tax-credit) 전수 확인 결과 등록세 언급 전무 — 진짜 갭 확인.
- ✅ **리스 테이크오버(취득자 관점)**: eautolease.com/capitalmotorcars.com/rusnakcars.com/drivespitzercdjr.com 등 개별 딜러 블로그 + lexingtonlaw.com 위주, 대형 금융매체 없음 — 채택. 기존 `how-to-get-out-of-a-car-lease-early.html`은 "양도자(세입자가 나가고 싶은 경우)" 관점만 다루고 "취득자(남의 리스를 넘겨받는 게 유리한지)" 관점은 전무 확인 — 차별화된 진짜 갭.

### 신규 블로그 1 — EV 주별 등록세
- `blog/ev-registration-fees-by-state-2026.html` (EV 태그, 약 950단어)
- 41개 주가 EV에 추가 연간 등록세 부과(전국 중앙값 $150/년), 미시간 $267~367/년으로 확인된 최고 수준, 펜실베이니아/텍사스 등 주별 표
- PHEV 차등부과(미시간 기준 EV의 절반 수준), 텍사스/뉴저지 등 일부 주는 신규등록 시 2~4년치를 한 번에 선납 청구하는 구조 등 문제해결형 콘텐츠로 구성
- Related Guides로 electric-vs-gas-car-true-cost/ev-tax-credit-2026/TCO계산기/gas-vs-ev계산기 연결

### 신규 블로그 2 — 리스 테이크오버(취득자 관점)
- `blog/is-a-lease-takeover-a-good-deal.html` (Buying 태그, 약 1,050단어)
- 총비용 비교 프레임 제시: (이관수수료 + 잔여 개월수×페이먼트) vs (신규리스 취득수수료+계약금+동일기간 페이먼트) — 월 페이먼트만 비교하는 흔한 실수를 지적하는 구조
- 주행거리 잔여량/마모 상태 점검, 리스사별 이관 허용 여부(기존 `how-to-get-out-of-a-car-lease-early.html`에 이미 검증된 수치 그대로 재사용: 토요타/혼다/BMW는 $300~500 수수료로 허용, VW 등은 불허), 책임 해제 조건 등 실전 체크리스트 포함

### 신규 툴 — 리스 테이크오버 비용 계산기
- `tools/lease-takeover-cost-calculator.html`
- 테이크오버 총비용(이관수수료+잔여 페이먼트-인센티브) vs 신규리스 총비용(취득수수료+계약금+동일기간 페이먼트) 비교, 복잡한 amortization 없이 단순 곱셈/덧셈 구조라 계산 오류 리스크 최소화
- 파이썬 + node 목업 DOM으로 계산 로직 이중 검증(기본값: 테이크오버 $5,440 vs 신규리스 $7,955, 차이 $2,515로 일치 확인)

### 보강 — EV 등록세 반영한 총비용 재계산
- `blog/electric-vs-gas-car-true-cost.html`: 5년 총비용 표에 등록세 항목이 누락돼 있던 것을 발견(기존 표는 구매가/연료비/유지비/보험료만 반영, 등록비 자체가 없었음). 파이썬으로 재계산해 반영: 5년 격차 $6,100→**$6,850**, 20,000마일/년 시나리오 $3,165→**$3,915**, 8년/15,000마일 시나리오 $800→**$1,550**. 신규 등록세 글로 연결하는 문단 추가.
- `tools/car-total-cost-of-ownership-calculator.html`: 등록세 설명 문단에 EV 서차지 관련 문장 추가, 신규 글로 연결.
- **품질 관리 참고**: 이번에도 7/22 세션(서브스크립션 계산기 카피 모순 발견)과 같은 유형의 이슈 — 기존 콘텐츠의 총비용 계산에 누락된 항목이 있는지 재검토하는 습관이 실제로 부정확한 격차 수치를 잡아낸 사례. 다른 EV 관련 페이지들의 총비용 계산도 유사한 누락이 없는지 여유 있을 때 재점검 가치 있음.

### 사이트 전체 반영 내역
- `blog/index.html`: Latest 섹션 최상단에 신규 2개 추가(21→23개 — **트리밍 미적용, 이번에도 손 안 댐**, 계속 늘어나는 중이라 다음 세션에서 캡핑 여부 사용자 확인 필요), Buying/EV 카테고리 섹션에 각각 추가.
- `tools/index.html`: Buying & Financing 섹션에 리스 테이크오버 계산기 카드 추가.
- `index.html`: 최신 블로그 미리보기 3개를 신규 2개 + 기존 최신 1개(should-you-buy-a-car-for-uber-lyft-2026)로 교체, 툴 그리드에 리스 테이크오버 계산기 카드 추가, 스탯 카운터 "27+"→"28+" 2곳(Free tools, Tools available).
- `sitemap.xml`: 신규 URL 3개 추가(99→102), 보강/링크추가 11개 파일(electric-vs-gas-car-true-cost, car-total-cost-of-ownership-calculator, gas-vs-ev-savings-calculator, ev-tax-credit-2026, how-much-does-ev-cost-to-charge-at-home, should-i-buy-or-lease-a-car, car-lease-vs-buy-calculator, how-to-get-out-of-a-car-lease-early, should-you-buy-out-your-car-lease, blog/, tools/, 홈페이지) lastmod 갱신.
- `llms.txt`: Tools 목록에 리스 테이크오버 계산기, EV 가이드 섹션에 등록세 글, Buying 가이드 섹션에 리스 테이크오버 글 추가.
- **내부링크(7/15 교훈 재적용)**: EV 관련 기존 페이지 3곳(ev-tax-credit-2026, gas-vs-ev-savings-calculator, how-much-does-ev-cost-to-charge-at-home), 리스 관련 기존 페이지 4곳(should-i-buy-or-lease-a-car, how-to-get-out-of-a-car-lease-early, should-you-buy-out-your-car-lease, car-lease-vs-buy-calculator)에서 신규 페이지로 링크 추가. 스크립트로 재확인한 인바운드 링크 수: `ev-registration-fees-by-state-2026`(7), `is-a-lease-takeover-a-good-deal`(6), `lease-takeover-cost-calculator`(4).

### 검증
- 신규/변경 파일 15개 전체: div/p/ul/li/a/table/tr/td/th/select/option/h1/h2/h3 태그밸런스 스크립트 확인, JSON-LD 유효성 확인 — 전부 통과.
- sitemap.xml 유효성(102 URL) 확인.
- 사이트 전체 .html 링크 844개 전수 스캔 — 깨진 링크 0건.
- 신규 계산기 JS: node -c 문법 검증 + 목업 DOM으로 실제 로직 실행, 파이썬 계산 결과와 일치 재확인(규칙 7 그대로 적용).
- 커밋 `9bad0b1`, 17개 파일 (신규 3 + 수정 14).
- **최종 결과**: 블로그 59→61개, 툴 27→28개, sitemap 99→102 URL.

### ⚠️ 다음 세션 필독
1. ~~실제 서치콘솔/애널리틱스 자료 재요청 필요~~ — **세션 후반부에 실제 자료 수신 및 분석 완료**(Coverage+Performance zip, GA4 개요 CSV). 상세 내용은 위 5번 섹션에 전부 반영. 핵심: 3개월 누적 첫 클릭 1건 발생(7/25, 홈페이지), 그 외 전부 정체. GA4 트래픽 상당수가 디렉토리 크롤러/본인 테스트 성격일 가능성 높다는 점 확인 — 향후 GA 해석 시 감안할 것.
2. **AdSense 재검토 결과 여전히 미확인** — 7/13 제출 이후 계속 확인 안 됨, 다음 세션 최우선.
3. 오늘 신규 발행 3개(EV 등록세 블로그, 리스 테이크오버 블로그+계산기) + 보강 2개(electric-vs-gas-car-true-cost, TCO계산기)의 색인 여부 향후 GSC 확인 시 포함해서 볼 것.
4. blog/index.html Latest 섹션이 이제 23개 항목 — 계속 늘어나는 중, 트리밍(캡핑) 정책 여부 사용자 확인 필요(7/19에 제안했다 보류, 이후 세션들에서도 계속 미루는 중).
5. 이번에 기각한 6개 주제(차량수당vs마일리지, 리파이낸싱없이 페이먼트낮추기, 벌룬페이먼트, 긱워커1099대출승인, 조기상환페널티, 리빌트타이틀파이낸싱)는 향후에도 재검토 불필요 — 각각 구조적 이유(SaaS경쟁/대형매체포화/중복콘텐츠)라 시간 지나도 안 바뀔 가능성 높음.
6. **다른 EV 페이지들도 총비용 계산에 등록세 외 누락된 비용 항목이 없는지 여유 있을 때 재점검 가치 있음** — 이번에 electric-vs-gas-car-true-cost.html에서 실제로 누락을 발견한 사례가 있어서, 유사 패턴이 다른 총비용 비교 콘텐츠에도 있을 수 있음.
7. EV 등록세는 주별로 매 회기 변경되는 항목 — 다음에 이 글 재검토할 때는 반기~1년 주기로 각 주 DMV 최신 수치 재확인 권장(관세 계산기와 유사한 시효성 이슈).


## 6-12. 8/7 세션: GSC/GA 분석 결과 콘텐츠 발행은 보류 + 수익화 정책 확정 + 제휴 대비 정책 문구 선제 수정

- **⚠️ 8/7 세션 중 사용자가 "발행 감속/중단" 제안을 명시적으로 기각함 — "그 고집을 버려라, 공격적 확장에는 변함이 없다".** 아래 색인 관련 분석(색인 21%, 미색인 격차 확대)은 여전히 유효한 사실 관찰이지만, **거기서 도출한 "발행 속도를 늦추자"는 정책 제안은 사용자가 거부함. 다음 세션부터 발행 속도를 줄이자고 다시 제안하지 말 것 — 공격적 확장 기조를 기본값으로 유지.** 색인 지연 자체는 계속 모니터링하되, 대응은 발행 감속이 아니라 다른 수단(백링크 등)으로 할 것.
- 이번 세션 자체는 GSC/GA 데이터상 새로 발행할 신규 콘텐츠 후보가 확정되지 않아 신규 발행 없이 종료(리서치한 오토 리파이낸스 프리퀄 영역은 대출기관 직접 장악으로 기각 — 이건 유효한 개별 판단, 확장 속도 문제와는 별개).
- **이전 세션 기록 정정**: 7/27 세션에서 "🎉 첫 클릭 발생"이라고 기록한 건 과대 해석이었음. 국가별로 뜯어보니 한국 노출 12회/클릭 1회/순위 1.17위 = 브랜드 직접 검색(본인 확인용)일 가능성이 압도적이고, 미국은 1,632회 노출에 클릭 0. **실질 오가닉 클릭은 여전히 0건.** 앞으로 클릭 지표는 반드시 국가·순위와 같이 볼 것.
- **수익화 정책 확정** — 사용자 지시로 섹션 5-1 신설(애드센스 비의존, 제휴 전방위 검토, 재심사·가입·철수는 Opus가 실익 판단, 애드센스보다 나은 대안이면 추천).
- **제휴 대비 정책 문구 선제 수정 완료(커밋 `30355b3`)** — 사용자가 "왜 지금 안 하냐"고 지적, 즉시 처리:
  - `editorial-policy.html`: "제휴 마케팅 안 함" 단정 문구 제거 → "How AutoCalcHub Makes Money"로 통합해 디스플레이 광고+제휴/리퍼럴 둘 다 포괄, FTC 공시 기준 언급. "Affiliate Disclosure" 섹션 신설(현재는 제휴링크 없지만 추가 시 링크 옆 개별 고지 원칙 + 파트너 선정 기준 명문화).
  - `privacy-policy.html`: "Advertising"→"Advertising & Affiliate Links"로 확장, 제휴 트래킹 쿠키 조항 추가.
  - sitemap.xml lastmod 갱신.
  - **교훈**: 지금 당장 할 수 있는 무료 작업(정책 문구 정리)을 "나중에 하겠다"고 미루면 안 됨 — 다음 세션에서 같은 판단 반복하지 말고, 실행 가능한 건 그 자리에서 바로 처리할 것.
- 사용자가 8/6에 직접 커밋(`9e2a3ca`)으로 `index.html`에 boostdomainrating 배지 추가 — 백링크 작업을 사용자가 병행 중.
- **다음 세션 확인 사항**: (1) 색인 수가 19개에서 더 올라갔는지, (2) 7/27 발행분 3개(EV 등록세, 리스 테이크오버 블로그+계산기)의 색인 여부, (3) 애드센스 재심사 결과 확인 여부, (4) 실제 제휴 프로그램 가입 시점 판단(트래픽 임계치 도달 여부).

## 6-13. 8/11 세션 (일요일 주간 루틴 앞당김): 오토론 이자공제(OBBBA) 클러스터 신규 4건

- **⚠️ 첨부파일 또 미수신 (3번째)**: 사용자가 서치콘솔+애널리틱스 자료를 첨부했다고 언급했으나 `/mnt/user-data/uploads` 확인 결과 비어 있음(7/19, 7/27에 이어 세 번째 동일 패턴). **"색인은 내가 준 걸로만 판단하면 된다"는 지시에 따라 5번 섹션의 8/7자 GSC 데이터를 기준으로 판단하고 진행함.** 다음 세션에서도 첨부 여부를 먼저 확인하고, 없으면 즉시 사용자에게 알린 뒤 마지막 확인 데이터로 진행할 것.
- **지시 사항**: 공격적 확장 기조 유지(변경 금지), 수익화 관점 우선순위, 롱테일 전략, 경쟁 회피 장치, 대시보드/시각화 금지, 할 게 없으면 텍스트 보고만.

### 주제 선정 근거 (수익화 우선순위 관점)
- 5-1 수익화 정책상 **오토 리파이낸스 제휴가 단가 최상위($60~150/성사)**. 따라서 리파이낸스 의도 트래픽을 끌어오는 콘텐츠가 최우선이라고 판단.
- 기존 사이트 전수 확인 결과, **OBBBA 오토론 이자공제($10,000, 2025~2028)를 다룬 전용 페이지가 0개**. 7개 페이지(how-much-car-can-i-afford, should-you-pay-cash-or-finance-a-car, car-loan-calculator, ev-lease-vs-buy-2026, ev-tax-credit-2026, gas-vs-ev-savings-calculator 등)에 **문단 1개씩만 언급**돼 있는 상태 — 7/22 세션의 "보강 1건"이 전부였음. 진짜 갭 확인.
- 시효성: 2026 과세연도부터 Form 1098-VLI 발급 의무화, 공제는 2028년 종료 예정 → 지금이 검색수요 상승 구간.

### 경쟁 회피 장치 (웹서치 3라운드로 확인)
- 헤드텀 "car loan interest deduction (calculator)"은 **TurboTax/H&R Block/US Bank + 전용 도메인(notaxon.com, vehicleloaninterest.com, ustax.tools, trumptaxtools.com)으로 포화 → 정면 경쟁 회피**.
- **"VIN으로 미국 조립 여부 확인" 앵글도 기각** — 딜러 블로그(Ford/Holler Ford/Phillips Buick GMC 등) + 전용 사이트로 이미 포화.
- 대신 **세무 사이트가 안 다루는 "차량 구매 의사결정" 각도로 우회**: 리파이낸스와의 상호작용 / 다년도 실질가치 / 대출을 늘려야 하는가. 우리 사이트의 기존 권위(계산기·구매 의사결정)와 결이 맞고, 세무 사이트는 이 프레임을 쓰지 않음.
- 롱테일 타깃 쿼리: "does refinancing affect car loan interest deduction", "can you deduct interest on a refinanced car loan", "how much is the car loan interest deduction worth", "should i put less down for the tax deduction".

### 검증된 법령 사실 (다음 세션에서 재사용 가능, 출처 다중 교차확인)
- 상한 연 $10,000, 과세연도 2025~2028. 항목별공제 여부 무관하나 **AGI를 낮추지는 않음**(Schedule 1-A, below-the-line). 신고 시 VIN 기재 필수.
- 요건: 신차(최초 소유자) / 미국 최종조립 / 개인용 / GVWR 14,000파운드 미만 / 2024-12-31 이후 오리지네이션 / 차량 1순위 담보. **리스·중고차·특수관계자 대출·샐비지 타이틀·플릿은 전부 제외.**
- 페이즈아웃: MAGI $100k(단독)/$200k(부부합산) 초과분 $1,000당 $200 감액. **감액이 $10,000 상한이 아니라 "실제 공제액"에서 차감되므로, 통상 대출자는 $150k/$250k 훨씬 이전에 0이 됨** — 이게 이번 콘텐츠의 핵심 차별 포인트.
- 리파이낸스: **기존 적격 대출을 리파이하면 자격 유지.** 단 (1) 신규 대출이 동일 차량 1순위 담보이고 (2) 신규 대출 개시잔액이 기존 대출 종료잔액을 초과하지 않을 것. 초과분(캐시아웃) 이자는 공제 불가. **비적격 대출(2025년 이전 오리지네이션, 중고차)은 리파이해도 적격이 되지 않음.**
- Form 1098-VLI: 연 $600 이상 시 대출기관 발급. 2025년은 Notice 2025-57 경과규정, **2026년 이자분부터 의무화**.
- ⚠️ 검색 중 stevenjcpa.com이 페이즈아웃을 $75k/$150k로 기재했으나 **다수 출처와 불일치하는 이상치라 채택하지 않음**. 재확인 시 주의.

### 신규 툴 — `tools/car-loan-interest-deduction-calculator.html`
- 대출금/APR/기간/첫납입월 + 신고구분/MAGI/한계세율/적격여부 입력 → **2025~2028 연도별 이자·공제·절세액 테이블** 출력.
- **차별화**: 경쟁 계산기는 전부 "단일 연도" 계산. 이건 상환스케줄 전체를 돌려서 (a) 2028년 이후 지급이자(영구 공제불가) (b) 페이즈아웃으로 날아간 금액 (c) 총이자 중 실제 공제 비율까지 분해해서 보여줌.
- 검증: 파이썬 + node 목업 DOM 이중 실행 결과 완전 일치. 기본값($42,000/7.2%/60개월/2026-01/단독 MAGI $85,000/22%) → 월납 $836, 총이자 $8,137, 공제 $6,708(82%), 절세 $1,476, 2028년 이후 이자 $1,429. 페이즈아웃은 공표 예시(단독 $120k·이자 $8,000 → 공제 $4,000)와 일치 확인.

### 신규 블로그 3건 (전부 1,000단어 이상)
1. `blog/does-refinancing-affect-car-loan-interest-deduction.html` (Financing, 1,257단어) — **리파이낸스 제휴 유입 목적의 핵심 페이지.** 자격 유지 2요건, 캐시아웃 함정, 기간연장 시 2028년 밖으로 밀리는 문제. 워크드 이그잼플: 잔액 $35,000/48개월, 11.5%→6.9% 리파이 시 이자 $3,678 절감 vs 공제 세후가치 $746 손실 = **순이익 $2,932**. "공제 지키려고 비싼 대출 유지하지 말라"는 결론.
2. `blog/how-much-is-car-loan-interest-deduction-worth.html` (Financing, 1,021단어) — $10,000 헤드라인이 아닌 실제 가치. 4단계 감액(한계세율 / 실제이자 / 2028 절벽 / 페이즈아웃). MAGI $110k에서 총공제가 $1,038로 붕괴하는 표가 핵심.
3. `blog/should-you-borrow-more-for-car-loan-interest-deduction.html` (Financing, 1,104단어) — 미신 반박 4종(계약금 축소/기간연장/현금대신 대출/중고대신 신차). $42k→$47k 시 이자 $969 추가 vs 절세 $176 = **순손실 $793**. 48→84개월 시 절세 $331 늘리려고 이자 $5,130 추가.

### 사이트 전체 반영 내역
- `blog/index.html`: Latest 최상단 3건 추가(23→26개 — **트리밍 여전히 미적용**), Financing 카테고리 섹션에도 3건 추가.
- `tools/index.html`: Financing 섹션에 계산기 카드 추가(car-refinance-calculator 바로 뒤).
- `index.html`: 최신 블로그 미리보기 3개 전면 교체, 툴 그리드 카드 1개 추가, 스탯 카운터 "28+"→"29+" 2곳.
- `sitemap.xml`: 신규 4 URL(102→106), lastmod 12건 갱신. `llms.txt`: Tools 1건 + Guides: Car Financing 3건 추가.
- **내부링크(7/15 교훈)**: 기존 10개 페이지의 Related Guides에 신규 페이지 링크 삽입 — how-much-car-can-i-afford, should-you-pay-cash-or-finance-a-car, how-does-car-loan-interest-work, how-to-refinance-a-car-loan, how-much-should-i-put-down-on-a-car, is-72-month-car-loan-bad-idea, car-loan-calculator, car-refinance-calculator, car-down-payment-calculator, cash-vs-finance-car-calculator. 해당 10개 파일 `dateModified`도 전부 갱신.
- 스크립트로 확인한 인바운드 링크 수: 계산기(8), how-much-is-worth(8), should-you-borrow-more(8), does-refinancing(6).
- ⚠️ **Related Guides 헤딩이 파일마다 "Related Guides" / "Related Guides & Tools" 두 가지로 갈려 있음** — 일괄 스크립트 편집 시 정규식에 둘 다 넣을 것(이번에 1차 스크립트가 6개 파일을 놓쳤다가 2차로 처리함).

### 검증
- 변경/신규 19개 파일: div/p/ul/ol/li/a/table/tr/td/th/select/option/h1/h2/h3/span/tbody/thead/button/script/style/label/strong/em 태그 밸런스 스크립트 확인 — 전부 통과.
- JSON-LD 전 블록 파싱 통과, sitemap.xml XML 파서 유효성 통과(106 URL).
- 사이트 전체 .html 내부링크 895개 전수 스캔 — 깨진 링크 0건. (단, `assets/partials/*.html`의 `{{BASE}}` 6건은 components.js가 치환하는 플레이스홀더라 정상, 스캐너 오탐이니 다음에도 무시할 것.)
- 계산기 JS: node 목업 DOM 실행 + 파이썬 독립 구현 대조, 전 시나리오(기본값/MAGI 110k/130k/비적격/84개월) 수치 일치.

### 6-13-A. 같은 세션 후반부: 실제 GSC/GA 자료 수신 → 분석 + 색인된 페이지 보강

- 사용자가 뒤늦게 자료 첨부(Coverage 드릴다운 2종, Performance 1종, GA4 개요 CSV). **분석 결과는 위 5번 섹션에 전면 반영** — 핵심은 미색인 81개가 "한 번도 크롤링된 적 없음(1970-01-01)"이라는 사실.
- 이 발견에 따라 **작업 대상을 "이미 색인된 17개 페이지"로 전환하여 추가 작업 수행**(신규 발행은 이미 완료된 상태라 확장 기조와 충돌 없음):
  - **보강 — `blog/what-is-good-interest-rate-car-loan.html`** (색인됨, 19.16위, 금리 쿼리 군집 8개가 17~20위에 형성 중). "이자공제 반영 실효 APR" 섹션 신설: Super Prime 4.55%→3.74%, Prime 6.23%→5.14%, Near Prime 9.67%→8.02%, Subprime 13.44%→11.21%(각 -0.81~-2.23%p). 파이썬 이분법으로 실효 APR 역산 검증($42,000/60개월/2026-01/22% 세율, 공제비율 약 83%). 신차 전용이라는 점과 페이즈아웃 경고를 하이라이트 박스로 명시. 1,871→2,026단어.
  - **색인된 페이지 5곳에서 신규 클러스터로 링크 추가**: what-is-good-interest-rate-car-loan, how-to-get-pre-approved-car-loan, how-to-negotiate-car-price-at-dealership, car-depreciation-calculator, used-car-value-calculator. 이로써 신규 4건의 **"색인된 소스로부터의" 인바운드 링크**가 각 3~8개 확보됨(전체 인바운드는 7~11개).
  - sitemap lastmod 5건 추가 갱신, 해당 파일 dateModified 갱신, 태그밸런스·JSON-LD 재검증 통과.
- **다음 세션에 반드시 이어서 할 것**: 색인된 17개 페이지 중 아직 손대지 않은 곳(car-depreciation-calculator 57.31위, used-car-value-calculator 66.74위, mpg-calculator 53.53위, ev-charging-cost-calculator 41.03위, fuel-cost-calculator 42.97위)의 보강 여지 검토. **단, car-insurance-estimator(1,079노출/85.6위)는 방치 정책 유지.**

### ⚠️ 다음 세션 필독
0. **🚫 색인 생성 수동 제출 제안 금지** — 위 5번 섹션 결론 4번 참고. 실효 없음이 확인됐고 사용자가 반복 제안을 명시적으로 기각함.
1. ~~**GSC 자료 첨부 3연속 실패**~~ — 세션 후반 수신 완료 — 세션 시작 시 uploads 폴더부터 확인하고, 없으면 바로 알릴 것.
2. **AdSense 재검토 결과 여전히 미확인**(7/13 제출 이후 4주 이상). 다만 5-1 정책상 승인돼도 현 트래픽에선 실익 없음 — 확인만 하고 재심사 재제출은 하지 말 것.
3. 8/11 신규 4건의 색인 여부를 다음 GSC 확인 시 포함해서 볼 것. 특히 **Financing 클러스터는 사이트에서 가장 내부링크가 촘촘한 신규 묶음**이라 색인 속도 비교 대조군으로 쓸 가치가 있음.
4. **이 클러스터는 2028년 시효성 콘텐츠** — 의회가 연장하지 않으면 2029년 이후 가치가 급락. 또한 **연 1회는 IRS 가이던스 재확인 필요**(Form 1098-VLI 서식 확정, Schedule 1-A 변경, 페이즈아웃 인플레이션 조정 여부). EV 등록세·관세 계산기와 같은 시효성 관리 대상에 추가.
5. blog/index.html Latest가 26개로 증가 — 트리밍(캡핑) 여부 **사용자 확인 필요**. 7/19에 처음 제안한 이후 5세션 연속 미결 상태.
6. **리파이낸스 제휴 도입 시 이 클러스터가 최적 배치 지점** — `does-refinancing-affect-car-loan-interest-deduction.html`과 `tools/car-refinance-calculator.html`이 의도 가장 높은 페이지. 트래픽 임계치 도달 시 Caribou/RefiJet/myAutoloan 링크를 여기부터 넣을 것(FTC 고지 문구는 이미 editorial-policy.html에 준비돼 있음).
7. 이번에 기각한 주제: VIN 미국조립 확인(딜러 블로그 포화), 이자공제 일반 가이드(TurboTax/HRBlock 포화) — 향후 재검토 불필요.


## 6-14. 8/18 세션 (일요일 주간 루틴): Bing 데이터 최초 분석 → MPG 클러스터 집중 + 주 간 구매 신규

- **첨부 자료**: GSC Coverage 2종·Performance 1종, GA4 개요, **Bing Webmaster Tools 2종(PageTrafficReport, KeywordReport) 최초 제공**. `freetooldev_com` 폴더도 zip에 섞여 있었으나 **다른 사이트라 분석에서 제외**(다음에도 혼입 가능하니 주의).
- **분석 결과는 5번 섹션에 전면 반영.** 핵심은 "Bing은 잘 색인하고 1~10위에 올려준다" — 구글 크롤링 병목이 콘텐츠 문제가 아님을 2차 확정.

### 작업 선정 근거
- Bing 노출의 **62%가 `what-is-a-good-mpg-for-a-car.html` 한 페이지(89노출/5.17위)**에 몰려 있음. GA4 조회수도 홈 다음 2위. **사이트에서 가장 검증된 트래픽 자산**이므로 여기에 집중하는 것이 최우선.
- Bing 키워드에 **"is 23 mpg good" 형태의 숫자 진입 쿼리가 반복 등장**(19/23/24/38). 기존 페이지는 차종별 표만 있고 **숫자로 들어오는 사용자에게 직접 답하는 구조가 없었음** — 정확한 갭.
- 경쟁 확인(웹서치 2라운드): gizmodriver.com, calendar-canada.ca, fuelconsumptioncalc.com 등 **소형 사이트가 상위** → 규칙 4 기준 기회. NerdWallet/Bankrate급 없음.

### 보강 1 — `blog/what-is-a-good-mpg-for-a-car.html` (최우선, Bing 89노출/5.17위)
- **"Is My MPG Good? Look Up Your Exact Number" 섹션 신설** — 15~40+ MPG를 행으로 두고 각 숫자가 어느 차종에 좋고 나쁜지 역방향 매핑 + 연간 연료비. 기존 차종별 표를 소스로 파이썬 매트릭스 생성해 **모순 없음을 검증**.
- "23 MPG가 힌지 포인트"(그 아래는 트럭/SUV 기준으로 관대하게, 위는 세단/하이브리드 기준으로 엄격하게 평가됨)라는 인사이트 추가. 왜 같은 숫자에 상반된 답이 나오는지 설명하는 섹션도 신설.
- **메타 교체**(CTR 0% 대응): title에 "Look Up Any Number (2026)", description에 "Is 19, 23, 24, or 38 MPG good?" — Bing 실제 쿼리 숫자를 그대로 반영. 1,368 → 1,903단어.

### 보강 2 — `tools/mpg-calculator.html` (구글 61노출/57위 + Bing 색인)
- 기존 판정은 **차종 무관 고정 임계값**(40/30/22)이라 블로그가 지적하는 오류를 툴이 저지르고 있었음 → **차종 선택 9종 + 연간주행거리 + 유가 입력 추가**, 클래스별 판정으로 교체.
- 판정 문구에 "같은 숫자가 다른 차종에선 어떻게 평가되는지"까지 출력. node 목업 DOM으로 6개 시나리오 실행 → **블로그 룩업 표 및 파이썬 계산과 전부 일치 확인**(23MPG 픽업=Good/컴팩트세단=Poor, 38MPG 하이브리드=Poor, 연료비 $2,152·$2,605·$1,303 일치).

### 신규 블로그 1 — `blog/is-a-high-mpg-car-worth-the-extra-cost.html` (Running Costs, 1,117단어)
- Bing **최다 쿼리 "are car with high mpg good"(7노출/4위)** 직접 대응. 기존 파일 전수 확인 결과 gas→gas 연비 업그레이드 페이백 각도는 없었음(gas-vs-ev는 EV 비교, how-to-improve-gas-mileage는 운전습관).
- 핵심: **MPG 비선형성**. 15→20 MPG는 연 $825 절약인데 35→40은 $177 — **같은 5 MPG인데 4.7배 차이**. GPM(100마일당 갤런) 표로 선형 비교법 제시.
- 페이백 표(프리미엄 $2,000/$3,500/$5,000 × 4개 업그레이드), 주행거리별 민감도(8,000~30,000마일). "연비 절약으로 더 비싼 차 할부금을 못 메운다"($47/월 vs $99/월) 결론. Forbes 인용치(25→35 MPG, $4 가스 = 월 $57)와 계산 일치 확인.

### 신규 블로그 2 — `blog/does-buying-a-car-out-of-state-save-on-taxes.html` (Buying, 1,302단어)
- Bing 쿼리 "MN에서 사서 AZ에 등록 vs AZ에서 사기"(3노출/6위) 직접 대응. 전용 페이지 없었고 계산기에 한 문장만 있던 갭.
- 경쟁(legalclarity.org, nextgenauto.us, carflipiq.com 등)은 전부 **세율표 나열형**이라, 우리는 **의사결정 각도**로 우회.
- 검증된 사실: 세금은 **등록지(거주 주) 기준**, 상호 크레딧은 홈 주 세액 한도라 **초과분 환급 없음**(AZ 홈 + MN 6.5% 징수 시 $315 손실). 무세금 5주(AK/DE/MT/NH/OR) 구매도 홈 등록 시 총액 동일($2,812), 다만 **딜러 파이낸싱 대신 DMV 현금 납부로 바뀜**. **트레이드인 크레딧 상실이 실제 결정타**($784~$1,015). 캘리포니아는 애초에 트레이드인 크레딧이 없어 예외.

### 보강 3 — `tools/car-sales-tax-calculator.html` (Bing 10노출/6.20위)
- "Buying Out of State: Which Rate Applies?" 섹션 추가 + 신규 블로그로 링크.

### 사이트 전체 반영
- `blog/index.html` Latest 최상단 + Buying a Car·Running Costs 카테고리 각각 추가.
- `index.html` 미리보기 3개 교체(신규 2 + 이자공제 1). 툴 신규 없어 stat 숫자는 29+ 유지.
- `sitemap.xml` 106→108 URL, lastmod 10건. `llms.txt` Running Costs·Buying a Car 섹션에 각 1건.
- **내부링크: 실제 크롤링되는 12개 페이지에서만** 신규 글로 링크(구글 노출 17개 + Bing 노출 13개 집합 기준). 인바운드 high-mpg 10개, out-of-state 7개.

### 검증
- 변경/신규 17개 파일 태그 밸런스(select/option/button 포함) 전부 통과, JSON-LD 전 블록 파싱 통과, sitemap XML 유효(108 URL).
- 사이트 전체 내부링크 930개 전수 스캔 **깨진 링크 0건**(`assets/partials`는 `{{BASE}}` 플레이스홀더라 스캔 제외 — 이번엔 스캐너에서 아예 걸러내도록 수정함).
- MPG 계산기 JS는 node 실행으로 판정·연료비를 파이썬 및 블로그 표와 대조 완료.

### ⚠️ 다음 세션 필독
1. **Bing KeywordReport를 매번 우선 분석할 것.** 구글 쿼리는 정체돼 새 정보가 없는 반면 Bing은 실제 검색어를 보여주는 유일한 소스가 됨.
2. **MPG 페이지 메타 교체의 CTR 효과를 반드시 확인.** 89노출/5.17위에서 클릭이 나오기 시작하면 **다른 Bing 상위 페이지(how-much-should-i-put-down 6.75위, car-sales-tax-calculator 6.20위, ev-registration-fees 7.88위)에도 같은 방식으로 메타 최적화를 확대**할 것. 이게 현재 가장 저비용·고효율 트랙.
3. 8/11 신규 4건은 일주일간 구글 크롤링 0. **Bing에서는 잡히는지 다음 리포트에서 확인**할 것.
4. `what-is-good-interest-rate-car-loan`의 실효 APR 섹션(8/11 추가)이 아직 구글 미반영 — 순위 변화 추적할 것.
5. zip에 `freetooldev_com` 폴더가 섞여 있었음. **다른 사이트이므로 분석에 포함하지 말 것.** 사용자가 그 사이트 작업을 원하면 별도 지시가 있을 것.
6. blog/index.html Latest 섹션이 계속 증가 중(트리밍 여부 6세션째 미결). 사용자 확인 필요.


## 6-15. 8/24 세션 (사용자 지시: 신규 위주, 폭넓은 키워드 리서치): 신규 클러스터 "Accidents & Claims" 신설

- **지시 사항**: 신규 중심. 키워드를 다양하게 폭넓게 뽑고 → 리스트 → 경쟁강도 체크 → 강하면 롱테일로 우회. 가급적 클러스터 단위, 새 클러스터도 환영. **GSC/보유 데이터 안에서만 보지 말고 구글·네이버·레딧 등에서 "문서수는 적은데 관심은 있는" 주제를 찾을 것.** 화면 깨짐 확인 필요한 페이지만 링크로 전달.
- **이번엔 GSC/GA/Bing 자료 첨부 없음** — 지시대로 외부 소스 리서치 기반으로만 진행. 8/18자 데이터 판단(5번 섹션)은 그대로 유효.

### 리서치 → 후보 리스트 → 경쟁강도 판정 (웹서치 5라운드)
전체 콘텐츠 69개 전수 대조로 **완전 미커버 영역**을 먼저 특정: 사고/클레임, 압류/자진반납, 청소년 운전자, 클래식카, 견인/적재, IRS 마일리지 공제, 차량 기부, 겨울 타이어.
그중 (a) 계산 가능하고 (b) 기존 툴과 로직이 안 겹치고 (c) 수익화 궁합이 맞는 **사고/클레임 + 압류**를 선택. 후보별 경쟁강도:

| 후보 | 상위 노출 | 판정 |
|---|---|---|
| 사고 후 보험료 인상률 | NerdWallet·ValuePenguin·WalletHub·LendingTree·US News | **포화 → 기각** |
| total loss threshold by state (주별 표) | Policygenius·WalletHub·SoFi·carinsurance.com | 표는 코모디티화 → 헤드텀 회피 |
| 17c 감가상각 계산기 | The Zebra·toolcr·cdcalculators·secondappraisal·snapclaim | 계산기 자체는 포화 → **각도 전환** |
| total loss 계산기 | The Zebra·calculator.academy·collisionhelp·mycarcalc | 포화 → **각도 전환** |
| 자진반납 deficiency | NerdWallet·Chase·CapitalOne·Nolo·Experian(설명글) | **계산기는 0개 → 진입** |

### 경쟁 회피 장치 (전부 "설명"이 아니라 "의사결정 + 계산"으로 우회)
- **전손**: 경쟁사는 "전손인가?"에서 멈춤 → 우리는 **공제액 차감 후 실수령 → 대출 상환 가능 여부 → 잔존물 인수 시 총비용**까지 끝까지 계산.
- **감가상각(DV)**: 경쟁사는 17c 숫자만 뱉음 → 우리는 **자격 게이트(1st-party 면책이라 대부분 청구 불가)** 를 앞에 세우고 **감정료 $300~400 대비 손익분기**를 계산. 이게 진짜 결정 변수인데 아무도 안 다룸.
- **자진반납**: 설명글만 존재 → 우리는 **경매가 vs 직접매각 부족액 차이**를 수치화.

### 신규 툴 — `tools/totaled-car-settlement-calculator.html` (873단어)
- 입력: ACV, 수리비, 잔존가, 주 규칙(60~100% 임계 또는 TLF), 공제액, 과실 주체, 대출잔액, 갭 보유.
- **기존 `gap-insurance-calculator`와 로직 미중복 확인**(그쪽은 사전적 "갭보험 살까?", 이쪽은 사고 후 정산). 규칙 4 준수.
- 3분기 출력: 전손 판정 / 정산 내역(ACV−공제−대출) / **오너 리텐션 비교**(포기 정산액 + 자가수리비 vs 리빌트 타이틀 가치 20~40% 하락).
- 검증: 파이썬 독립 구현 + node 목업 DOM 6시나리오 대조 **전부 일치**. TLF 케이스($13,000+$4,500=$17,500 < ACV $18,000 → 수리) 포함.
- UX 보정 2건: 기본값을 전손 시나리오로($15,000 수리비 → 83%), 수리 판정 시 정산 카드 자동 숨김.

### 신규 블로그 3건
1. `blog/should-you-keep-your-totaled-car.html` (Accidents & Claims, 1,196단어) — **오너 리텐션은 검색량 대비 문서가 가장 적은 지점.** ACV $18,000/수리 $15,000/잔존 $4,500 기준 총 $19,500 써서 $10,800~$14,400짜리 차를 갖게 됨. 리텐션이 통하는 5가지 경우(센서發 전손, 저가차, 우박, 자가수리, 평생보유)와 실무 장애물(재보험 거절, 렌더 차단, 검사 탈락, 히든 데미지 무보증) 정리. 기존 `is-it-worth-buying-car-with-rebuilt-title`의 정확한 뒷면이라 내부링크 궁합 최상.
2. `blog/is-a-diminished-value-claim-worth-filing.html` (Accidents & Claims, 1,206단어) — 자격 게이트 5종을 먼저 세움(**핵심: 대부분 약관이 1st-party DV를 면책 → 상대 과실일 때만 청구 가능, 조지아는 Mabry 판결로 예외**). 17c 표($28,000 기준 손상×주행거리 12칸) + 감정료 $350 손익분기표. 85,000마일이면 중간 손상도 적자.
3. `blog/should-you-sell-your-car-instead-of-voluntary-surrender.html` (Financing, 1,102단어) — 잔액 $23,000/시세 $16,000 기준 자진반납 부족액 $12,300 vs 직접매각 $7,000 = **차이 $5,300 + 7년 신용기록 회피**. 부족액 브리징 3방법, 그 전에 시도할 것(리파이낸스·디퍼먼트·트레이드다운), 이미 반납한 경우 무담보채무化로 협상 가능.

### 수익화 관점 우선순위 (5-1 정책 적용)
- 3번 블로그가 **리파이낸스 제휴(단가 최상위 $60~150)** 와 직결 — "연체 전이면 리파이낸스가 답"이라는 구조로 `car-refinance-calculator`·`how-to-refinance-a-car-loan`에 링크. 압류 직전 사용자는 의도가 극도로 높음.
- 1·2번은 `used-car-value-calculator`·중고차 인스턴트 오퍼(Peddle/CarMax) 제휴와 궁합. **단, 보험 쇼핑 제휴는 여전히 방치**(우리 보험 페이지 85위, 5-1 판단 유지).

### 사이트 전체 반영
- **blog/index.html에 `🚨 Accidents &amp; Claims` 카테고리 섹션 신설**(id=`section-accidents`, Gig & Rideshare 뒤). Latest에 3건, Financing에 1건 추가.
- **tools/index.html에도 동일 카테고리 신설**(Electric Vehicles 앞) + 계산기 카드.
- index.html 미리보기 3건 전면 교체, 툴 그리드 카드 추가, stat `29+`→`30+` 2곳.
- sitemap 108→112 URL(lastmod 13건), llms.txt `## Guides: Accidents & Claims` 섹션 신설 + Tools 1 + Financing 1.
- 내부링크 13개 페이지에서 연결. **구글/Bing 노출 확인된 페이지 우선**(used-car-value 64노출, car-depreciation 128노출, negative-equity Bing 2.88위, put-down Bing 6.75위). 인바운드 5~9개 확보.

### 검증
- 변경/신규 17개 파일 태그 밸런스·JSON-LD 전부 통과, sitemap XML 유효(112 URL).
- 내부링크 980개 전수 스캔 깨진 링크 0건.
- 계산기 JS 파이썬 대조 완료.

### ⚠️ 다음 세션 필독
1. **Accidents & Claims는 이번에 씨앗만 심은 상태.** 확장 후보(리서치는 했으나 이번엔 미발행): 사고 후 렌터카 커버리지, ACV 이의제기 실무(appraisal clause), 우박 피해 전손, 무보험 운전자 사고. **단 "사고 후 보험료 인상률"은 포화라 기각했으니 재검토 불필요.**
2. **여전히 미커버인 영역**(다음 클러스터 후보): IRS 사업용 마일리지 공제(시즌성 큼), 청소년/신규 운전자 비용, 차량 기부 세금공제, 견인·적재량, 겨울타이어. 전부 이번에 리스트만 뽑고 미착수.
3. 8/18에 교체한 MPG 페이지 메타의 **CTR 효과 확인이 여전히 최우선** — Bing 89노출/5.17위. 효과 확인되면 다른 Bing 상위 페이지로 확대.
4. blog/index.html Latest 섹션 트리밍 여부 7세션째 미결.


## 6-16. 8/31 세션 (사용자 지시: 신규 위주, 폭넓은 키워드 리서치): 신규 클러스터 "Moving & Relocation" 신설 + EV 확장

- **지시**: 신규 중심, 키워드 폭넓게 → 리스트 → 경쟁강도 → 강하면 롱테일 우회. 클러스터 단위, 새 클러스터 환영. GSC/보유 데이터 밖(구글·네이버·레딧 등)에서 문서수 적고 관심 있는 주제 발굴. 화면 깨짐 확인 필요한 페이지만 링크.
- **GSC/GA/Bing 자료 첨부 없음** — 지시대로 외부 리서치만으로 진행. 8/18자 데이터 판단(5번 섹션) 그대로 유효.

### 후보 리스트 → 경쟁강도 판정 (웹서치 4라운드)
6-15에서 리스트만 뽑아둔 미커버 영역부터 착수. 판정 결과:

| 후보 | 상위 노출 | 판정 |
|---|---|---|
| 차량 배송비(ship a car) 헤드텀 | RoadRunner·Sherpa·Nexus·AmeriFreight(브로커 리드젠) + Forbes·ConsumerAffairs | **포화 → 기각** |
| **배송 vs 직접운전 결정** | Forbes·Move.org가 얕게 언급, **전용 계산기 0개** | **진입** |
| EV 배터리 수명/교체비 헤드텀 | ConsumerAffairs·SoFi·Recurrent·다수 소형 | 포화 → 각도 전환 |
| **워런티 만료 중고 EV 리스크 가격화** | 아무도 의사결정·기대값으로 안 다룸 | **진입** |
| 10대 운전자 보험 | MoneyGeek·CarInsurance·Insurify·Progressive·Bankrate 전부 계산기 보유 | **기각**(+ 보험 방치 정책) |
| 주 간 이전 시 차량 등록 절차 | 주별 DMV·이사업체 산발적, 통합 의사결정 문서 없음 | **진입** |

### 경쟁 회피 장치
- **배송**: 업계 콘텐츠는 전부 "배송비 얼마"에서 끝남 → 우리는 **반대편(직접운전)을 정직하게 가격화**. 숙박·식비·마모·편도항공·**시간가치**까지 넣으니 결론이 뒤집힘.
- **EV 배터리**: 경쟁사는 "평균 열화율/교체비" 나열 → 우리는 **기대값 계산**(교체비 × 고장률 vs 중고 할인폭)으로 의사결정화.
- **주 간 이전**: 주별 표 나열 회피 → **처리 순서(보험 먼저 → 검사 → 등록 → 면허)** 로 구성. 순서 틀리면 DMV 재방문이라는 게 핵심.

### 신규 툴 — `tools/ship-car-vs-drive-calculator.html` (871단어)
- 입력: 거리/캐리어종류/차량크기/가동여부/실제견적(선택)/편도항공 + MPG·유가·호텔·식비·일일운전시간·**시간가치**·마모비.
- **핵심 발견**: 현금비용만 보면 운전이 거의 모든 구간에서 저렴. **시간가치가 답을 결정** — 시급 $0이면 대륙횡단도 운전 우세, $25면 손익분기 1,500마일, $40이면 1,000마일.
- 결과에 **"당신의 시간이 시급 얼마 이상이어야 배송이 유리한지"** 를 역산해서 표시(경쟁사 전무).
- per-mile 곡선은 `0.45 + 2.6/(1+miles/260)` 로 **단조 감소·연속** 처리(계단식 요율표는 300mi가 600mi보다 비싸지는 역전이 생겨 폐기).
- 검증: 파이썬 독립 구현 + node 목업 DOM 6시나리오 일치. 1,500mi/시급$25에서 차이 $31 = 손익분기 근처로 파이썬 결과와 부합.

### 신규 블로그 3건
1. `blog/should-you-ship-your-car-or-drive-it.html` (Moving, 1,016단어) — 1,500마일 기준 운전 현금 $965 vs 배송 $1,501, 그러나 운전은 24시간 소요. 시간가치별 손익분기표. 브로커 입찰 구조·견적 편차 이유·개인물품 100파운드 미보험 등 실무.
2. `blog/moving-to-another-state-what-to-do-with-your-car.html` (Moving, 1,202단어) — **보험 먼저** 순서 논리, 20~60일 데드라인, 검사/배출가스가 등록을 막는 구조, 융자차는 렌더 타이틀 요청에 수주 소요, 군인 SCRA·유학생 예외. 판매세는 재과세 안 됨(기존 out-of-state 글과 차별).
3. `blog/should-you-buy-a-used-ev-out-of-battery-warranty.html` (EV, 1,103단어) — Geotab 22,700대 열화 2.3%/yr(최신팩 1.8%), 8년차 SOH 83%, 70% 도달 ~15년. 팩 크기별 교체비표. **기대값**: 할인 $5,000 + 연료절약 $3,763 − 리스크 $225 = **+$8,538**, 단 최악 시 −$2,487(꼬리 위험 명시). 주행거리보다 충전이력·기후가 중요.

### 사이트 반영
- blog/index.html·tools/index.html에 `🚚 Moving &amp; Relocation` 카테고리 신설, Latest 3건, EV 섹션 1건.
- index.html 미리보기 3건 교체 + 툴카드, stat `30+`→`31+` 2곳.
- sitemap 112→116 URL(lastmod 14건), llms.txt `## Guides: Moving & Relocation` 신설 + Tools 1 + EV 1.
- 내부링크 14개 페이지. **구글/Bing 노출 확인 페이지 우선**(ev-charging 46노출, fuel-cost 42노출, gas-vs-ev 27노출, road-trip 11.5위, ev-registration Bing 7.88위, car-sales-tax Bing 6.20위). 인바운드 6~9개.

### ⚠️ 이번에 실제로 발생한 사고 (재발 방지)
- **블로그 3건 생성 시 템플릿 CSS를 `sed -n '13,45p'` 로 줄번호 추출했다가 gtag 스크립트와 JSON-LD 조각까지 삼킴** → 3파일 모두 `<style>` 안에 스크립트가 박히고 JSON-LD가 깨짐. **규칙 7 검증에서 잡아냄**(script 10/9 불균형 + JSON 파싱 실패).
- 교훈: **템플릿 조각은 줄번호가 아니라 정규식 경계로 추출할 것** (`re.search(r'<style>\n(.*?)\n  </style>', src, re.S)`). 추출 직후 `assert 'gtag' not in css` 같은 오염 검사를 넣을 것.
- 복구 후 재검증 전부 통과.

### 검증
- 변경/신규 18개 파일 태그 밸런스·JSON-LD 통과, sitemap XML 유효(116 URL), 내부링크 1,028개 전수 스캔 깨짐 0건.

### ⚠️ 다음 세션 필독
1. **Moving & Relocation 확장 후보**(리서치는 했으나 미발행): 이사 시 렌터카/트레일러 견인 비용, 스냅버드 계절 이전, 해외 파병·이주 시 차량 처리. **단 "차량 배송비 얼마"는 브로커 리드젠 포화라 재검토 불필요.**
2. **여전히 미커버**(다음 클러스터 후보): IRS 사업용 마일리지 공제(시즌성 큼 — 연초 발행이 유리), 차량 기부 세금공제, 견인·적재량, 겨울타이어. 10대 운전자 보험은 8/31에 포화 확인해 기각.
3. Accidents & Claims 확장 후보(6-15에서 이월): 사고 후 렌터카 커버리지, ACV 이의제기 실무, 우박 전손, 무보험 운전자 사고.
4. **MPG 페이지 메타 CTR 효과 확인 여전히 미확인** — Bing 89노출/5.17위. GSC/Bing 자료 받으면 최우선.
5. blog/index.html Latest 트리밍 여부 8세션째 미결.


## 6-17. 9/7 세션 (주간 루틴): 노출 폭락 원인 규명 + MPG CTR 수정 + 리스 초과주행 신규

- **첨부**: GSC Coverage 2종·Performance 1종(8/24자), GA4 개요, Bing 2종. zip에 8/11·8/18 과거분과 `freetooldev_com` 폴더가 섞여 있었으나 **다른 사이트라 제외**(3회 연속 혼입 — 다음에도 무시).
- 분석 결과는 5번 섹션에 전면 반영. 핵심 3가지: **노출 폭락은 5월 스파이크 윈도우 이탈**, **스파이크 제거 후 진짜 순위는 5~9위권**, **Bing 최초 오가닉 클릭 2건**.

### 작업 1 (최우선) — `blog/what-is-a-good-mpg-for-a-car.html` CTR 수정
- 근거: Bing **235노출(전체 57%) / 5.48위 / 클릭 0**. 같은 순위대 put-down은 44노출로 1클릭 → 메타 문제 확정.
- **타이틀에 "Average" 추가**: `What Is a Good MPG for a Car? Average MPG & Any Number (2026)`. Bing 최다 쿼리 "what is the average mpg for a car"(14노출)가 기존 타이틀에 없었음.
- 디스크립션도 "The average car gets 26-28 MPG. Is 23, 29, 32 or 36 MPG good?"로 교체 — 관측된 숫자를 직접 노출.
- **"What Is the Average MPG for a Car?" 전용 H2 섹션 신설** — 신차 26~28, 승용차만 32~35, 트럭/SUV 22~26, 도로 위 전체 22~24, 10년차 20~24로 분해. "average"가 어느 average냐에 따라 다르다는 게 핵심.
- **룩업 표에 29/32/36/43/49 추가**(Bing에서 실제 관측된 숫자인데 누락돼 있었음), 40+ 행에 60까지 명시. 기존 차종별 표와 동일 로직으로 파이썬 산출 후 삽입. **삽입 후 숫자 오름차순 재정렬 필요했음**(25→29→28 순서 꼬임 발생 → 스크립트로 정렬).
- 1,903 → 2,141단어.

### 작업 2 (신규) — 리스 초과주행 클러스터
- 근거: 구글 쿼리 `excess mileage charge calculator` 85위 존재하나 **전용 페이지 0개**(기존엔 리스 글 안에 언급만).
- 경쟁 확인(웹서치 1라운드): omnicalculator·goodcalculators·bizcalcs·ezcalculator·yescalculator·calcipedia 등 **범용 얇은 계산기가 다수**. 전부 "초과마일 × 요율" 한 줄 계산에서 끝남.
- **경쟁 회피 각도 — 4가지 출구 비교**: ① 덜 타기(일일 마일 예산 역산) ② 턴인 시 납부 ③ 마일 선구매(요율 절반) ④ **바이아웃 — 구매하면 초과요금이 소멸**. ④는 어느 경쟁사도 계산하지 않음.
- `tools/lease-excess-mileage-calculator.html` (859단어): 연 허용/기간/경과/주행/요율/선구매요율 + 잔존가·시세·수수료·처분수수료. 파이썬 + node 목업 DOM 5시나리오 대조 일치.
- `blog/what-happens-if-you-go-over-lease-mileage.html` (Buying, 1,248단어): 9,000마일 초과 기준 턴인 $2,250 vs 선구매 $1,080. **바이아웃 비교표** — 반납 시 $2,645 지출 + 차 없음 vs 바이아웃 시 $1,650 언더워터지만 **순 $995 유리**. 시세가 바뀌면 결론이 뒤집히므로 계산이 필요하다는 점 명시.
- **기존 툴과 로직 미중복 확인**(`lease-takeover-cost-calculator`는 인수 비용, `car-lease-vs-buy-calculator`는 리스vs구매). 규칙 4 준수.

### 사이트 반영
- blog/index.html Latest + Buying a Car, tools/index.html Buying & Financing 섹션, index.html 미리보기 교체 + 툴카드, stat `31+`→`32+`.
- sitemap 116→118 URL(lastmod 12건), llms.txt Tools 1 + Buying 1.
- 내부링크 10개 페이지. 신규 블로그 인바운드 11개, 계산기 7개.
- **Related Guides 헤딩 `<h2>` 변형(7개 파일) 때문에 1차 스크립트가 3개 파일을 놓침** → 2번 섹션에 3가지 변형 전부 기록해뒀으니 다음엔 한 번에 처리할 것.

### 8/31 사고 재발 방지 확인
- 템플릿 CSS를 **정규식 경계로 추출 + `assert 'gtag' not in css` 오염검사** 적용 → 이번엔 오염 없음. 신규 블로그 script 6/6, style 1/1, JSON-LD 2블록 정상.

### 검증
- 변경/신규 16개 파일 태그 밸런스·JSON-LD 통과, sitemap XML 유효(118 URL), 내부링크 1,057개 전수 스캔 깨짐 0건.

### ⚠️ 다음 세션 필독
1. **MPG 메타 재교체(9/7) 효과 확인이 최우선.** 235노출/5.48위/0클릭이 클릭을 내기 시작하면, 같은 방식을 Bing 상위 페이지에 확대: best-time-of-year-to-buy-a-car(36노출/6.83위 — 8/24에 새로 급부상), how-much-does-car-maintenance-cost-per-year(19노출/5.95위), how-much-does-it-cost-to-fill-up-a-car(15노출/5.07위).
2. **구글 running/expense calculator 군집 7개(84~100위)** — `car-total-cost-of-ownership-calculator` 메타·본문에 "running cost / car expense / vehicle expense" 표현을 넣어 커버리지를 넓히는 작업. 색인된 페이지라 즉시 효과 가능.
3. **`car break even calculator`(5노출, 구글 최다 쿼리)** — 우리에 break-even 전용 계산기 없음. 리스vs구매·리파이낸스·연비업그레이드 등 여러 글에 break-even 개념이 흩어져 있으니 통합 툴 후보.
4. **Bing 신호 중 미커버**: "how much would it affect the trade-in value of a brand new car with 700 miles and $1,000 in repairs"(2쿼리, 5~8위) — 사고이력이 트레이드인에 미치는 영향. 8/24 발행한 `is-a-diminished-value-claim-worth-filing`과 인접하나 **트레이드인 관점 전용 글은 없음**. "average maintenance and tires cost"(타이어 별도 언급)도 미커버.
5. 미착수 클러스터 후보(이월): IRS 사업용 마일리지 공제(연초 발행 유리), 차량 기부 세금공제, 견인·적재량, 겨울타이어. Accidents 확장(렌터카 커버리지·ACV 이의제기·우박 전손), Moving 확장(트레일러 견인·스냅버드).
6. blog/index.html Latest 트리밍 여부 9세션째 미결.


## 6-17-A. 9/7 세션 후속: 모바일 UI 버그 수정 (사용자 제보)

- **사용자가 모바일 스크린샷으로 제보.** `.row` 클래스가 `display:flex; justify-content:space-between`인데 **미디어쿼리에 `.form-grid`만 넣고 `.row`를 빠뜨려서**, 좁은 화면에서 라벨이 2~3줄로 접히며 값과 어긋나 보임.
- **8/24·8/31·9/7에 만든 툴 3개 전부 동일 버그**였음: `totaled-car-settlement-calculator`, `ship-car-vs-drive-calculator`, `lease-excess-mileage-calculator`. 한꺼번에 수정.
- 수정 내용(640px 이하): `.row`를 `flex-direction:column; align-items:flex-start`로 세로 스택(라벨 위 / 값 아래), 라벨 0.82rem·값 0.95rem, `white-space:normal`, `.calc-card` 패딩 축소.
- **⚠️ 다음에 `.row` 패턴으로 결과 행을 만드는 툴을 추가하면 미디어쿼리에 반드시 같은 블록을 넣을 것.** PC에서는 멀쩡해 보여서 놓치기 쉬움.

### 함께 고친 로직 결함 — "하루 5마일" 안내
- 같은 스크린샷에서 "16,833마일 초과" 상태인데 옵션1이 "5 mi/day to stay under"로 표시됨. **산술적으로는 맞지만**(총 허용 30,000 중 26,000 사용 → 남은 4,000을 25개월에 분배) 실질적으로 무의미한 안내.
- `dailyBudget < 12`이면 "N mi/day — not realistic"로 표기하고 행을 warn(빨강) 처리, 노트도 "나머지 세 옵션이 실제 선택지"라고 안내하도록 수정.
- 임계값 12는 블로그 본문(`what-happens-if-you-go-over-lease-mileage`)이 "하루 11마일은 운전 조정이 아니라 생활방식 변경"이라고 쓴 것과 일치시킨 값.
- 검증: 여유 있는 케이스(31·34 mi/day)는 그대로 good(초록) 유지 확인.

## 6-18. 9/14 세션 (사용자 지시: 신규 위주, 폭넓은 키워드 리서치): 신규 클러스터 "Repairs & Reliability" 신설

- **지시**: 신규 중심, 키워드 폭넓게 → 리스트 → 경쟁강도 → 강하면 롱테일 우회. 클러스터 단위, 새 클러스터 환영. GSC/보유 데이터 밖에서 발굴. 화면 깨짐 확인 필요한 페이지만 링크.
- **GSC/GA/Bing 자료 첨부 없음** — 외부 리서치만으로 진행. 9/7자 데이터 판단(5번 섹션) 그대로 유효.

### 후보 리스트 → 경쟁강도 판정 (웹서치 3라운드)
| 후보 | 상위 노출 | 판정 |
|---|---|---|
| 수리 vs 교체(50% 룰) 헤드텀 | Ramsey·Edmunds + 정비소 블로그 다수(chloesautorepair, expresslubearlington, hcsrepair, hv.auto) | 금융 권위 사이트 없음 → **각도 잡고 진입** |
| **50% 룰의 결함 = 교체 비용 미반영** | 검색 결과 본문이 직접 이 한계를 지적하나 **아무도 계산하지 않음** | **진입 (핵심 웨지)** |
| 타이어 비용/교체 시기 | 타이어샵 블로그 + mycarcalc·usecalcpro·howmuchisitworth 등 계산기 다수 | 코모디티 포화 → **기각** |
| 변속기·엔진 교체 비용 | coveragex·autozone·carparts·정비소 블로그 | 비용 나열은 포화 → **"남은 수명 대비" 각도로 전환** |

### 경쟁 회피 장치 — "50% 룰이 묻지 않는 것"
- 경쟁 콘텐츠는 전부 **수리비 ÷ 차량가치 비율**에서 멈춤. 그 비율에는 **교체 대상의 가격이 들어있지 않음.**
- 우리는 **월간 비용(cost per month)** 으로 양쪽을 계산: 유지(수리비+향후수리+보험/등록+가치하락−기말가치) vs 교체(납입액+운영비+포기한 중고차−기말 에쿼티).
- **결정적 발견**: 같은 차($4,500), 같은 수리($3,200, 비율 71% → 50% 룰은 "교체")인데 — **신차 $28,000 대비 유지가 월 $277 저렴**, **중고 $13,000 대비 교체가 월 $5 저렴**. 같은 조건에서 답이 뒤집힘. 결론을 가른 변수가 50% 룰에 아예 없음.
- 이 프레임은 어느 경쟁사도 쓰지 않으며, 우리 계산기 자산과 결이 정확히 맞음.

### 신규 툴 — `tools/repair-or-replace-car-calculator.html` (912단어)
- 입력: 수리비/수리후가치/향후수리(연)/현보험 + 교체가격/신차·중고/고장상태 가치/APR/기간/신규운영비/비교기간.
- **양쪽 모두 에쿼티를 계상**하는 것이 핵심(수리한 차도 기말 가치가 있고, 할부금 일부는 소유권이 됨). 경쟁사는 "수리비 vs 월납"을 자산 없이 비교함.
- 결과에 **50% 룰 판정과의 대조**를 자동 출력 — 둘이 갈리면 왜 갈리는지 설명.
- **기존 툴과 로직 미중복 확인**: `car-maintenance-cost-calculator`(연간 정비예산), `car-total-cost-of-ownership-calculator`(신차 TCO, price/APR/term 기반)와 계산 구조가 다름. `when-to-trade-in-your-car`에 "When Repairs Signal It's Time to Trade" H2가 있으나 트레이드인 타이밍 글이라 중복 아님(오히려 좋은 링크 대상). 규칙 4 준수.
- 검증: 파이썬 독립 구현 + node 목업 DOM **6시나리오 전부 일치**(중고교체/신차교체/추가수리급증/12개월시야/현금구매/수리비소액).

### 신규 블로그 2건
1. `blog/is-it-worth-fixing-your-car-or-buying-a-new-one.html` (1,118단어) — 50% 룰 정면 반박. 3열 비교표(유지 $360 / 신차 $638 / 중고 $355). "답을 가르는 4개 숫자"(교체 대상 가격·향후 수리비·수리가 사주는 기간·현금 여부). 돈으로 해결 안 되는 것(발이 묶이는 비용, 목돈 vs 월납 감당력)도 명시.
2. `blog/which-car-repairs-are-worth-it.html` (1,211단어) — 수리별 비용 + **"사주는 남은 수명"** 표(경쟁사가 절대 안 적는 열). 변속기 교체는 워런티 때문에 오히려 유리, 엔진 교체는 고주행차에서 불리, 헤드가스켓은 가격보다 원인이 문제, 러스트는 이벤트가 아니라 과정. **범용 테스트**: 수리비 ÷ 사주는 개월 수 vs 교체 월납.

### 사이트 반영
- blog/index.html·tools/index.html에 `🔧 Repairs &amp; Reliability` 카테고리 신설(각각 Moving 뒤 / 앞). Latest 2건.
- index.html 미리보기 3건 교체 + 툴카드, stat `32+`→`33+`.
- sitemap 118→121 URL(lastmod 11건), llms.txt `## Guides: Repairs & Reliability` 섹션 신설 + Tools 1.
- 내부링크 **14개 페이지 한 번에 성공**(3가지 헤딩 변형 + 들여쓰기 분기 처리). 인바운드 7·10·11개.

### 검증 (9/7·8/31 교훈 반영)
- 템플릿 CSS 정규식 경계 추출 + 오염검사 → 신규 블로그 script 6/6, style 1/1, JSON-LD 정상.
- **검증 스크립트에 "모바일 `.row` 미디어쿼리 존재 여부" 항목 신규 추가** — 툴 4개 전부 OK 확인. 앞으로 `.row` 쓰는 툴은 이 검사에 자동으로 걸림.
- 20개 파일 태그 밸런스·JSON-LD 통과, sitemap XML 유효(121 URL), 내부링크 1,099개 전수 스캔 깨짐 0건.

### ⚠️ 다음 세션 필독
1. **9/7 MPG 메타 재교체 효과 확인 여전히 미확인** — GSC/Bing 자료 받으면 최우선. 235노출/5.48위/0클릭이 클릭을 내는지.
2. **Repairs & Reliability 확장 후보**(리서치했으나 미발행): 타이어 교체 2개 vs 4개 결정(비용 나열은 포화지만 AWD 트레드 매칭·리어액슬 규칙 등 의사결정 각도는 여지 있음), 차가 몇 마일까지 가나(보유자 관점 — 현재 `what-mileage-is-too-high-for-a-used-car`는 구매자 관점뿐), 정비소 견적 읽는 법.
3. **이월 클러스터 후보**: IRS 사업용 마일리지 공제(연초 발행 유리), 차량 기부 세금공제, 견인·적재량, 겨울타이어. Accidents 확장(렌터카 커버리지·ACV 이의제기·우박 전손), Moving 확장(트레일러 견인·스냅버드).
4. **구글 running/expense calculator 군집 7개(84~100위)** — `car-total-cost-of-ownership-calculator` 커버리지 확대 작업 미착수(9/7부터 이월).
5. `car break even calculator`(구글 최다 쿼리 5노출) 통합 툴 후보 — 9/14 신규 계산기가 손익분기 성격을 일부 포함하나 전용 툴은 아직 없음.
6. blog/index.html Latest 트리밍 여부 10세션째 미결.


## 6-19. 9/21 세션 (주간 루틴): CTR 진단 반전 + 이월 과제 소화

- **⚠️ 첨부 사고**: 처음 업로드 폴더에 신규 자료가 없었고(최신이 8/24자), 세션 중반 사용자가 "실수로 다른 프로젝트를 줬다"며 **Bing 8/30 자료만 재전달**. 구글 GSC·GA4는 8/24자가 여전히 최신이므로 그것으로 판단함.
- **Bing 8/30 분석 결과 9/7 진단이 반증되어 5번 섹션을 전면 개정.** 핵심은 "CTR 문제는 메타가 아니라 쿼리의 모양" — 정의형 0.00% vs 의사결정형 5.33%.

### 작업 1 — `blog/how-much-does-car-maintenance-cost-per-year.html` 보강 (Bing 28노출/5.50위)
- Bing 최다 쿼리가 "average ... per year" 형태인데 타이틀에 "average"가 없었음 → `Average Car Maintenance Cost Per Year (2026) — Including Tires`로 교체.
- **"The Average, in One Number" 섹션 신설**: 연 $900~1,200이 기준선이며 **타이어는 대개 제외돼 있다**는 점(연 $150~300 추가 → 현실치 $1,050~1,500)을 명시. Bing 쿼리 "average maintenance and tires cost for car per year"(6위)에 직접 대응.
- ⚠️ 단, 8/30 진단에 비춰보면 "average maintenance cost" 자체는 정의형이라 클릭 기대는 낮음. 다만 이 페이지에는 **모델 특정 쿼리**("2017 dodge minivan" 3위, "jetta elantra sentra k4")가 붙고 있어 그쪽이 전환 가능성이 높음 — **다음에 보강한다면 차종별 유지비 각도로 갈 것.**

### 작업 2 — `tools/car-total-cost-of-ownership-calculator.html` 커버리지 확대 (9/7부터 이월)
- 구글 10쿼리(car running costs / vehicle expense / auto expense / car break even / car savings 등, 84~100위)에 대해 **해당 용어가 본문에 0회**였음.
- 타이틀을 `Car Running Cost Calculator — Total Vehicle Expense & Break-Even (5-Year)`로 교체, 디스크립션도 재작성.
- **"Running Costs vs Purchase Price" + "Finding the Break-Even Between Two Cars" 두 섹션 신설.** 쿼리 언어(running cost 7회, vehicle expense 3회, break-even 4회, cost per mile/year)를 실제 본문에 포함. "car break even calculator"는 구글 최다 노출 쿼리(5)였음.

### 작업 3 (신규) — `blog/how-much-does-an-accident-affect-trade-in-value.html` (Accidents & Claims, 1,195단어)
- 근거: Bing 8/24 "how much would it affect the trade-in value of a brand new car with 700 miles and $1,000 in repairs"(2쿼리 4노출/5~8위), 8/30 "how much can i get for a trade for my 2018 bmw x5 that needs..."(2노출/7.5위). **전용 페이지 0개**였고 `is-a-diminished-value-claim-worth-filing`은 보험 청구 관점뿐.
- 경쟁: 법률사무소(dubofflaw·schaarsilva·bartdurham)·감정사 사이트가 **DV 청구 리드젠 목적**으로 10~30% 손실을 주장. Carfax·nexusautotransport 등이 다른 숫자.
- **경쟁 회피 각도 — 두 숫자의 모순을 정면으로 해부**: 법률사무소 10~30% vs **Carfax 자체 시장데이터 평균 $500 미만(중대손상 $2,100)**. 3년차 $28,000 차 기준 3.1% vs 20%로 6배 차이. 아무도 이 모순을 설명하지 않음 → 우리가 "서로 다른 질문에 답하고 있다"로 정리하고 손상 등급별 표를 제시.
- 검증된 인사이트: **퍼센트는 유지되고 달러 손실은 줄어든다**(1년차 $3,360 → 7년차 $1,267) → "기다리면 희석된다"는 통념 반박(그 사이 감가로 $13,952 손실, 5배 이상). **수리비는 가치 손실의 지표가 아니다**(구조손상 여부가 결정, 신차 $1,000 수리가 $4,600 손실).
- **의사결정형 콘텐츠 모양** — 8/30 발견과 정확히 일치하는 방향. 4가지 출구(DV 청구/개인매각/여러 곳 견적/수리 문서화) 제시.

### 사이트 반영
- blog/index.html Latest + Accidents & Claims, index.html 미리보기 3건 교체.
- sitemap 121→122 URL(lastmod 11건), llms.txt Accidents 1건 + TCO 설명에 running cost/vehicle expense/break-even 문구 추가.
- 내부링크 13개 페이지(신규 블로그 10곳 + TCO 계산기 3곳). 신규 블로그 인바운드 12개.

### 검증
- 17개 파일 태그 밸런스·JSON-LD 통과, sitemap XML 유효(122 URL), 모바일 `.row` 미디어쿼리 검사 통과, 내부링크 1,122개 전수 스캔 깨짐 0건.
- 템플릿 CSS 정규식 경계 추출 + 오염검사 적용(8/31 사고 방지) → 오염 없음.

### ⚠️ 다음 세션 필독
1. **콘텐츠 기획 시 "의사결정형 쿼리 모양"을 최우선 기준으로 삼을 것.** 정의형(what is X)은 노출만 쌓이고 클릭이 0이다. 제목과 H2를 "should I / how much for my situation" 형태로 잡을 것. 이번 데이터가 가장 강하게 말해주는 지침.
2. **MPG 페이지 메타 재수정 금지**(2회 실패). 370노출/0클릭은 쿼리 구조 탓이며 고칠 수 없음.
3. **차종·금액이 박힌 쿼리가 늘고 있음**("2017 dodge minivan", "jetta elantra sentra k4", "2018 bmw x5", "gmc yukon 1000 miles"). 차종별 유지비/연료비 각도는 아직 미커버 — **다음 클러스터 후보 1순위.**
4. **연봉 기반 예산 클러스터가 새 승자**(salary 페이지 41노출/2클릭/4.68위). 확장 여지 검토 — 단 `how-much-car-can-i-afford`·`what-is-a-good-car-payment-per-month`·`car-affordability-calculator`와 카니발라이제이션 주의.
5. 이월 클러스터 후보: IRS 사업용 마일리지 공제(연초), 차량 기부 세금공제, 견인·적재량, 겨울타이어. Repairs 확장(타이어 2 vs 4, 보유자 관점 주행거리 수명, 정비 견적 읽는 법). Accidents 확장(렌터카 커버리지·ACV 이의제기·우박 전손).
6. blog/index.html Latest 트리밍 여부 11세션째 미결.


## 6-20. 9/28 세션 (사용자 지시: 신규 위주, 폭넓은 키워드 리서치): 신규 클러스터 "Trucks & Towing" 신설

- **지시**: 신규 중심, 키워드 폭넓게 → 리스트 → 경쟁강도 → 강하면 롱테일 우회. 새 클러스터 환영. GSC/보유 데이터 밖에서 발굴.
- **GSC/GA/Bing 신규 자료 없음** — 외부 리서치 기반. Bing 8/30 판단(5번 섹션) 그대로 유효.

### 착안점 — 9/21 인수인계의 이월 항목을 실마리로 사용
Bing 8/30에 **대형 SUV·트럭 오너 쿼리가 늘고 있었음**("gmc suburban how much do you pay to fill up full"은 실제 클릭 발생, "how much will it cost me to travel 1000 mile in a gmc yukon", "2018 bmw x5"). 이 오디언스를 정면으로 잡는 클러스터로 견인/트럭을 선택.

### 후보 리스트 → 경쟁강도 판정 (웹서치 2라운드)
| 후보 | 상위 노출 | 판정 |
|---|---|---|
| 견인 용량 계산기(payload/GVWR/GCWR) | fleetworthy·themotorguy·towingservicehub·haul-wise·autoreviewnest + KBB·Firestone·Curt | **포화 → 헤드텀 회피** |
| 차종별 견인 스펙 나열 | autoreviewnest 등 스펙 사이트 다수 | 코모디티 → 기각 |
| **"트럭을 소유할 것이냐"는 재무 비교** | **전무.** 렌트 관련 콘텐츠는 전부 렌탈 요율·U-Haul vs Home Depot 물류 안내뿐 | **진입 (핵심 웨지)** |
| 견인 시 실제 여력(적재량 잠식) | themotorguy 정도가 계산, 나머지는 설명만 | 의사결정형으로 재구성해 진입 |

### 경쟁 회피 장치
- 견인 업계 사이트는 **기계적 스펙**을, 렌탈 콘텐츠는 **요율 안내**를 한다. **둘을 잇는 재무 의사결정("트럭이 필요한가")은 아무도 안 한다** — 우리 영역이고 9/21에 확인한 "의사결정형 쿼리 모양"과도 정확히 일치.
- **결정적 수치**: 하프톤 픽업 $48,000 vs 크로스오버 $34,000, 연 13,000마일 기준 5년 총비용 $52,676 vs $38,815 → **프리미엄 $13,860 = 월 $231**. Home Depot 실제 요율($129/일)로 환산하면 **107 렌탈일 = 연 21회**가 손익분기. 대부분의 사람은 연 6~12회 견인하므로 렌트가 압승.
- **연료 페널티만 따로 $625/년($3,127/5년)** — 견인을 한 번도 안 해도 매년 내는 돈. 이 프레이밍이 기존 콘텐츠에 전무.

### 신규 툴 — `tools/truck-vs-rent-calculator.html` (824단어)
- 트럭/대안차량 각각의 가격·MPG·보험등록·정비 + 주행거리·유가·연간 견인횟수·회당 렌트비·비교기간·견인여부.
- 출력: 양쪽 5년 총비용, **프리미엄, 연료 페널티, 그 돈으로 살 수 있는 렌탈 횟수, 손익분기 연간 횟수**.
- **견인 체크 시 별도 경고 출력** — 렌탈 픽업은 견인 장비가 없어 렌트 컬럼이 실제를 과소평가한다는 점을 명시(정직성 확보).
- 기존 툴과 로직 미중복 확인: `car-total-cost-of-ownership-calculator`는 단일 차량 TCO, 이쪽은 **두 차량 + 렌탈 대체재 비교**. 규칙 4 준수.
- 검증: 파이썬 독립 구현 + node 목업 DOM **5시나리오 전부 일치**(기본/연24회/견인/3년/대안도 대형차).

### 신규 블로그 2건
1. `blog/do-you-actually-need-a-truck.html` (1,121단어) — 손익분기 21회, 렌탈 요율별 환산표(75분 $19 → 연 146회분). "**작년 캘린더로 실제 횟수를 세라, 상상한 횟수 말고**"가 핵심 조언. 중간 옵션(중형 트럭·SUV+트레일러·중고 세컨 트럭·배송) 제시. 결론을 "사지 마라"가 아니라 **"월 $231을 편의에 쓰는 것임을 알고 사라"**로 맺음.
2. `blog/how-much-can-my-suv-actually-tow.html` (1,038단어) — **텅웨이트가 견인정격이 아니라 적재량을 잠식**한다는 구조가 핵심. 5,000 정격 SUV가 4인+캠핑짐이면 **2,667로 하락**, 11,000 정격 픽업이 5인+장비면 **5,000으로 하락**. 도어잼 옐로 스티커·트레일러 실중량·80% 룰·부속 조건(WD히치·트레일러 브레이크·토우 패키지).

### 사이트 반영
- blog/index.html·tools/index.html에 `🛻 Trucks &amp; Towing` 카테고리 신설(Repairs 뒤/앞). Latest 2건. **div 밸런스 159/159 확인**(9/14 중첩 사고 방지).
- index.html 미리보기 3건 교체 + 툴카드, stat `33+`→`34+`.
- sitemap 122→125 URL(lastmod 11건), llms.txt `## Guides: Trucks & Towing` 섹션 신설 + Tools 1.
- 내부링크 12개 페이지. 인바운드: 계산기 6, do-you-need-a-truck 12, suv-tow 7.

### 검증
- 템플릿 CSS 정규식 경계 추출 + 오염검사 → 오염 없음(신규 블로그 script 6/6, style 1/1).
- 18개 파일 태그 밸런스·JSON-LD 통과, sitemap XML 유효(125 URL), **모바일 `.row` 미디어쿼리 검사 통과**, 내부링크 1,160개 전수 스캔 깨짐 0건.

### ⚠️ 다음 세션 필독
1. **의사결정형 쿼리 모양 원칙 유지**(9/21 발견). 정의형은 노출만 쌓이고 클릭 0. 이번 신규 3건 모두 의사결정형으로 작성함.
2. **MPG 페이지 메타 재수정 금지**(2회 실패). 370노출/0클릭은 구조적.
3. **Trucks & Towing 확장 후보**: 트레일러 구입 vs 렌트, 토우 패키지가 값어치를 하나, 견인 시 연비 손실(캠퍼 견인 MPG 반토막), 5th wheel vs 범퍼풀. 전부 의사결정형으로 가능.
4. **차종별 각도는 여전히 미착수** — Bing에 "2017 dodge minivan", "jetta elantra sentra k4", "gmc yukon" 등 차종 특정 쿼리가 계속 등장. 차종별 유지비/연료비는 콘텐츠 팜 리스크가 있으니 **차종을 입력받는 도구 형태**로 접근할 것.
5. 이월 클러스터 후보: IRS 사업용 마일리지 공제(연초 발행 유리), 차량 기부 세금공제, 겨울타이어. Repairs 확장(타이어 2 vs 4, 보유자 관점 수명, 정비 견적 읽는 법). Accidents 확장(렌터카 커버리지·ACV 이의제기·우박 전손).
6. blog/index.html Latest 트리밍 여부 12세션째 미결.


## 6-21. 10/5 세션 (사용자 지시: 신규 위주, 폭넓은 키워드 리서치): 신규 클러스터 "Business & Tax" 신설

- **지시**: 신규 중심, 키워드 폭넓게 → 리스트 → 경쟁강도 → 강하면 롱테일 우회. 새 클러스터 환영.
- **GSC/GA/Bing 신규 자료 없음** — 외부 리서치 기반. Bing 8/30 판단(5번 섹션) 그대로 유효.

### 후보 리스트 → 경쟁강도 판정 (웹서치 3라운드)
| 후보 | 상위 노출 | 판정 |
|---|---|---|
| Turo 호스팅 수익성 | carshare.substack.com(Carshare Chronicles)이 전문 매체로 장악, 코스 판매 병행 + 유튜브 다수 | **토픽 권위 강함 → 기각** |
| 마일리지 공제 헤드텀 | TurboTax·Nolo·Ramp·driversnote·MileIQ·ustax.tools·nationaltaxtools·shifttracker | **포화 → 각도 전환** |
| **1년차 선택의 영구 락인** | 대부분 각주로만 언급, **다년 비교를 계산해주는 곳이 사실상 없음** | **진입 (핵심 웨지)** |
| 차량 기부 세금공제 | 미조사(이월) | 다음 후보 |

### 경쟁 회피 장치 — "1년차 비교가 함정이다"
- 경쟁 콘텐츠는 전부 **단일 연도 비교**(올해 실비 vs 올해 마일리지)를 보여줌. 그런데 **1년차에 실비법을 택하면 그 차량은 영구히 표준마일리지를 못 쓴다**(Pub 463). 감가상각은 1년차에 몰려 있으므로 **단일 연도 비교는 거의 항상 실비법을 유리하게 보이게 만든다** — 즉 가장 흔한 비교 방식이 되돌릴 수 없는 오선택을 유도한다.
- **검증된 수치**: $28,000 승용차 / 사업 80% / 연 15,000 사업마일 →
  - 1년차만: 표준 $11,137 vs **실비 $18,880 (실비 승)**
  - 5년 합계: **표준 $56,738 (승)** vs 실비 $49,600
  - 답이 뒤집히고, 1년차 숫자를 따르면 $7,138 손실 + 선택권 영구 상실.
- 반대로 **헤비 SUV $62,000 / 연 8,000 사업마일**은 1년차·5년 모두 실비 압승($85,529 vs $30,260) — §179 $30,500 + 보너스 40%가 승용차 럭셔리 캡을 우회하기 때문. 즉 "실비가 항상 함정"이 아니라 **계산이 필요한 문제**라는 정직한 결론.

### 검증된 2026 세법 사실 (다음 세션 재사용 가능)
- **2026 표준율은 연중 변경**: 1/1~6/30 **72.5¢**, 7/1~12/31 **76¢**(균등 주행 시 블렌드 74.25¢, 단 로그를 6/30에 나눠 적용해야 정확). 의료·이사 23.5¢(7/1~), 자선 14¢(의회 입법 고정).
- **1년차 락인**: 보유 차량은 1년차에 표준을 택해야 이후 양방향 전환 가능. 실비를 먼저 택하면 표준 영구 불가.
- **리스는 더 엄격**: 표준을 택하면 **갱신 포함 리스 전 기간** 표준 유지. 리스엔 감가상각 없고 리스료의 사업분을 공제.
- §179 헤비 SUV(>6,000 GVWR) 2026년 상한 **$30,500**, 보너스 감가상각 **40%**(OBBBA 스케줄), 승용차 1년차 상한 약 **$20,300**.
- **5대 이상 동시 사용 시 표준 사용 불가**. 같은 차량·같은 해에 방식 혼용 불가(차량별로는 다르게 가능).
- **통근은 절대 공제 불가**. 단 적격 홈오피스가 주된 사업장이면 첫 이동부터 사업 주행.
- **W-2 직원은 현행법상 미상환 차량비 공제 불가**(사실상 자영업자·사업주 주제).
- 사업사용률 50% 미만 하락 시 **감가상각 리캡처** 발생. §274(d) 동시기록 로그 요구(사후 재구성 로그는 부인 대상).

### 신규 툴 — `tools/mileage-deduction-method-calculator.html` (802단어)
- 차량가·차종(승용/헤비)·사업마일·사업사용률·운영비·보유/리스 입력 → 양 방식 5년 비교.
- **"⚠️ The Year-One Trap" 전용 카드**: 1년차 단독 결론과 5년 결론을 나란히 출력하고, **둘이 상충하면 행을 빨간색으로 표시하고 락인 경고 박스에 손실액을 명시**. 이게 툴의 존재 이유.
- 리스 선택 시 별도 경고(감가상각 0, 리스 전기간 고정 규칙, CPA 확인 권고)로 분기.
- 세무 주제이므로 **디스클레이머를 강하게** 작성(추정치·MACRS 단순화·리캡처·직원 불가·CPA 확인).
- 기존 툴과 로직 미중복 확인: `car-loan-interest-deduction-calculator`는 OBBBA 개인 이자공제, `rideshare-car-cost-per-mile-calculator`는 마일당 원가. 규칙 4 준수.
- 검증: 파이썬 독립 구현 + node 목업 DOM **4시나리오 전부 일치**(승용차 15k/헤비SUV 8k/승용차 8k/리스), 상충 감지 정상 작동.

### 신규 블로그 2건
1. `blog/standard-mileage-vs-actual-expenses.html` (1,145단어) — 락인 규칙, 1년차 vs 5년 대조표, 헤비 SUV 반례, 2026 연중 요율 변경, 통근·직원·주차/통행료·대출이자 처리.
2. `blog/what-car-expenses-can-you-write-off.html` (958단어) — 자격 게이트(직원 vs 자영업자), 통근 규칙과 **홈오피스 예외**, 사업사용률과 리캡처, 방식별 공제 항목표(**주차·통행료·대출이자는 표준율 위에 추가 공제**), §274(d) 기록 요건.

### 사이트 반영
- blog/index.html·tools/index.html에 `💼 Business &amp; Tax` 카테고리 신설(Trucks 뒤/앞). **div 밸런스 166/166 확인.**
- index.html 미리보기 3건 교체 + 툴카드, stat `34+`→`35+`.
- sitemap 125→128 URL(lastmod 10건), llms.txt `## Guides: Business & Tax` 섹션 신설 + Tools 1.
- 내부링크 12개 페이지(기존 OBBBA 이자공제 클러스터·기그 클러스터와 상호 연결). 인바운드 6/10/10.

### 검증
- 템플릿 CSS 정규식 경계 추출 + 오염검사 → 오염 없음.
- 18개 파일 태그 밸런스·JSON-LD 통과, sitemap XML 유효(128 URL), 모바일 `.row` 미디어쿼리 통과, 내부링크 1,200개 전수 스캔 깨짐 0건.

### ⚠️ 다음 세션 필독
1. **의사결정형 쿼리 모양 원칙 유지**(9/21 발견). 이번 3건 모두 의사결정형.
2. **MPG 페이지 메타 재수정 금지**(2회 실패).
3. **Business & Tax는 시즌성이 큼** — 1~4월(신고 시즌)에 확장하면 효율이 가장 높다. 확장 후보: 차량 기부 세금공제, S-corp 차량 소유 vs 개인 소유 후 상환, 홈오피스 마일리지, 분기 예납. **2026 표준율이 연중 변경됐으므로 2027년 초에 요율 갱신 필수**(위 검증 사실 참고).
4. **차종별 각도는 여전히 미착수** — 차종 입력형 도구로 접근할 것(콘텐츠 팜 리스크 회피).
5. Trucks & Towing 확장 후보: 트레일러 구입 vs 렌트, 토우 패키지 값어치, 견인 시 연비 손실.
6. 이월: 겨울타이어, Repairs 확장(타이어 2 vs 4, 보유자 관점 수명, 정비 견적 읽는 법), Accidents 확장(렌터카 커버리지·ACV 이의제기·우박 전손).
7. blog/index.html Latest 트리밍 여부 13세션째 미결.


## 6-22. 10/12 주간 세션: 최고 전환 클러스터(연봉/예산) 확장

- **자료**: 구글 GSC 9/7자(Coverage·Performance), GA4 개요, **Bing 9/6자**. zip에 8/11~8/24 과거분과 `freetooldev_com`이 또 섞여 있었으나 **다른 사이트라 제외**(4회 연속).
- 분석은 5번 섹션에 반영. 핵심은 **Bing 노출 +83%/클릭 2.75배 성장**과 **연봉 페이지가 143노출/7클릭으로 최고 전환 자산**이라는 것.

### 작업 선정 근거 (수익화 우선순위)
- Bing 클릭 22건 중 **12건이 연봉(7) + 다운페이먼트(5) 두 페이지**에서 발생. 사이트에서 유일하게 검증된 전환 클러스터.
- **그 클러스터 안에 실제 갭 발견**: 클릭된 쿼리 중 "is the maximum amount ot spend on a car no more than one year['s salary]"(1위)와 "how many months salary should a car cost cash payment"(2위)가 있는데, **기존 salary 글은 10%/15%/35%/20-4-10 네 규칙만 나열하고 "1년치 연봉"·"몇 개월치 연봉" 규칙은 아예 다루지 않음.** 게다가 규칙들을 나열만 하고 화해시키지 않음.
- 구글에도 과거부터 "car affordability rules of thumb 2026" 계열이 1~3위권으로 존재(5번 섹션 이력).
- **카니발라이제이션 회피**: 기존 `car-affordability-calculator`는 단일 방법을 적용, 신규는 **여섯 규칙을 비교**. `how-much-car-can-i-afford`·`what-is-a-good-car-payment-per-month`와도 각도가 다름(규칙 간 불일치 해부). 규칙 4 준수.

### 검증된 핵심 수치 — 규칙들이 최대 7.7배 어긋난다
연봉 $60,000 / APR 7.2% / 운영비 월 $350 기준 차값 상한:
| 규칙 | 상한 |
|---|---|
| 20/4/10 | **$7,800** |
| 15% of take-home | $11,867 |
| 35% of annual income | $21,000 |
| 10% of gross | $27,923 |
| Half your salary | $30,000 |
| One year's salary | **$60,000** |

- 격차의 주원인은 **총 차량비를 세느냐(20/4/10, 15%) 납입금만 세느냐(10%)**, 그리고 **연봉배수 규칙은 현금 구매 전제**라는 점.
- **엣지 케이스 발견 및 처리**: 연봉 $40,000에 운영비 $350이면 10% 상한($333)을 운영비만으로 초과 → 20/4/10이 $0. 초기 구현이 이를 "$0을 추천"으로 표시하는 버그가 있어, **"No room / Fails outright"로 표기하고 이유와 대안(더 싼 차·다운페이먼트 확대·연기)을 안내하도록 수정.** 스프레드 계산에서도 $500 미만은 제외.

### 신규 툴 — `tools/car-affordability-rules-comparison.html` (745단어)
- 연봉·실수령률·APR·운영비·기존부채·현금여부 입력 → 여섯 규칙을 가격 오름차순 정렬해 표시, **추천/최관대 태그**, 격차 배수 헤드라인.
- **현금 선택 시 추천이 20/4/10 → Half your salary로 전환**(연봉배수 규칙이 현금 전제이므로). Bing 클릭 쿼리 "how many months salary should a car cost cash payment"에 직접 대응.
- 기존부채 입력 시 "어떤 규칙도 이를 반영하지 않는다"는 경고 별도 출력.
- 검증: 파이썬 독립 구현 + node 목업 DOM 5시나리오 일치(40k blocked/60k/60k현금/120k/부채900).

### 신규 블로그 — `blog/car-affordability-rules-which-one-should-you-use.html` (Buying, 1,123단어)
- 6규칙 비교표, 격차의 4가지 원인(납입 vs 가격 / 운영비 포함 여부 / 현금 전제 / 시대착오), 20/4/10 세 요소가 각각 무엇을 막는지, 현금 구매자용 별도 지침, 모든 규칙이 빠뜨리는 것(주거비·기존부채·비상금·고용안정성·보유기간).

### 코사이너 클러스터 보강 (신규 발행 없이 연결만)
- 구글 4쿼리 신규 등장 + Bing 1클릭(2.00위)로 **양쪽 엔진 동시 신호**. 그러나 콘텐츠는 이미 3개 존재(`do-you-need-a-cosigner-for-a-car-loan`, `joint-auto-loan-vs-cosigner`, `auto-loan-cosigner-calculator`)라 **신규 대신 상호 연결을 보강**. 구글 81.5위는 콘텐츠 부족이 아니라 크롤링/권위 문제로 판단.

### 사이트 반영
- blog/index.html Latest + Buying a Car, tools/index.html Buying & Financing, index.html 미리보기 3건 교체 + 툴카드, stat `35+`→`36+`.
- sitemap 128→130 URL(lastmod 11건), llms.txt Tools 1 + Buying 1.
- 내부링크 10개 페이지(연봉·다운페이먼트·코사이너 클러스터 집중). 인바운드 6/9.

### 검증
- CSS 정규식 경계 추출 + 오염검사 통과. 15개 파일 태그 밸런스·JSON-LD 통과, sitemap XML 유효(130 URL), 내부링크 1,228개 전수 스캔 깨짐 0건.

### ⚠️ 다음 세션 필독
1. **연봉·다운페이먼트 클러스터를 계속 넓힐 것.** 검증된 유일한 전환 엔진(클릭 22건 중 12건). 남은 각도: 연봉 구간별 구체 예시(Bing에 "how much car on 90000 per year salary" 등 금액 박힌 쿼리 다수), 가구 소득 기준, 첫 차 예산.
2. **MPG 메타 3번째 수정 금지.** 552노출/1클릭은 쿼리 구조 탓.
3. **`car break even calculator`(구글 최다 8노출/89위)와 running/expense 군집** — 10/5 TCO 보강이 아직 미반영. **다음 자료에서 순위 변동을 반드시 확인**할 것. 개선 없으면 별도 break-even 전용 툴을 검토.
4. **바이위클리 쿼리 신규 2개**(58·61위) — `biweekly-vs-monthly-car-payments`(50.67위) 보강 여지. 의사결정형 쿼리이므로 전환 가능성 있음.
5. `car life expectancy calculator` 신규 쿼리 — 단 carlifespancheck.com이 DB·계산기·유료 패스까지 갖춘 전문 사이트라 **헤드텀은 회피**. 진입한다면 "교체 자금을 언제부터 모을까" 같은 재무 의사결정 각도로만.
6. 이월 클러스터 후보: 차량 기부 세금공제, 겨울타이어, Trucks 확장(트레일러 구입 vs 렌트·토우 패키지·견인 시 연비), Repairs 확장(타이어 2 vs 4·정비 견적 읽는 법), Accidents 확장(렌터카 커버리지·ACV 이의제기).
7. blog/index.html Latest 트리밍 여부 14세션째 미결.


## 6-23. 10/19 주간 세션: 연봉 클러스터 역방향 보강 + 10/5 판단 오류 규명

- **자료**: 구글 GSC 9/14자, GA4 개요, **Bing 9/13자**. zip에 8/11~9/7 과거분과 `freetooldev_com`이 또 섞여 있었으나 제외(5회 연속).

### ⚠️ 먼저: 10/5 작업이 무효였음을 확인하고 원인 규명
- 이월과제 #3(구글 running/expense·break-even 군집 순위 변동 확인)을 실행한 결과 **9개 쿼리 전부 소수점까지 무변동**.
- 원인은 **TCO 계산기가 미크롤링 상태**였던 것. 8/11에 확립한 "미색인 페이지 보강은 효과 0" 원칙을 10/5에 확인하지 않고 작업한 내 판단 오류.
- **5번 섹션에 재발 방지 절차를 명문화**(보강 전 GSC 페이지목록 + Coverage 미크롤링목록 양쪽 확인). 이번 세션의 가장 중요한 산출물.

### 작업 선정 근거 (수익화 우선순위)
- Bing 클릭 38건 중 **19건이 salary + put-down 두 페이지**. 이월과제 #1이 정확했고 계속 유효.
- **그 안에서 미커버 방향 발견**: 클릭된 쿼리에 "how much should my slary be for a 56000 dollar car"(2위), "if im kaing 70k before tax..."(2위)가 있는데 **우리 콘텐츠는 전부 연봉→차값 방향이고 차값→필요연봉 역방향이 전무**했음.
- 경쟁 확인(웹서치 1라운드): 정방향은 Autotrader·Edmunds·CarSaver·CarWhere·whatcarcaniafford.com으로 포화. **역방향도 다루긴 하나 답이 제각각**($50k 차 → Autotrader식 3배, AOL $160k, whatcarcaniafford $150~180k) **이고 아무도 규칙별로 화해시키지 않음** → 진입.

### 검증된 핵심 수치 — 역방향은 약 3배, 저가차일수록 배수가 커진다
운영비 월 $350 / APR 7.2% 기준 20/4/10이 요구하는 연봉:
| 차값 | 필요 연봉 | 배수 |
|---|---|---|
| $25,000 | $99,694 | **4.0×** |
| $50,000 | $157,388 | 3.1× |
| $100,000 | $272,776 | 2.7× |

- **핵심 인사이트**: 운영비가 차값과 무관하게 고정($350)이므로 **저가차일수록 10% 상한에서 운영비 비중이 커져 배수가 악화**된다. 즉 "싼 차를 사면 상한을 피할 수 있다"는 통념이 틀렸고, 일정 소득 밑에서는 규칙이 "차 소유 자체가 무리"라고 말하는 셈.
- 규칙 간 격차는 차값 $50,000에서 $50,000(1년치 연봉) ~ $157,388(20/4/10)로 3.1배.

### 작업 1 — `tools/car-affordability-rules-comparison.html`에 역방향 모드 추가 (신규 툴 X)
- **신규 페이지를 만들지 않고 10/12 툴에 방향 선택(정방향/역방향)을 추가.** 수학적으로 역함수 관계라 별도 페이지를 만들면 카니발라이제이션 위험이 컸음. 규칙 4 준수.
- 역방향: 차값 입력 → 6규칙이 각각 요구하는 연봉, 현금 선택 시 추천 전환(20/4/10 → Half your salary), 필요연봉÷차값 배수와 그 배수가 저가차에서 커지는 이유를 노트에 설명.
- 검증: 파이썬 독립 구현 + node 목업 DOM 4시나리오 일치(역방향 $56k/$25k/$100k현금/정방향 복귀).

### 작업 2 (신규) — `blog/what-salary-do-you-need-for-a-50k-car.html` (Buying, 1,112단어)
- 차값 6구간 × 4규칙 역방향 표, 배수 악화 구조, 20/4/10이 왜 그렇게 많이 요구하는지 분해($50k 차 = 월납 $962 + 운영비 $350 = $1,312 → 10% 상한 → $157,388), 소득이 부족할 때 효과 순서(싼 차 > 다운페이먼트 > 금리 > 운영비 > 기간연장은 최후), 현금 구매자 지침(이자 $9,500 차이).
- **의사결정형 모양 유지** — 제목·H2 전부 "내 상황에서 얼마" 형태.

### 사이트 반영
- blog/index.html Latest + Buying a Car, index.html 미리보기 3건 교체(툴 신규 없으므로 stat 36+ 유지).
- sitemap 130→131 URL(lastmod 10건), llms.txt Buying 1건 + Tools 설명에 양방향 문구 추가.
- 내부링크 10개 페이지(전부 구글/Bing 노출 확인 페이지). 인바운드 12개.

### 검증
- CSS 정규식 경계 추출 + 오염검사 통과. 14개 파일 태그 밸런스·JSON-LD 통과, sitemap XML 유효(131 URL), 내부링크 1,247개 전수 스캔 깨짐 0건.

### ⚠️ 다음 세션 필독
1. **보강 작업 전 크롤링 여부 확인(5번 섹션 규칙).** 10/5 실수 재발 방지. 구글 대상 보강은 색인된 24개 페이지에만 의미 있음.
2. **연봉·다운페이먼트 클러스터 계속 확장.** 남은 각도: 가구 합산 소득 기준, 첫 차 예산, 마일당 비용 프레임("how much does it cost for a typical car per mile" 클릭 확인).
3. **사전승인 클러스터가 새 전환 후보** — Bing 2쿼리 클릭(둘 다 1위), 페이지 11노출/1클릭/4.55위, 구글 6노출/23위. **Bing/구글 양쪽에서 살아있고 콘텐츠가 1개뿐**이라 확장 여지가 가장 크다.
4. **정비비 클러스터 성장 중** — car-maintenance-cost-calculator 48→96노출, "auto cost and maintenance calculator"·"average car maintenance cost 2026" 클릭 발생.
5. **MPG 메타 3번째 수정 금지.** 739노출/1클릭은 쿼리 구조 탓.
6. 이월: 차량 기부 세금공제, 겨울타이어, Trucks 확장(트레일러 구입 vs 렌트·토우 패키지·견인 연비), Repairs 확장(타이어 2 vs 4·정비 견적 읽는 법), Accidents 확장(렌터카 커버리지·ACV 이의제기). `car life expectancy`는 전문 사이트 포화라 헤드텀 회피.
7. blog/index.html Latest 트리밍 여부 15세션째 미결.


## 6-24. 10/26 주간 세션: 사전승인 클러스터 확장 — 딜러 금리 마크업

- **자료**: 구글 GSC 9/21자, GA4 개요, Bing 9/21자. 분석은 5번 섹션에 반영.

### 작업 선정 근거 (수익화 최우선)
- **10/19 이월과제 #3이 적중**: 사전승인 페이지가 11→27노출, 1→3클릭, 4.55→3.59위로 성장. 클릭 쿼리 4건이 전부 1~8위.
- **수익화 관점에서 최상위 주제** — 오토론 사전승인/금리는 5-1 정책상 리파이낸스·대출 마켓플레이스 제휴(단가 최상위 $60~150)와 직결. 구글에도 `car refinance pre approval` 3.33위가 계속 유지되고 있음.
- **그러나 기존 `how-to-get-pre-approved-car-loan`이 2,305단어로 이미 충실**(서류·사전승인 vs 사전자격·딜러 활용법 전부 커버). 두 번째 사전승인 글은 카니발라이제이션 위험 → **각도를 딜러 금리 마크업으로 전환.**
- **중복 확인 결과**: 마크업/buy rate는 4개 글에 한두 문장씩 언급만 있고 **전용 페이지·계산기 0개**. 기존 툴과도 미중복(`zero-percent-apr-vs-rebate`는 0%vs리베이트, `car-refinance-calculator`는 기존 대출 리파이). 규칙 4 준수.

### 경쟁 회피 장치 (웹서치 1라운드)
- 경쟁: NerdWallet·Consumer Reports + carslens·vindxit·outsidefinancial·realcartips 등 다수. **전부 "마크업이란 무엇인가"를 설명하고 예시 숫자 하나($840/$1,600/$1,900)를 제시하는 데서 끝남.**
- **전용 계산기가 아무 데도 없음**(Redline에 money factor 계산기가 있으나 리스 전용). → 계산기로 진입.
- **추가 차별화 — 정직한 반대편을 넣음**: 경쟁 콘텐츠는 "딜러 금융 = 함정"으로 몰지만, **제조사 프로모(0%/1.9%)는 보조금이라 마크업 대상이 아니고 어떤 크레딧유니온도 0%를 못 이긴다.** 이 케이스를 계산기와 글 양쪽에 명시적으로 넣음. "사전승인의 역할은 쓰는 게 아니라 딜러가 이겨야 할 기준선을 만드는 것"이라는 프레임이 우리만의 각도.

### 검증된 사실·수치
- **MIT 2023 분석(NerdWallet 인용): 딜러 주선 대출의 약 78%가 마크업, 평균 1.13%p.**
- **Center for Responsible Lending: 평균 2.47%p($714 추가), 신차 1.01%p vs 중고차 2.91%p** — 중고차가 3배 가까이 심함.
- 렌더 정책상 마크업 상한 통상 2~2.5%p.
- 대출 $32,000 기준 추가이자: 1.13%p/60개월 $1,025, 2%p/60개월 **$1,825**(월 $30.41), 2%p/84개월 **$2,653**, 2.91%p/84개월 $3,894.
- **기간이 길수록 같은 마크업의 피해가 커짐**(2%p 기준 36개월 $1,058 → 84개월 $2,653).
- 0% vs 리베이트: $32,000/60개월에서 리베이트 $2,500이면 0%가 $2,965 유리, **리베이트 $5,000이면 두 안이 $2 차이로 거의 동일** — 리베이트 크기가 결론을 가른다.

### 신규 툴 — `tools/dealer-rate-markup-calculator.html` (1,008단어)
- 사전승인 금리 vs 딜러 제시 금리 + 대출액·기간·프로모 여부·포기 리베이트 입력.
- 3분기 출력: 양쪽 총비용 비교 / **마크업 카드**(스프레드 포인트, 월 추가액, 총 추가액, MIT·CRL 평균 대비 위치) / 해설.
- **분기 처리**: 프로모 선택 시 마크업 카드를 숨기고 리베이트 트레이드오프로 전환, 딜러가 더 쌀 때는 "사전승인이 제 역할을 했다"로 결론, 기간 72개월 이상이면 경고 추가.
- 검증: 파이썬 독립 구현 + node 목업 DOM 6시나리오 일치(기본/84개월/딜러우세/프로모+리베이트2500/리베이트5000/마크업3p).

### 신규 블로그 — `blog/dealer-financing-vs-pre-approval.html` (Financing, 1,191단어)
- 딜러 리저브 구조, 마크업×기간 비용표, **"딜러가 진짜로 이기는 경우"** 섹션(제조사 프로모·딜러가 더 많은 렌더를 조회), 사전승인의 진짜 역할, 딜러에서 대화 운영 순서 6단계, 이미 서명했다면 리파이낸스로 회수.
- 의사결정형 모양 유지.

### 사이트 반영
- blog/index.html Latest + Financing, tools/index.html Buying & Financing, index.html 미리보기 3건 교체 + 툴카드, stat `36+`→`37+`.
- sitemap 131→133 URL(lastmod 11건), llms.txt Tools 1 + Financing 1.
- 내부링크 12개 페이지(사전승인·금리·리파이낸스·협상·다운페이먼트 클러스터). 인바운드 8/11.

### 검증
- CSS 정규식 경계 추출 + 오염검사 통과. 17개 파일 태그 밸런스·JSON-LD 통과, sitemap XML 유효(133 URL), 모바일 `.row` 통과, 내부링크 1,280개 전수 스캔 깨짐 0건.

### ⚠️ 다음 세션 필독
1. **fill-up 페이지가 3번째 전환 엔진으로 급부상**(189→421노출, 5→9클릭). **차종 특정 주유비 쿼리가 계속 유입 중** — "2026 buick envision", "2026 xc90", "midsize suv", "gmc suburban". **차종/탱크용량을 입력받는 도구 형태로 접근할 것**(차종별 페이지 양산은 콘텐츠 팜 리스크). 다음 세션 1순위 후보.
2. **딜러 마크업 신규 2건의 효과를 다음 자료에서 확인** — 사전승인 페이지(3.59위)에서 내부링크를 걸었으므로 Bing 쪽 반응이 먼저 나올 가능성.
3. **연봉·다운페이먼트 클러스터 계속 확장.** 남은 각도: 가구 합산 소득, 첫 차 예산, 마일당 비용 프레임.
4. 판매세 과세표준 쿼리 클릭 발생("when you buy a new car is sales tax based off of the sales price") — `car-sales-tax-calculator`(Bing 31노출/1클릭/6.29위) 보강 여지.
5. **MPG 메타 3번째 수정 금지.** 874노출/2클릭은 쿼리 구조 탓.
6. 이월: 차량 기부 세금공제, 겨울타이어, Trucks 확장(트레일러 구입 vs 렌트·토우 패키지), Repairs 확장(타이어 2 vs 4·정비 견적 읽는 법), Accidents 확장(렌터카 커버리지·ACV 이의제기).
7. blog/index.html Latest 트리밍 여부 16세션째 미결.


## 6-25. 9/28 세션: fill-up 클러스터 — 탱크 입력형 툴 + 분율 주유 블로그 + fill-up 가격 전면 갱신

- **자료**: 구글 GSC 9/28자(Coverage + 실적), GA4 8/31~9/27, Bing 페이지·키워드 9/28자. 분석은 5번 섹션 "9/28자 자료 요약".
- ⚠️ **날짜 표기 주의**: 이전 세션들(10/5~10/26 표기)은 dateModified·sitemap lastmod·"October 2026"을 **실제 날짜보다 미래로** 찍어둔 상태. 이번 세션은 실제 날짜(2026-09-28)를 사용했다. 미래 날짜 dateModified는 신뢰 신호상 좋지 않으니 일괄 정정할지 사용자 판단 필요(미결 #6).

### 작업 선정 근거 (수익화 우선순위)
- 10/26 이월과제 #1(fill-up 탱크 입력형 도구)이 9/28자에서 다시 확인됨: 421→581노출, 9→10클릭. salary·put-down에 이은 3번째 트래픽 엔진.
- **수익화 관점의 솔직한 평가**: 연료 트래픽은 직접 제휴 경로가 없음(리파이·대출 제휴와 무관). 가치는 ①볼륨(애드센스·향후 광고) ②TCO·월 보유비용·연봉 페이지로의 내부 전달. 그래서 툴의 연간 연료비·마일당 비용 출력과 Related에 TCO/보유비용 링크를 걸어 돈 되는 클러스터 쪽으로 흐르게 했음. 대출·리파이 클러스터 확장은 다음 우선순위로 유지.
- **중복 확인**: `fuel-cost-calculator`는 거리·MPG·가격만 입력(탱크 개념 0), `mpg`·`road-trip`도 탱크 미사용 → 로직 비중복(규칙 4 통과). 블로그 쪽은 기존 fill-up 글이 프리미엄 vs 레귤러를 이미 다루므로 **프리미엄 전용 글은 카니발라이제이션이라 피하고** 분율 주유 의사결정으로 각도 설정.

### 경쟁 회피 장치 (웹서치)
- "gas tank fill up cost calculator" 1페이지: calculatorlib·owncalculator·bravecalculator·sagecalculator·best-calculators·readycalculator·witcalculators·mycarcalc·gaslo — **전부 소형 계산기 팜, NerdWallet/Edmunds급 없음.** 1위 calculatorlib 실측: 입력은 탱크 용량·가격·현재 %뿐, 차급 프리셋·분율 단축·등급·지역 전부 없음.
- 블로그 각도("quarter tank vs empty"): 포럼·영국/스페인 사이트·정비소 블로그·야후 신디케이션뿐. **전부 "펌프 고장난다"로 끝나고 양쪽에 달러를 붙인 곳이 없음** → 손익분기(340년)를 우리 각도로.

### 검증된 사실·수치 (출처)
- 전국 평균(9/21 주간, fuelwide/EIA 기반): 레귤러 **$4.48**, 미드 $5.06, 프리미엄 $5.46, 디젤 **$6.53**. 전년 대비 +41.1% → 1년 전 약 $3.18. 최고 CA $6.35, 최저 IN $3.90.
- 탱크: Versa 10.8, Civic 12.4, RAV4 14.5, Suburban 28, Maverick 13.8, Silverado 3500HD 36갤런(mechanicbase·MotorBiscuit).
- 경고등: 잔량 2~3갤런(용량의 10~15%), 30~50마일(MotorBiscuit·AAA).
- AAA: 최소 1/4탱크, 극한 기후 1/2. 연료펌프 교체 **$250~1,200**, 견인 $40~150 + 마일당 $2~7.
- 무게: 휘발유 6.1lb/gal, 100lb당 연비 약 1%. 14.5갤런 탱크에서 1/4 주유 vs 1/2 주유 습관 평균 적재 차이 11lb → 연 **$2.12**(12,000mi/28mpg/$4.48). 펌프 중간값 $725 ÷ $2.12 = **340년**.
- 디젤 역전: 디젤 28mpg 23.3¢/mi vs 휘발유 22mpg 20.4¢/mi → 디젤이 손익분기하려면 약 32mpg 필요.

### 신규 툴 — `tools/gas-tank-fill-cost-calculator.html` (1,538단어)
- 입력: 차급 11종(탱크 용량 자동 세팅, 직접 수정 시 Custom 전환) / 게이지 분율 E~3/4 / 등급(레귤러·미드·프리미엄·디젤, 선택 시 전국 평균가 자동) / 가격 / 실연비 / 월 주행거리.
- 출력: 이번 주유 갤런·금액·빈 탱크 기준 금액·추가 주행거리 / 마일당 비용·월 주유 횟수·월·연 연료비 / **등급 비교 카드**(입력 가격에서 전국 등급 차액 +0.58/+0.98로 사다리 구성 — 지역 가격과 일관).
- 분기: 빈 탱크 → AAA 경고·경고등 잔량 / 1/2 이상 → "주유 횟수는 늘지만 월 비용 불변" / 프리미엄·미드·디젤별 해설(디젤은 등급 카드 숨김) / 마일당 22¢ 이상 → 연비 +10mpg 시 절감액.
- 검증: 파이썬 독립 구현 + node 목업 DOM **7시나리오 일치**(중형SUV 빈탱크·XC40급 1/2 프리미엄·NY 가격·Maxima급 OH 프리미엄·하프톤 1/4·컴팩트 3/4·HD 디젤). Playwright 390px/1280px 렌더: 가로 오버플로 0, JS 오류 0, `.row` 모바일 세로 스택 확인.

### 신규 블로그 — `blog/should-you-fill-up-at-quarter-tank.html` (Running Costs, 1,914단어)
- 무게 절감 가격표($2.12/$4.25), 게이지가 실제로 뜻하는 것, 저잔량의 3가지 비용(펌프·견인·**주유소 선택권 상실** — 비싼 곳 강제 주유 1회 $4.35, 연 4회면 $17로 무게 절감의 8배), 손익분기 340년, "반 탱크 두 번 = 한 탱크 한 번" 증명, 기다려서 이득 보는 유일한 경우, 원거리 싼 주유소 추격 계산, 상황별 표(6케이스), 진짜 돈 되는 레버 순위.

### 보강 — `blog/how-much-does-it-cost-to-fill-up-a-car.html` 가격 전면 갱신 (19블록)
- **$3.40 → $4.48 기준으로 모든 표·수치 재계산**(차급 표, 월 $146→$192, 연간 컴팩트 $1,920/SUV $2,585/트럭 $3,360, 5년 차이 $7,200), 프리미엄 차액 $0.50~0.80 → $0.98, 주별 격차 실측값, **디젤 문단은 결론이 뒤집혀서 재작성**(과거엔 디젤이 마일당 저렴 → 지금은 $2.05 격차로 휘발유가 저렴).
- RAV4를 "Midsize SUV"로 잘못 표기한 것 "Compact SUV"로 수정. highlight box에 신규 툴 본문 링크.
- title/meta는 손대지 않음(가격 숫자 없고, MPG 메타 교훈).
- 이 페이지는 **구글 미크롤링**이라 구글 효과는 0 — Bing(581노출) 사용자 대상 정확도 수정임.

### 사이트 반영
- blog/index.html Latest + Running Costs(div 174/174), fill-up 카드 문구·날짜 갱신. tools/index.html Running Costs 맨 앞. index.html 툴카드 + stat `37+`→`38+`(2곳) + 미리보기 3건 교체.
- sitemap 133→135 URL(lastmod 14건), llms.txt Tools 1 + Running Costs 1.
- 내부링크 21개/15개 페이지 — **구글 크롤링 확인 페이지 5개(fuel-cost·mpg·road-trip·gas-vs-ev·ev-charging)에서 크롤 유도** + Bing 고노출(fill-up·MPG·EV vs gas·월 보유비용·정비계산기) + 주제 연관. 인바운드 툴 18 / 블로그 9.

### 검증
- CSS 정규식 경계 추출 + 오염검사 통과(툴·블로그 둘 다). 변경 20개 파일 태그 밸런스·JSON-LD 통과, sitemap XML 유효(135, 중복 0), 전체 툴 38개 모바일 `.row` 통과, 내부링크 1,457개 전수 스캔 깨짐 0건.
- 참고: 파일별 `.row` 미디어쿼리 검사에서 구형 툴 7개(fuel-cost·mpg·road-trip·TCO·정비·EV충전·gas-vs-ev)가 "없음"으로 떴으나 **이들은 `class="row"` 자체를 안 쓰는 레이아웃이라 오탐.** 앞으로는 "`.row`를 쓰는데 미디어쿼리가 없는 툴"만 실패로 볼 것.

### ⚠️ 다음 세션 필독
1. **fill-up 가격 갱신 효과 확인**: GA4에서 fill-up 페이지 이탈률(80%)이 내려가는지, Bing에서 신규 툴·분율 블로그가 차종/분율 쿼리를 받는지.
2. **사이트 전체 낡은 휘발유 가격**: fill-up 외에 `$3.1x~3.4x` 가격을 쓰는 페이지가 **11개 더 있음**(`grep -lE '3\.40|\$3\.[123][0-9]' blog/*.html tools/*.html`). 툴 기본값·블로그 예시 수치 포함. 트래픽 있는 페이지(MPG·EV vs gas·월 보유비용·TCO) 우선으로 다음 세션 정리 후보. 가격은 매번 재확인할 것(9/21 주간 $4.48, 월 +9.6%로 변동 큼).
3. **대출 상환기간 클러스터**: `how-long-does-it-take-to-pay-off-car-loan` 2.67위/0클릭, 관련 쿼리 1~3위. 표본이 더 쌓이면 의사결정형 보강(단, 이 페이지는 구글 미크롤링 — Bing 대상).
4. **연봉·다운페이먼트·사전승인 확장 계속**(수익화 최상위). 남은 각도: 가구 합산 소득, 첫 차 예산, 마일당 비용 프레임.
5. MPG 메타 3번째 수정 금지 유지(996노출/3클릭).
6. ~~미래 날짜 dateModified 정리~~ → 9/29 완료.
7. 이월: 판매세 과세표준 보강, 차량 기부 세금공제, 겨울타이어, Trucks/Repairs/Accidents 확장. blog/index.html Latest 트리밍 17세션째 미결.



### 9/29 추가 — 애드센스 심사 대비 정리 (사용자 질문: "승인에 문제될 부분 없지?")
- **ads.txt 신설**(`google.com, pub-5592663499707350, DIRECT, f08c47fec0942fa0`) — 루트에 없었음.
- **빈 광고 플레이스홀더 숨김**: 123페이지·206개의 회색 "Advertisement · Google AdSense" 박스(실제 광고 아님)를 `style.css` `.ad-banner{display:none}`로 숨김. 심사자에게 빈 광고 슬롯/미완성 사이트로 보일 위험 제거. 승인 후 수동 광고 유닛 배치 시 이 줄을 지우고 div 안에 ins 태그를 넣으면 됨(자동광고만 쓸 거면 그대로 둬도 됨).
- **glossary/index.html에 애드센스 스크립트 누락** → 추가(전 페이지 삽입 완료).
- **미래 날짜 일괄 정정**(미결 #6 해소): JSON-LD 35건·화면 표시 "October 2026" 17건·sitemap lastmod 30건 → 2026-09-29 / September 2026. **앞으로 날짜는 반드시 실제 날짜로 찍을 것.**
- 개인정보처리방침은 AdSense 쿠키·개인화 광고·Ads Settings/NAI 옵트아웃·파트너 사이트 정책 링크 다 있음 → 수정 불필요. About/Contact/Editorial/Methodology 존재.
- 남은 리스크(통제 불가): 7/13 반려 사유였던 "가치가 별로 없는 콘텐츠". 구글 색인이 여전히 25개 수준이라 재반려 가능성은 있음. 승인 후 EEA/UK 트래픽에 광고를 내려면 Google 인증 CMP(동의 배너) 설정 필요 — AdSense 대시보드 "개인정보 보호 및 메시지"에서 켜면 됨.

## 6-26. 10/5 세션: salary 클러스터 — 할부금·소득 비율 툴 + 대출 승인 한도 블로그 + 가격 갱신 2건

- **자료**: 구글 GSC 10/5자(Coverage 2종 + 실적), GA4 9/7~10/4, Bing 10/4자. 요약은 5번 섹션.

### 작업 선정 근거 (수익화)
- salary 페이지가 Bing 클릭 36%(35건)로 압도적 1위 + 사이트 최저 이탈률(30%). 수익화 경로도 최상위(대출 승인 → 사전승인 → 오토론 마켓플레이스·리파이 제휴).
- 기존 커버리지: 연봉→차값(salary 블로그·affordability 계산기·rules 비교 툴 양방향), by-income 할부금 표(good-car-payment 블로그). **"주어진 할부금을 소득 대비 평가" + "대출기관 승인 기준(PTI/DTI)"을 다루는 툴·글은 0개.** 규칙 4 통과(입력·로직 비중복: 기존 툴은 소득→가격, 신규는 할부금→비율·승인 한도·갭).
- "is my car payment too high"는 NerdWallet·Bankrate 포화 → 헤드라인 회피. "how much car loan will I be approved for"는 Edmunds·Autotrader·thecarconnection(승인 추정기만 있고 예산 규칙과 비교 안 함). **"승인액 vs 감당가능액 갭"을 한 화면에 보여주는 곳 없음** → 이 각도로 진입.

### 검증된 사실·수치
- 대출기관 PTI 15~20%(보험 포함하는 곳 다수), DTI 45~50%, 서브프라임 최소소득 월 $1,500~2,500(thecarconnection·autocreditexpress).
- Experian Q2 2026: 평균 할부금 신차 **$765**/중고 $542, 평균 대출 $43,610/$27,852, APR 6.35%/11.19%.
- 6.35%/60개월/보험 $200 기준 승인 갭: $40k $6,839 · $60k $15,388 · $80k $23,937 · $100k $32,485 · $150k $53,857.
- $765는 10% 규칙이면 연봉 $91,800 필요, 20% PTI 대출기관은 $57,900에 승인.
- **역전 사례**: 연봉 $30k + 기타부채 $900이면 DTI가 막아서 대출기관이 10% 규칙보다 엄격(할부 여유 $75~200 vs 규칙 $250).

### 신규 툴 — `tools/car-payment-to-income-calculator.html` (1,175단어)
- 입력 8개: 연봉, 실수령(연봉 입력 시 76%로 자동 채움, 직접 수정하면 고정), 할부금, 보험, 연료·정비, 기타부채, APR, 기간.
- 출력: 내 예산 시각(총소득·실수령 대비 %, 전체 차량비 % 실수령) / 대출기관 시각(PTI·DTI vs 한도) / 각 기준이 허용하는 할부금→대출액 + **승인 갭**(음수면 "대출기관이 더 엄격").
- 판정 4단계: 10% 이하 Comfortable / 15% 이하 Stretch / 그 이상 Approvable but Heavy / PTI>20% 또는 DTI>50% Past Most Lenders' Limits. 노트에 갭·실수령 20% 초과·월소득 $1,500 미만·72개월 이상 분기.
- 검증: 파이썬 독립 구현 + node 목업 DOM 6시나리오 일치(반올림 1건 차이만). Playwright 390/1280px 오버플로 0, JS 오류 0.

### 신규 블로그 — `blog/how-much-car-loan-will-i-be-approved-for.html` (Financing, 1,296단어)
- PTI/DTI 설명, 연봉별 승인액 표(10% 규칙 vs 15%·20% PTI), $765 평균 할부금 사례, 대출기관이 더 엄격해지는 경우, 한도까지 빌릴 때 비용($100k 연봉: 이자 $7,256 vs $12,771, 월 $634 차이), 총소득 vs 실수령 착시, 승인 활용 5단계.

### 보강
- **salary 블로그(최대 엔진)** "Debt Changes the Calculation" 섹션에 승인 한도 문단 + 신규 툴·블로그 본문 링크 1문단 추가. title/meta 미변경.
- **낡은 휘발유 가격 2건 수정**(9/28 이월 #2 중 트래픽 상위): `electric-vs-gas-car-true-cost`(GA 2위 페이지) $3.40→$4.48, 마일당 $0.11→$0.15, 연간 절감 표 재계산(15k mi $1,100→$1,640). `what-is-a-good-mpg-for-a-car` 비용 표 $3.40→$4.48 재계산(20 vs 35mpg 차이 $1,100→$1,440/년), 클래스 표 주석에 $4.48 배수(1.36) 추가. MPG title/meta는 금지 규칙대로 미변경.

### 사이트 반영
- blog/index Latest + Financing, tools/index Buying & Financing, index.html 툴카드 + stat `38+`→`39+` + 미리보기 교체.
- sitemap 135→137(lastmod 17건), llms.txt 2건, 내부링크 28개/14개 페이지(salary·put-down·afford·사전승인·딜러마크업·신용점수·50k 연봉 클러스터). 인바운드 툴 17 / 블로그 17.

### 검증
- CSS 경계 추출 + 오염검사 통과. 변경 21개 파일 태그·JSON-LD 통과, sitemap XML 유효(137), 전체 툴 39개 모바일 `.row` 통과, 내부링크 1,507개 깨짐 0.

### ⚠️ 다음 세션 필독
1. **신규 2건 효과 확인**: salary 쿼리 중 "is $X payment too much", "lender approve on salary" 류가 신규 툴·블로그로 가는지. salary 페이지 클릭이 줄면 카니발라이제이션 점검.
2. **낡은 휘발유 가격 9개 페이지 남음**: `grep -lE '3\.40|\$3\.[123][0-9]' blog/*.html tools/*.html`. 트래픽 상위 2개는 처리 완료.
3. **판매세 계산기가 헤드텀에 붙는 중**(89노출/6.37위, "by state" 쿼리) — 과세표준 질문 클릭 이력도 있음. 보강 1순위 후보(단 구글 미크롤링 여부 확인 후 Bing 대상으로).
4. 대출 상환기간 클러스터(20노출/0클릭/3위) 계속 관찰.
5. 연봉 클러스터 잔여 각도: 가구 합산 소득, 첫 차 예산.
6. MPG 메타 3번째 수정 금지 유지(1,244노출/4클릭).
7. 이월: 차량 기부 세금공제, 겨울타이어, Trucks/Repairs/Accidents 확장. blog/index.html Latest 트리밍 18세션째 미결.


## 6-27. 10/12 세션: 판매세 계산기 정확도 수정 + 트레이드인 vs 개인판매 툴

- **자료**: 구글 GSC 10/12자(Coverage 2종 + 실적), Bing 10/12자. GA4 없음.

### 작업 1 — `tools/car-sales-tax-calculator.html` 정확도 전면 수정 (Bing 215노출·6.26위로 급성장 중 + 구글 크롤링 페이지)
- **발견된 오류**: ① 본문은 "대부분 주는 리베이트 전 가격에 과세"라고 쓰면서 코드는 모든 주에서 리베이트를 과세표준에서 빼고 있었음(자기모순·과소 계산). ② SC는 5% 수수료 **$500 상한**인데 미반영($35k에 $1,750로 과대 표시). ③ LA 4.45%→**5%**(2025.1~2029.12). ④ MD 6%→**6.5%**(2025.7.1~) + 트레이드인 공제 있음인데 '없음'으로 표시. ⑤ MI 트레이드인 공제 없음 → **$12,000 상한 공제**(2026, 미시간 재무부 Form 485). ⑥ OK 3.25% → **3.25% 소비세(트레이드인 공제 없음) + 1.25% 판매세(공제 있음)**. ⑦ UT 6.85% → 주 기본 **4.85%**. ⑧ CT $50k 초과 **7.75%** 미반영. ⑨ KY 공제 있음으로 정정, DC는 공제 없음·중량별 6~8%. ⑩ 본문 "공제 없는 주" 목록(KY·MD·MI·MT 포함) 오류.
- **기능 추가**: 리베이트 과세 여부 선택(기본=과세, VA 자동 비과세 — VA는 리베이트가 과세표준을 줄임), **카운티·시 세율 입력**(위치 특정 쿼리 대응: "taxes paid on $35000 new car in 81501"). 결과 라벨을 "실효세율", "가격−리베이트+세금"으로 변경.
- 검증: 독립 파이썬 vs node 목업 10시나리오(CA/TX/VA/SC/MI/OK/CT/CO/OR/MD) 일치(반올림 0.5 차이만).
- 같은 오류 목록이 있던 `blog/how-to-sell-car-privately-vs-trade-in.html` 세금 문단도 정정 + 신규 툴 본문 링크.

### 작업 2 (신규) — `tools/trade-in-vs-private-sale-calculator.html` (1,086단어)
- **근거**: trade-in 추정기 CTR 6.35%(사이트 상위), 클릭 쿼리가 "딜러 오퍼가 공정한가 / 개인판매하면 얼마"로 의사결정형. 수익화: 인스턴트 오퍼(CarMax·Carvana·Peddle) 제휴 경로.
- **중복 확인**: trade-in 추정기는 차량 속성→가치 추정, sell-vs-trade 블로그는 서술형 비교(세금 예시 1개). 주별 공제 규칙을 적용해 세 가지 판매 경로를 순액으로 비교하는 툴 0개 → 규칙 4 통과.
- **경쟁**: "trade-in tax credit by state" 류는 voltra·carfeecalc·platealmanac 등 소형 사이트 다수(세금 절감액만 계산). **딜러 오퍼 + 주별 공제 + 인스턴트 오퍼 + 개인판매 비용·시간을 한 화면에서 순액 비교하고 손익분기 개인판매가를 내는 곳 없음** → 진입.
- 입력: 구매 차값, 등록 주(판매세 계산기와 같은 2026 규칙 데이터 공유), 지방세율, 딜러 오퍼, 인스턴트 오퍼, 개인판매가, 판매비용, 시간·시급. 출력: 트레이드인 실가치(오퍼+세금절감), 인스턴트, 개인판매 순액, 손익분기가, 격차 중 세금공제 비중, 판정(차이 $300 미만이면 사실상 동률).
- 분기 노트: 공제 없는 주, SC 상한으로 공제 0, MI 상한 초과, OK 분할, 인스턴트 오퍼가 명목상 높지만 세금 포함하면 낮을 때 "딜러에게 매칭 요구" 레버리지 안내, 개인판매가 $500 미만 차이로 이길 때 리스크 경고.
- 검증: 파이썬 vs node 목업 7시나리오 일치, Playwright 390/1280 오버플로 0·JS 오류 0.

### 블로그 신규 없음 — 이유
- 판매세 과세표준 쿼리("is sales tax based off the sales price")는 판매세 계산기 본문이 이미 받고 있어 별도 글은 카니발라이제이션. 트레이드인 세금은 sell-vs-trade 블로그가 커버. 억지 신규 대신 기존 페이지 정확도 수정에 집중.

### 사이트 반영
- tools/index(Ownership & Value), index.html 툴카드 + stat `39+`→`40+`. sitemap 137→138, **lastmod는 실제 본문 변경 4건만**(홈·tools/·판매세·sell-vs-trade). llms.txt 1건.
- 내부링크 13개 페이지(셀링·판매세 클러스터) — **10/7 규칙대로 dateModified·lastmod 미변경.**

### 검증
- 변경 17개 파일 태그·JSON-LD·CSS 오염 통과, sitemap 138 유효, 전체 툴 40개 모바일 `.row` 통과, 내부링크 1,531개 깨짐 0.

### ⚠️ 다음 세션 필독
1. **판매세 계산기 CTR(0.93%) 변화 확인** — 이번엔 정확도·기능만 손대고 title/meta는 유지. 2주 뒤에도 CTR이 1% 미만이면 meta에 "trade-in credit·rebate·local rate" 반영 검토(노출 215로 표본 충분).
2. **구글 10/7 lastmod 정상화 효과**: 다음 Coverage 자료(10/4 이후분)에서 미크롤링 탈출 URL이 생기는지.
3. payment-to-income 툴·승인 블로그 반응 확인(salary 쿼리 분산 여부).
4. 낡은 휘발유 가격 9개 페이지 잔여.
5. 대출 상환기간 클러스터(20노출/3위) 관찰, 연봉 클러스터 잔여 각도(가구 합산·첫 차).
6. MPG 메타 수정 금지 유지(1,420노출/5클릭).
7. blog/index.html Latest 트리밍 19세션째 미결.


## 6-28. 10/19 세션: 첫 차 예산 블로그 + gas-tank 툴 부분주유/금액 모드 + 판매세 meta

- **자료**: 구글 GSC 10/19자(Coverage 2종 + 실적), GA4 9/21~10/18, Bing 10/19자. 요약은 5번 섹션.

### 작업 1 (신규) — `blog/how-much-should-i-spend-on-my-first-car.html` (Buying, 1,198단어)
- **근거**: handover 이월 "첫 차 예산" 각도에 이번 주 클릭 증거 발생("is 32k for a first car ok" 1위/클릭 외 3건). salary 클러스터(Bing 클릭 38%)의 하위 롱테일. **수익화**: 첫 차 구매자 = 신용 이력 짧음 → 코사이너·사전승인·신용점수 페이지(대출 제휴 경로)로 연결.
- **중복 확인**: first car 전용 페이지 0. salary 블로그는 일반 구매자 기준(보험·금리 평균 가정). 코사이너 2편·신용점수 1편은 대출 조건만 다룸 → 나이·신용 이력이 예산을 얼마나 줄이는지 정량화한 페이지 없음.
- **경쟁**: getrichslowly·carroar·soundcu·JD Power·joywallet 등 — 전부 "소득의 10~15%" 일반론. **나이별 보험료 + 신용 등급별 금리를 넣어 연봉별 차값을 계산한 곳 없음** → 진입.
- 수치(출처): 나이별 평균 보험료 18세 $330/20세 $207/22세 $151/25세 $119/40세 $102(MoneyGeek), Experian Q2 2026 중고 APR prime 8.81%/near-prime 13.93%/subprime 19.10%.
- 핵심 표: 22세·near-prime·10% 다운·48개월 — 연봉 $30k/$36k/$40k/$50k/$60k → 10% 규칙 $4.0k/$6.1k/$7.4k/$10.8k/$14.2k, 15% 상한 $9.1k~$24.4k. 40세 prime 대비 $2.6k~$3.6k 적음("첫 차 페널티"). 18세는 $40k 연봉에서도 10% 예산이 보험료로 소진. $32k 첫 차는 10% 기준 연봉 약 $112k, 15% 기준 약 $75k 필요.

### 작업 2 — `tools/gas-tank-fill-cost-calculator.html` 부분주유·금액 모드 추가
- **근거**: 툴이 1주 만에 6→14클릭(CTR 2.94%)으로 성장 + 클릭 쿼리가 "1/2→3/4", "1/4만", "$50어치" 형태. 기존 툴은 '가득'만 계산.
- 추가: "Fill It Up To"(가득/3/4/1/2) + "Spend a Set Amount"($ 입력 시 우선) + 결과에 "주유 후 바늘 위치". 탱크 여유보다 금액이 크면 가득 금액으로 캡. 이미 목표 이상이면 안내.
- 본문에 "How Much Is Half a Tank — or $40 of Gas?" 섹션 추가.
- **기본 가격 갱신**: 10/12 주간 EIA(FuelWide) 레귤러 $4.33/미드 $4.96/프리미엄 $5.37/디젤 $6.18, 등급 차액 +0.63/+1.04. 본문의 $4.48 예시는 "9/21 주간" 날짜 명시돼 있어 유지.
- 검증: node 목업 7시나리오(가득/1/2→3/4/$40 예산/금액 캡/이미 초과/빈탱크/1/4→3/4) 손계산과 일치. Playwright 390/1280 오버플로 0, JS 오류 0.
- 이 툴은 구글 미크롤링 → Bing 대상 보강(규칙상 문제없음).

### 작업 3 — 판매세 계산기 meta description만 갱신
- 389노출/0.77%/6.57위. 10/12 기능 추가(지방세율·리베이트 과세·트레이드인 상한)를 description에 반영. title은 유지. 본문 변경 아니므로 lastmod 미갱신.

### 사이트 반영
- blog/index Latest + Buying, index.html 미리보기 교체(툴 신규 없어 stat 40+ 유지). sitemap 138→139(lastmod: 홈·blog/·gas-tank 툴만). llms.txt 1건 추가 + gas-tank 설명 갱신. 내부링크 13개 페이지(salary·코사이너·신용·사전승인·affordability·payment-to-income) — 날짜 미변경.

### 검증
- 변경 18개 파일 태그·JSON-LD·CSS 오염 통과, sitemap 139 유효, 전체 툴 40개 모바일 `.row` 통과, 내부링크 1,555개 깨짐 0.

### ⚠️ 다음 세션 필독
1. **구글 디인덱스 추이**: "크롤링됨-색인 안 됨" 2개(사전승인·차량이력)가 늘어나는지. 늘어나면 사이트 단위 품질 하향이 진행 중이라는 뜻 — 외부 링크 확보가 더 급해짐(사용자에게 다시 보고).
2. 첫 차 블로그 + gas-tank 부분주유 모드 반응(Bing).
3. 판매세 CTR이 meta 변경 후 1% 넘는지.
4. **휘발유 가격이 내려가는 중**($4.48 → $4.33). 9개 페이지 낡은 가격 정리는 다음에 할 때 최신가 재확인.
5. 대출 상환기간 클러스터(23노출/3.39위), negative equity 블로그(62노출/0클릭/3.19위 — 쿼리가 "top rated/best/price ... risks" 같은 봇성 변형이라 보류).
6. MPG 메타 수정 금지 유지(1,624노출/7클릭).
7. ~~blog/index.html Latest 트리밍~~ → 10/22 완료(8개).


## 6-29. 10/22 신규 세션: 신규 클러스터 "Car-Light Living" + Financing 확장(디퍼먼트)

- **지시**: 데이터 밖(구글·레딧 등)에서 문서 적고 관심 있는 키워드 폭넓게 → 경쟁 확인 → 롱테일 → 클러스터 추가.

### 키워드 후보 & 경쟁 판정 (웹서치)
| 후보 | 판정 |
|---|---|
| OTD 가격 / 딜러 doc fee by state | ❌ otdcheck·quotedefender·gettruelane·totalotd·CarEdge(8.5만 견적 데이터) 등 전용 사이트 포화 |
| 개인간 거래 자동차 대출 | ❌ Upgrade·SoFi·Credit Karma·Credible·myAutoloan 등 대출사 독점 |
| 차량 증여 vs $1 판매 | ❌ SuperMoney·Bankrate·KBB |
| EV 홈충전기 설치비 | ❌ 전용 사이트 다수 |
| 리스 반납 손상비 | △ leaseend·KBB·연준 — 기존 리스 클러스터로 나중 |
| **원카 가구 / 2번째 차** | ✅ AOL·AAA·Benzinga(수지 오먼 '차 한 대 줄여라' 기사 바이럴) 기사뿐, **전용 계산기 없음**(calcboxer 소형 1개) |
| **차 소유 vs 우버** | ✅ 소형 계산기(useacalculator·everydaybudd)·TechCrunch 2018 구문서. Bing 쿼리 "is buying a car cheaper than taking lyfts or ubers" 이력 |
| **할부 디퍼먼트 비용** | ✅ Experian·Caribou(리파이 제휴사)·ProPublica가 설명만, **비용 계산 툴 없음**. 리파이 제휴(최고 단가) 직결 |

### 신규 카테고리 `🚲 Car-Light Living`
- `tools/second-car-cost-calculator.html` — 2번째 차 유지비(보험·등록·정비·감가·연료·할부·주차) vs 대체(라이드셰어·대중교통·렌트·남은 차 추가주행 26¢/mi) + 매각대금 이자, 손익분기 라이드 횟수, 언더워터 처리. 기본값: 보험 $110·등록 $250/yr·정비 $900/yr·$9k×12% → $373/월, 대체 $205 → 연 $2,374 절감, 분기 19회.
- `tools/car-vs-uber-calculator.html` — 차 프리셋(AAA 2025 신차 고정 $664/월+24¢/mi, 무할부 중고 $260+27¢) vs UberX 구조(기본+예약 $4.35 + $2.10/mi, 최저 $7) × 지역계수(0.65/1.0/1.6) + 대중교통 + 렌트(150mi/일 가정). 분기: 신차 ~44회/월, 중고 ~15회/월(5마일·평균도시·렌트 2일).
- `blog/should-we-become-a-one-car-family.html`, `blog/is-it-cheaper-to-uber-than-own-a-car.html`.
- 수익화: 2번째 차 매각 → 인스턴트 오퍼·트레이드인 툴 연결(셀링 퍼널).

### Financing 확장
- `tools/car-payment-deferment-calculator.html` — 단리 기준 1~3개월 디퍼먼트, 기간연장/만기 벌룬 2모드, 수수료, 리파이 비교(새 금리·기간). **ProPublica 예시($15k·25%·72개월·2회) 벌룬 $2,589 vs 우리 계산 $2,546(2% 차, 디퍼 시점 미공개)로 외부 검증.**
- `blog/should-you-defer-a-car-payment.html`.

### 데이터 출처
- AAA Your Driving Costs 2025: $11,577/yr, 77¢/mi(감가 $4,334·금융 $1,131·보험 $1,694·연료 $1,950·정비 $1,656·등록세 $813).
- RideWise 2026: UberX ~$1.50/mi, 10마일 $23~26, 최저 $5~8.
- Experian(디퍼먼트 이자 계속 발생·끝에 추가), ProPublica(연장 누적 벌룬 사례).

### 검증
- 3개 툴 파이썬 독립 구현 ↔ node 목업 DOM 일치(A 4·B 4·C 6 시나리오). 손익분기 표시는 반올림(본문 수치와 일치).
- 신규 6페이지 + 허브 2개 Playwright 390/1280: 오버플로 0, nav 1, 결과 간격 69px, JS 오류 0. 전체 태그·JSON-LD 통과, sitemap 145, 내부링크 3,433개 깨짐 0. 새 툴은 WebPage 스키마·인라인 헤더/푸터·결과 간격 규칙 준수.
- 내부링크 20개(관련 목록 10개 상한·날짜 미변경).

### ⚠️ 다음 세션 필독
1. 신규 6페이지 Bing 반응(특히 디퍼먼트 — 리파이 제휴 퍼널).
2. Car-Light 확장 후보: "차 없이 사는 비용 by city", "2번째 차 보험 빼면 얼마 절약", "카셰어링(Zipcar/Turo) vs 소유".
3. 디퍼먼트 클러스터 확장 후보: "할부 연체 시 비용/신용영향", "리파이로 할부 낮추기 vs 기간연장".


## 6-30. 10/26 주간 세션: 월 보유비용·구매시기 보강 + 연체 비용 클러스터(툴+블로그)

### 판단 (수익화 우선순위)
1. **월 보유비용 보강** — Bing 312노출·6.7위, 본문이 "Updated July 2026"·가스 $3.40·AAA 수치 없음으로 낡음. "average car cost per month" 류 쿼리가 9~13위권. AAA 2026(9/15 발표) 수치로 전면 갱신.
2. **구매 시기 보강** — Bing 362노출·6.1위, 11월/12월 비교 쿼리 클릭 발생. 연말 시즌 직전이라 시의성 최고.
3. **신규: 연체 비용** — 10/22 handover 이월 후보("할부 연체 시 비용/신용영향"). 웹서치 결과 credit.com·SoFi·legalclarity·Gerald 등 설명글만, **연체 비용 계산기는 검색 결과에 없음**. 디퍼먼트·리파이 퍼널 직결(리파이 제휴 최고 단가).
- 보류: 총 차량비용 vs 소득 신규글 — salary(최고 전환 페이지)·affordability rules와 카니발 위험.

### 작업
- `tools/late-car-payment-cost-calculator.html` (신규, Financing) — 연체일수·유예기간·수수료 방식(정액/정률/큰쪽/작은쪽)+상한, 단리 추가이자(원금분×일할), 신용보고 상태(30/60/90일), 30일 도달 시 점수 하락 추정(FICO 공개 예시 793→63~83p, 607→17~37p 선형보간), 다음 대출 금리 상승분(Experian Q2 2026 티어 평균을 티어 중간점수에 놓고 보간: 신차 4.41/6.15/9.71/13.52/16.11, 중고 6.29/8.81/13.93/19.10/21.62). 30일 전이면 "30일 넘기면 +$X" 가정치를 판정문에 표시.
  - 기본값 $520·$22k·8.5%·12일·740점·$25k 중고 60개월 → 지금 $31.02, 30일 넘기면 +$2,057.
- `blog/how-much-does-a-late-car-payment-cost.html` (신규) — 일자별 표, 이자 ~$1, 수수료 $25~50/3~5%, FICO 예시, 다음 대출 비용 예시 3개($1,110/$2,060/$1,950), 60/90일·압류, 30일 넘기지 않는 방법.
- `blog/how-much-does-it-cost-to-own-car-per-month.html` (보강) — title "($1,072 Average in 2026)", meta 교체, Quick answer, AAA 2026 섹션(감가 $4,422·보험 $2,098·금융 $1,184·나머지 $5,159=총 $12,863/$1,072월, 차종×연료별 월비용 표 $850~$1,451), 연료 $4.27(AAA 10/22) 재계산, 신차vs중고 재계산($1,130 vs $950), **완납 차 월비용 섹션($400~550)** 신설, 세그먼트 표 재계산(소계 명시).
- `blog/best-time-of-year-to-buy-a-car.html` (보강) — title "November vs December 2026", meta 교체, "November or December? Buying at the End of 2026" 섹션(KBB 9월: ATP $50,562, 인센티브 6.5%≈$3,300, 재고 60일 초과, 중고 $27,235 2022년 이후 최고, 금리 상승 경고).
- 허브/홈/sitemap/llms 반영, 내부링크 7개(상한 10, 날짜 미변경). 보강 2페이지만 lastmod 갱신.

### 데이터 출처
- AAA Your Driving Costs 2026(2026-09-15): $12,863/yr, 가스 $4.152 가정, 15,000mi/yr. 차종별 ¢/mi(qz 정리): 중형세단 하이브리드 68.0·가솔린 70.5·EV 91.1, 소형SUV 74.7/77.7/79.3, 중형SUV 91.3/96.2/95.5, 픽업 107.4/110.8/116.1.
- AAA 가스 전국평균: 10/1 $4.41, 10/8 $4.36, 10/15 $4.33, **10/22 $4.27**. ※ gas-tank 툴 기본값($4.33)은 아직 10/15 기준 — 다음 세션 시세 확인 후 판단.
- KBB(10/20 게시, 9월 데이터), Experian Q2 2026 금리(VantageScore 4.0), FICO Score 9 시뮬레이션(advantageccs 인용), legalclarity(수수료·유예·압류 관행).

### 검증
- 연체 툴: 파이썬 독립 구현 ↔ node 목업 DOM 10개 시나리오 일치(0일·유예 내·12/31/45/65(상한)/95일·이자 0%).
- Playwright 390/1280(신규 2 + 보강 2 + 홈·허브 3): 오버플로 0, nav 1, 결과 간격 69px, JS 오류 0. verify.py 전체 통과(sitemap 147, 내부링크 3,491개 깨짐 0).
- 월 보유비용 AAA 표는 모바일에서 "Per month" 열이 먼저 보이도록 열 순서 조정.

### 색인 재점검 (같은 날, 사용자 지시)
- 저장소 148개 HTML 전수 점검 결과 **결함 없음**: canonical 전부 자기 URL과 일치, noindex 없음(404만), sitemap 누락 0·sitemap에만 있는 URL 0·미래 lastmod 0, 고아 페이지 0, title/description 중복 0, h1 1개씩, head 안에 비허용 태그 없음(구글이 head를 조기 종료할 요인 없음), nofollow 내부링크 없음, http:// 참조 없음, JSON-LD url·Breadcrumb 마지막 항목 = canonical. 크롤링됨-색인안됨 2개(사전승인 2,258단어·차량이력 1,496단어)도 분량·구성 충분.
- **유일한 발견**: `_config.yml`이 없어 GitHub Pages(Jekyll 기본 플러그인 optional-front-matter)가 `handover.md`·`README.md`를 `/handover.html`·`/README.html` 페이지로 공개 발행 중이었음(내부 한국어 문서 + 이미지만 있는 얇은 페이지, noindex 없음). → `_config.yml`에 `exclude: [handover.md, README.md, scripts]` 추가. 저장소 파일은 그대로, 사이트 발행만 제외.
- 라이브 사이트 응답(상태코드·리다이렉트·Cloudflare 설정)은 이 세션 네트워크에서 autocalchub.com 접근이 막혀 확인 불가.
- 결론 변동 없음: 미크롤링 111은 기술 문제가 아니라 크롤 수요 문제. 외부 링크 외 레버 없음.

### ⚠️ 다음 세션 필독
1. 월 보유비용·best-time 보강 후 Bing 순위/CTR 변화(특히 best-time은 11~12월 시즌).
2. 연체 툴·블로그 + 10/22 신규 6페이지 Bing 반응.
3. 가스 가격 낡은 페이지 잔여분 + gas-tank 툴 기본값 시세 점검.
4. 연체/디퍼먼트 클러스터 확장 후보: "리파이로 할부 낮추기 vs 기간연장", "압류 후 남는 빚(deficiency balance)".

## 6-31. 11/2 주간 세션: 코사이너 제거 리파이(툴+블로그) + 사전승인 중고차 보강 + 주유 클러스터 가격 갱신

### 판단 (수익화 우선순위)
1. **코사이너 클러스터 확장(신규)** — 기존 코사이너 계산기가 Bing 1.25위·CTR 50%로 클릭 증가. 웹서치 "remove cosigner from car loan": Bankrate·Chase·SoFi·Experian·Caribou·self.inc 등 **설명글뿐, 자격 판정 계산기 없음**. 리파이 제휴(최고 단가) 직결. 블로그는 헤드 키워드("how to remove a cosigner")를 피해 롱테일 질문형 "Can you refinance ... without your cosigner".
2. **사전승인 보강** — "used car loan pre approval" 64노출 7.4위, 사전승인 249노출. 중고차 대출 전용 페이지 없음(중복 확인). 구글 크롤링됨-색인안됨 페이지지만 Bing 대상 보강으로 유효.
3. **주유 클러스터 가격 갱신** — AAA 11/1: 일반 $4.17·중간 $4.68·고급 $5.08·디젤 $6.30, 최고 CA $5.91·최저 NC $3.39. 기존 기본값/예시가 $4.33~$4.48(9월) 또는 $3.30~$3.60(봄 이전)으로 낡음. 구글 색인된 툴(mpg·ev-charging·fuel-cost·gas-vs-ev·road-trip)이 포함돼 있어 구글 쪽에도 의미.
- 보류: 중고차 대출 연식/주행거리 전용 신규글(SoFi·KBB·Autotrader·Experian 상위 → 경쟁 과다), used EV 비용(Recurrent·Edmunds), salary 블로그 보강(최고 전환 페이지, 이미 1~3위 클릭).

### 작업
- `tools/cosigner-removal-refinance-calculator.html` (신규, Financing, 🤝) — 8개 심사 항목 통과/경계/불가: LTV(≤125/≤150), PTI(≤15/≤20), DTI 주거비 포함(≤45/≤55), 신용점수(≥661/≥501), 잔액(≥$5k/≥$3k), 차령(≤10/≤12년), 주행(≤100k/≤150k), 대출 경과(≥6개월). 단독 금리 = Experian Q2 2026 중고차 티어 평균 보간(연체 툴과 동일 방식). 신규 납입액·이자 비교, LTV 125% 도달 상환액·DTI 45% 도달 필요 소득, 기간 연장 경고, 명의(DMV) 안내.
  - 기본값 $18k·차값 $19.5k·11.5%·48개월·월소득 $4,200·주거 $1,300·기타 $200·690점 → DTI 46.7% 경계 1개, "Possible", 신규 10.52%·$461, 이자 $413 절감.
- `blog/can-you-refinance-car-loan-without-cosigner.html` (신규) — 해제 불가 이유(Chase), 4가지 출구, 심사 한도 표(NerdWallet·Bankrate), 계산 예시 2개, 시기, 명의·코사이너 신용, 미달 시 해결책.
- `blog/how-to-get-pre-approved-car-loan.html` (보강) — "Getting Pre-Approved for a Used Car" 섹션: Experian Q2 2026 신차/중고 금리표(모바일에서 중고 열이 먼저 보이게 배치), 차량 연식·주행 제한, VIN 확정 후 조건 변동, 개인 간 거래, 세금 포함. meta 교체, Updated November 2026.
- 가격 갱신(본문 변경이라 dateModified·lastmod 갱신): `blog/how-much-does-it-cost-to-fill-up-a-car.html`(전 수치 $4.17 재계산), `tools/gas-tank-fill-cost-calculator.html`(기본값 4.17/4.68/5.08/6.30, DIFF 0.51/0.91, 본문 표·예시 전부), `tools/fuel-cost-calculator.html`·`gas-vs-ev-savings-calculator.html`·`mpg-calculator.html`·`road-trip-cost-calculator.html`(기본값 3.30~3.50 → 4.17 + 예시), `tools/ev-charging-cost-calculator.html`(예시).
  - **남은 낡은 가격**: MPG 블로그·EV vs gas·quarter-tank·first-car는 "$4.48(9월 하순)"으로 날짜 명시돼 있어 유지(MPG는 메타 변경 금지 규칙도 있음). how-much-does-ev-cost-to-charge-at-home·how-to-calculate-fuel-cost-road-trip·how-to-improve-car-gas-mileage($3.40), is-a-high-mpg-car-worth-the-extra-cost($3.30)는 노출 거의 없어 다음 기회에.
- 허브/홈(45+)/sitemap(149)/llms, 내부링크 7개(상한 10, 날짜 미변경). 30일 지난 9/28 페이지(quarter-tank 블로그·gas-tank 툴) New 배지 제거.

### 검증
- 코사이너 툴: 파이썬 독립 구현 ↔ node 목업 DOM 6개 시나리오 일치(전부 통과·경계·LTV 141%+DTI 불가·소액잔액·대출 3개월·4개 불가).
- Playwright 390/1280(신규 2·보강 5·홈·허브 2): 오버플로 0, nav 1, 결과 간격 69px, JS 오류 0. 검증 스크립트 전체 통과(sitemap 149, 내부링크 깨짐 0, canonical·고아·중복 title 0).
- 참고: 사이트 표는 `min-width:480px`라 모바일에서 3열 이상은 가로 스크롤(기존 사이트 규칙). 핵심 열을 2번째에 둘 것.

### 후속 수정 (사용자 제보, 같은 날)
- 사전승인 블로그 CTA 박스가 모바일에서 깨짐(남색 배경이 버튼 뒤로 쪼개짐). 원인: 7/17 커밋에서 들어간 **비표준 태그 `<cta-box class="cta-box">`** — 브라우저가 인라인 요소로 처리해 블록 배경이 안 잡힘. 같은 태그가 있던 3개 페이지(사전승인·감가 최소화·대출 상환 기간) 전부 `<div class="cta-box">`로 교체. Playwright 390/1280에서 block·버튼 박스 내부 확인.
- **규칙 추가: 검증 스크립트에 비표준(하이픈) 태그 검사 포함.** 화면 점검은 새로 쓴 섹션만이 아니라 수정한 페이지 전체를 모바일로 훑을 것(이번엔 수정 섹션만 캡처해서 기존 결함을 놓침).

### ⚠️ 다음 세션 필독
1. best-time(10/26 제목 변경) CTR 반영 여부, 월 보유비용 순위.
2. 코사이너 신규 2페이지 + 10/22·10/26 신규 8페이지 Bing 반응.
3. 가스값 다시 크게 움직이면(±20센트) 이번에 갱신한 7페이지 기준값 재점검.
4. 코사이너/리파이 확장 후보: "코사이너가 갚아야 할 때(주채무자 연체 시 코사이너 영향)", "리파이로 할부 낮추기 vs 기간 연장".

## 6-32. 11/3 구글 색인 전체 점검 (사용자 지시 — 색인 24개에서 정체)

### 이력 재구성 (첨부된 Coverage 8/11~11/2 전부 대조)
- 발견됨-색인안됨: 81(8/7) → 85 → 91 → 102 → 105 → 107 → 109 → 111 → 112 → **118(10/23)**. 새 글은 전부 이 목록으로 들어감.
- **탈출은 딱 두 번**: 9/7 자료에서 5개(0% APR 툴·코사이너 블로그·biweekly·리파이 공제·CarMax vs Carvana), 10/5 자료에서 크롤링됨-색인안됨 2개(72개월·affordability 툴). 그 뒤 **두 달간 0**.
- 즉 구글봇이 막힌 건 아님(9월 초까지 실제로 크롤·색인함). 다만 **허브(`/blog/`, `/tools/`)와 about·methodology·editorial·contact·privacy조차 한 번도 크롤 안 됨(최종 크롤 1970-01-01)** — 구글이 홈 이후로 거의 안 들어오는 상태.
- GSC 노출: 5월 1,676 → 6월 22 → 7월 42 → 8월 62 → 9월 18 → 10월 19. 5월 스파이크 이후 바닥.

### 점검 결과 (사이트 쪽)
- 이상 없음(재확인): canonical·noindex·sitemap·고아 0·title 중복 0·head 구조·robots.txt·중복 콘텐츠(8-gram 겹침 0.16 이하, 1쌍뿐)·반복 문장 0·페이지 크기 12~35KB.
- **새로 발견·수정한 것 4가지**
  1. **외부 출처 링크 0개(136개 콘텐츠 전부)** — 본문은 AAA·Experian·FICO·IRS 등을 인용하는데 링크가 하나도 없었음. 에디토리얼 정책엔 "every statistic is sourced"라고 써놓고. YMYL(금융) 신뢰 신호로 큰 구멍. → **데이터를 인용한 40개 페이지에 "Sources" 블록 추가**(Related 박스 바로 위, 새 탭·noopener). URL은 이번에 직접 열어 내용 일치를 확인한 것만 사용(AAA 가스가격/YDC 2025·2026/연료 부족 위험, Experian 금리·디퍼먼트·고주행, FICO 연체 인포그래픽 PDF, KBB, NerdWallet·Bankrate 리파이 요건, Chase 코사이너, ProPublica 디퍼먼트, NerdWallet MIT 마크업, IRS 클린비히클, Federal Register 차량대출이자 공제 최종규칙, IRS Pub 463, fueleconomy.gov, NHTSA). Carfax·Cox·Experian 평균납입액은 원문 URL 미확인이라 **넣지 않음**. 링크 추가라 lastmod 미변경.
  2. **홈에 구조화 데이터 0개** → WebSite + Organization(JSON-LD @graph, publishingPrinciples=editorial-policy) 추가. favicon은 112px 미만이라 logo 미지정.
  3. **숨김 광고 자리표시 `<div class="ad-banner">Advertisement · Google AdSense</div>` 227개(137페이지)** — CSS로 숨겼지만 HTML·텍스트 추출엔 그대로 남아 있었음. 전부 삭제(`.ad-banner{display:none}` CSS는 유지).
  4. 전 페이지 모바일 스윕(150개)에서 `tools/car-maintenance-cost-calculator.html` 정비 항목 표가 28px 넘침(기존 결함) → 래퍼 + 모바일 패딩 축소로 화면 안에 맞춤.

### 결론
- 사이트 쪽 걸림돌은 이번으로 거의 다 걷어냄. 남은 원인은 여전히 **크롤 수요(신생 도메인·외부 링크 0·YMYL·익명)**.
- **URL 검사·크롤링 통계는 사용자가 이미 여러 번 확인함. 사용자는 자연 크롤링을 더 안전하다고 판단 → 이 두 가지 확인을 다시 요청하지 말 것.** 색인 생성 요청 권유도 금지(기존 규칙). 방침: 사이트 쪽 문제를 하나씩 고쳐 나가며 자연 크롤링을 기다림.

### 규칙 추가
- **새 글·툴에서 수치를 인용하면 Sources 블록에 원문 링크를 같이 넣을 것**(직접 열어 확인한 URL만). 블록 형식은 `class="sources"` div, Related 박스 바로 위.
- 광고 자리표시 div 다시 넣지 말 것(새 페이지 템플릿에서도 제거됨).

## 6-33. 11/9 주간 세션: 코사이너 측 리스크(툴+블로그) + EV vs gas 전면 갱신 + 낡은 가스값 3페이지

### 자료
- **첨부 Bing 2개(PageTraffic·Keyword 11/9)는 ecoenergycalc.com 자료** — autocalchub 아님. 이번 주 Bing 판단은 11/2자 기준. (다른 사이트 파일 혼입은 과거에도 반복됨 → 파일명 도메인 먼저 확인할 것)
- 구글 Coverage: 차트 10/23에서 갱신 안 됨(발견됨 119·크롤링됨 2, 탈출 0). 노출 페이지 24, 클릭 0. 변화 없음.
- GA4(10/12~11/8): 활성 303, 참여 48.5초. 조회 상위 salary 74·**EV vs gas 49**·gas-tank 32·EV tax credit 20. bing 154세션.

### 판단 (수익화 우선순위)
1. **신규: 코사이너 "본인" 쪽 리스크** — 지금까지 코사이너 클러스터는 차주 관점(금리 절감·코사이너 해제)뿐. 코사이너가 되는 사람(부모 등) 관점 + **모기지 DTI 영향**은 웹서치상 RateGenius·gustancho·Fool 등 글뿐, **잃는 주택 구매력을 계산하는 툴 없음**. 모기지(최고 단가 업종) + 오토론 양쪽 수익화.
2. **EV vs gas 전면 갱신** — GA 조회 2위(49)인데 "Updated July 2026"·$0.16/kWh·$4.48(9월) 기준. Bing 522노출 18위로 순위 약함. AAA 2026 YDC(EV 중형세단 $3,080/년 더 비쌈)라는 강한 신규 근거.
3. 낡은 가스값($3.40) 3페이지 정리.

### 작업
- `tools/cosigner-risk-calculator.html` (신규, Financing, 🏠) — ① 차 할부금이 코사이너 DTI에 들어가 줄어드는 모기지·주택가격(DTI 한도 36/43/45/50%, 30년 고정 금리 입력, 세금·보험·HOA, 계약금%) ② 차주가 N개월 후 연체 시 압류 부족분(잔액 + 비용 − 경매가; 신차 1년 20%·이후 15%/년, 중고 15%/년 감가 — 사이트 감가 글·감가 계산기와 동일 기준). 12개월 예외 안내.
  - 기본값 $25k·9.5%·60개월, 월소득 $8,000·기타 부채 $400·45%·$450·7.18%·10% → 월 $525가 **모기지 $77.5k·주택가 $86.1k 감소**, 24개월 후 연체 시 부족분 ~$3,991.
- `blog/will-cosigning-a-car-loan-affect-buying-a-house.html` (신규) — DTI 처리, 할부금별 손실표($100당 ~$14,800 @7.18%), **Fannie Mae B3-6-05: 타인이 12개월 연체 없이 갚은 기록(본인 계좌 이체·명세서) 있으면 DTI 제외**, 신용 영향, 압류 부족분(Experian), 안전하게 코사인하는 법(집 먼저 사고 코사인).
- `blog/electric-vs-gas-car-true-cost.html` (보강) — Quick answer + "What AAA's 2026 Numbers Say" 섹션(차급×EV/가솔린/하이브리드 연비용 표, 모바일에 맞게 `min-width:0`), 전기 18¢/kWh·가스 $4.17로 연료표·5년 비교 재계산(RAV4 가솔린 30MPG 명시: 5년 $5,610 가솔린 유리, 2만 마일이면 사실상 동일, 1.5만 마일×8년이면 EV $1,480 유리 — 계산 가정 본문 명시), meta 교체, Sources에 AAA 2026·Quartz 추가.
- 가스값 $3.40 → $4.17: `how-to-calculate-fuel-cost-road-trip`, `how-to-improve-car-gas-mileage`, `how-much-does-ev-cost-to-charge-at-home`. **`is-a-high-mpg-car-worth-the-extra-cost`($3.30 표 전체)는 아직 남음.**
- 허브/홈(46+)/sitemap(151)/llms, 내부링크 7개. 30일 지난 10/5 페이지 New 배지 제거.

### 데이터 출처 (직접 확인)
- Freddie Mac PMMS 11/5: 30년 7.18%·15년 6.57%. Fannie Mae B3-6-05(12개월 납부 기록 시 제외). Experian 코사이너 압류(동일 책임·부족분·7년). AAA 2026 YDC·Quartz 차급별 ¢/mi.

### 검증
- 코사이너 리스크 툴: 파이썬 독립 구현 ↔ node 목업 DOM 6개 시나리오 일치(DTI 여유 없음·완납 후 시나리오 포함).
- Playwright 전 페이지(152) 모바일 스윕: 넘침 0·nav 1·JS 오류 0. 신규 툴 390/1280 결과 간격 69px. 검증 스크립트 전체 통과.

### ⚠️ 다음 세션 필독
1. Bing 자료가 autocalchub 것인지 파일명부터 확인.
2. EV vs gas(18위) 순위·CTR 변화, best-time 연말 시즌 CTR.
3. `is-a-high-mpg-car-worth-the-extra-cost` 가스값 표 갱신.
4. 코사이너 클러스터 5개(차주 측 2·해제 2·코사이너 측 2) 반응 — 확장 후보: "코사이너가 차를 팔 수 있나/명의", FHA·VA의 코사인 부채 처리.

## 6-34. 11/16 주간 세션: 보험 클러스터 확장(풀커버리지 해지 툴+블로그) + 고연비 글 가스값

### 자료
- **Bing은 이번엔 일별 추이(SearchPerformanceOverview, 같은 파일 2개)만** — 페이지·키워드 리포트 없음. 주별: 10/19주 클릭 37·노출 2,133(최고) → 10/26주 27/2,109 → 11/2주 21/1,967 → 11/9주(5일치) 11/1,316. **노출은 주 ~2,000 유지, 클릭만 하락(CTR 1.7%→1.1%)**. 페이지 데이터가 없어 원인 특정 불가 — 다음에 PageTraffic 오면 salary·fill-up·gas-tank 순위/CTR부터 확인. (GA4도 salary 87→74→53, gas-tank 33→32→20 조회로 같은 방향; 연말 차 구매 비수기·가스값 하락 영향 가능성)
- 구글 Coverage(11/9자): 발견됨 119→123(10/26·11/2 신규 4개 추가), 크롤링됨 2, **탈출 0**. 노출 페이지 24·클릭 0. 변화 없음.
- GA4(10/19~11/15): 활성 290, 참여 46.2초. salary 53·EV vs gas 42·EV tax credit 23·gas-tank 20·사전승인 14(↑)·코사이너 계산기 10.

### 판단
- 수익화 최상위 업종인 **자동차 보험** 클러스터가 얇음(보험료 낮추기 블로그·보험 견적기·GAP뿐). "언제 풀커버리지(자차·자기차량손해) 빼나" 검색결과는 Bankrate·Policygenius·Clark·Zebra·KBB 등 **글뿐, 계산기 없음** → 계산기 + 차값별 표 롱테일 글로 진입.

### 작업
- `tools/drop-full-coverage-calculator.html` (신규, Running Costs, 📉) — 보장별(충돌·종합) **III 10배 규칙**(차값 < 연 보험료×10이면 해지 고려), 자기부담금 뺀 최대 보상액, HLDI 평균 청구빈도(충돌 6.1·종합 8.04 /100대·년)·평균 청구액($8,739·$2,356, 차값 상한)으로 평균 보상액, 감가율로 10배선 아래로 내려가는 연도, 대출/리스 시 "유지 필수", 저축으로 차 교체 가능 여부. 판정 5종(둘 다 유지/충돌만 해지/둘 다 해지/경계-저축 먼저/대출 필수).
  - 기본값 차값 $4,500·충돌 $516·종합 $283(NAIC 2024 평균)·자기부담 $1,000/$500·저축 $5,000 → "Drop Collision, Keep Comprehensive", 연 $516 절약.
- `blog/is-full-coverage-worth-it-on-an-older-car.html` (신규, Running Costs) — 차값별 판정표($2k~$10k), 평균 보험료 기준 충돌 해지선 ~$5,200·종합 ~$2,800, 청구 확률(충돌 16년에 1번꼴), 해지 조건(완납·교체 가능), 자기부담금 상향 대안, $10k 차는 15%/년 감가로 약 5년 후 선 아래.
- `blog/is-a-high-mpg-car-worth-the-extra-cost.html` (보강) — 가스값 $3.30 → $4.17로 표 3개·본문 전부 재계산(25→35MPG 연 $715·월 $60, 페이백 표). **이로써 낡은 가스값 이월 과제 종료**(남은 $4.48은 날짜 명시된 9월 수치).
- 허브(Running Costs)·홈(47+)·sitemap(153)·llms, 내부링크 8개. 30일 지난 trade-in-vs-private-sale 툴 New 배지 제거.

### 데이터 출처 (직접 확인)
- NAIC 2024 Auto Insurance Database 평균 보험료(책임 $813·충돌 $516·종합 $283·합계 $1,613). KBB(III 10배 규칙 인용). HLDI R-23(충돌 6.1/100, $8,739)·C-22(종합 8.04/100, $2,356) — 2020~22년식 기준이라 노후차엔 상한(차값) 적용.

### 검증
- 풀커버리지 툴: 파이썬 독립 구현 ↔ node 목업 DOM 7개 시나리오 일치.
- Playwright 전 페이지(154) 모바일 스윕 넘침 0·JS 오류 0, 신규 툴 결과 간격 69px, 블로그 표 모바일 폭 맞춤(`min-width:0`). 검증 스크립트 통과.

### ⚠️ 다음 세션 필독
1. **Bing 클릭 하락 원인** — PageTraffic/Keyword 리포트 오면 상위 페이지별 순위·CTR 비교(10/26 자료와).
2. 보험 클러스터 확장 후보: "자기부담금 $500 vs $1,000 계산", "차량 연식별 보험료"(대형사 경쟁 확인 필요).
3. 코사이너 5종·연체·EV vs gas 갱신 반응.

## 6-35. 11/19 구글 색인 정밀 점검 (사용자 지시 2회차)

### 새로 확인한 것
- **색인된 24~25개의 정체**: 홈 + 7/17 이전 출시 초기 범용 계산기(car loan·MPG·fuel cost·depreciation·EV charging·affordability·road trip·gas vs EV·insurance·used car value·down payment·sales tax·0% APR) + 초기 블로그 몇 개 + glossary 허브(127단어). 구글이 이 사이트를 판단하는 표본이 "어디에나 있는 범용 계산기"이고 순위도 37~58위권(홈 58, MPG 53).
- **Bing에서도 노출 0인 페이지**: 9/30 이전 생성 135개 중 77개가 11/2 누적 Bing 노출 0 → 검색 수요 자체가 거의 없는 주제가 많음. 구글이 "크롤할 가치 낮음"으로 보는 근거와 같은 방향.
- **외부 언급**: kittylaunch·Product Hunt·startupa.ge 디렉터리 등록 정도(GA에 foundrlist 유입 1). 실질 백링크 사실상 없음.
- **날짜 신호 불일치(수정함)**: JSON-LD dateModified가 사이트맵 lastmod와 **97페이지에서 달랐음** — 9/29 일괄 갱신·10/5 링크만 추가 등에서 dateModified만 올라간 흔적. 화면 "Updated 월"도 16페이지 불일치(5개는 실제보다 늦은 달 표시 = 과장). 구글은 lastmod가 실제 변경과 일관될 때만 신뢰하므로, **git 기반 lastmod(10/7 재계산·이후 규칙 유지)를 기준으로 dateModified·화면 날짜를 전부 맞춤(99개 파일)**. ※ 참고: 초기 handover의 세션 라벨 날짜(예 "10/26 주간 세션"이 실제 9/21 커밋)가 틀린 경우가 있어 git 커밋 날짜가 진짜 날짜임.
- 그 외 재확인 이상 없음: 플레이스홀더 텍스트 0, 공용 JS에 리다이렉트·noindex 없음, CLS 0·LCP 양호(실험실 측정), 연락처 이메일 있음.
- 라이브 사이트·archive.org는 이 환경에서 접근 불가(도메인 과거 이력 확인 못 함).

### 신뢰 페이지 보강 (실제 사실만)
- `methodology.html`: "How We Check the Math"(9월 이후 신규 계산기 독립 구현 대조·화면 확인) + 실제 사용 출처 목록 링크화(Experian·AAA·FICO·NAIC·HLDI·Freddie Mac·Fannie Mae·IRS·Federal Register·fueleconomy.gov), Last reviewed November 2026.
- `editorial-policy.html`: `#corrections`에 실제 정정 이력(11월 가스값·10월 판매세 계산기·10월 트레이드인 주 목록·7월 EV 세액공제).
- `about.html`: "What We Cover"를 현재 클러스터로 갱신.

### 결론 (변동 없음, 근거 보강)
- 기술 결함 없음. 정체 원인은 구글의 사이트 단위 판단(신생·백링크 0·YMYL·익명·대량 템플릿형 콘텐츠·수요 없는 주제 비중 높음).
- 사이트 안에서 할 수 있는 건 거의 소진. **외부 링크/언급**이 유일한 큰 레버 — 사용자에게 저비용 방법 제안함(기자 질의 응답 플랫폼에 데이터 인용 제공, 질문 커뮤니티 실답변). **링크 구매는 금지(페널티 위험).**
- 도메인 유지비는 연 $10.46 수준.

## 6-36. 11/19 홈페이지 전면 리뉴얼 (사용자 지시: 애드센스 "가치 없는 콘텐츠" 대응, 첫인상 개선)

### 바뀐 구조 (`index.html`)
1. **히어로**: "Car money decisions, worked out." + 차별점 문장(기본 계산기가 못 답하는 질문, 가정 공개, 출처 링크) + 버튼 2개(계산기 찾기 / How we calculate) + **"Common questions" 칩 6개**(연봉 예산·쿼터탱크 주유비·우버 vs 소유·자차 해지·연체·트레이드인) + 우측 **"Numbers we're using now" 카드**(가스 $4.17 AAA 11/1, 모기지 7.18% Freddie Mac 11/5, 중고차론 프라임 8.81% Experian Q2, 신차 보유비 $1,072/월 AAA 2026). ⚠️ **이 카드 수치는 낡으면 역효과 — 가스값·금리 갱신 때 같이 바꿀 것.**
2. **"Answers you won't get from a payment calculator"**: 실제 사이트 수치 3개($77,500 코사이너→모기지, $3,080 EV 연 추가비용, $1,100+ 30일 연체) → 각 툴/글 링크.
3. **"Start with the decision you're making"**: 기존 47개 툴 카드 벽을 **6개 그룹(구매·대출·운행비·EV·가치/판매/청구·리스/생활/업무) 질문형 목록**으로 재구성(47개 링크 전부 유지, 빌드 시 기존 링크 집합과 일치 assert). CSS columns 2열 메이슨리.
4. **"How we build these"**(사실만): 수식 설명, 출처 링크, 신규 계산기 독립 구현 대조, 갱신·정정 공개 → methodology·정정 이력·about 링크.
5. **Guides**: 최신 3개 카드 + "Most read" 6개(Bing 상위 글).
- 제거: "0 Hidden fees / 100%" 같은 빈 통계, "Built for real drivers" 블록.
- title/description/og/WebSite JSON-LD description 교체: "AutoCalcHub — Free Car Cost Calculators With the Math Shown".
- 푸터 아래 런칭 디렉터리 배지 줄(사용자가 직접 넣은 것)은 그대로 둠. ⚠️ 그중 `boostdomainrating.com`(도메인 점수 올려주는 서비스) 배지는 구글 링크 정책상 좋지 않은 신호일 수 있어 사용자에게 제거 여부 판단 요청함.

### ⚠️ 이후 사이트 반영 스크립트 변경점
- 홈에 `class="tool-card"`·`>47+<` 통계가 **더 이상 없음**. 새 툴 추가 시: 해당 그룹 `<div class="group" id="g-buying|g-financing|g-running|g-ev|g-selling|g-life">`의 `<ul class="tool-list">`에 `<li><a href="tools/X.html"><span class="t-name">이름</span><span class="t-q">질문</span></a></li>` 추가 + 히어로 `<strong>47</strong> calculators`와 "All 47 calculators" 숫자 +1.
- 새 블로그: `<div class="blog-grid">`의 최신 3개 카드 교체 방식은 동일(4칸 들여쓰기 `<a href="blog/..." class="blog-card">`), 히어로 `<strong>93</strong> guides`·"View all 93 guides" 숫자 +1.

### 검증
- Playwright 1280/390 전체 스크린샷 확인: 가로 넘침 0, JS 오류 0, nav 1. 검증 스크립트 통과.

### 후속 (같은 날): Most read 입체감 + 허브 2개 헤더 통일
- 홈 "Most read": 남색 그라데이션 패널 + 흰 카드형 항목(번호 배지, 1위 주황, 호버 시 떠오름·화살표) 2열 그리드. 가이드 섹션 하단 여백 축소.
- `tools/index.html`·`blog/index.html`: 홈과 같은 **남색 히어로 밴드**(태그·H1·설명·카테고리 이동 칩+개수) 추가. 각 `category-header`에 `id="cat-…"` 부여(칩 앵커). 툴 허브의 낡은 문구 "These 21 calculators…" 삭제. 블로그 H1 "Auto Blog" → "Car Money Guides".
- ⚠️ 칩을 `<nav>`로 만들면 전역 헤더 `nav` 스타일이 먹어서 깨짐 → `<div class="hub-jump" role="navigation">` 사용.
- **블로그 허브에서 빠져 있던 글 1개 발견·추가**: `what-is-a-good-car-payment-per-month.html`(Financing 섹션). 이제 93개 전부 허브에 있음.
- ⚠️ 이후 신규 글/툴 추가 시 허브 히어로 숫자도 갱신: 툴 허브 `47 free calculators`·`47 calculators for…`·해당 칩 `<span>개수</span>`, 블로그 허브 `93 guides`(2곳)·해당 칩 개수.

## 6-37. 11/19 이미지 작업 (사용자 승인: 1번 데이터 차트 + 2번 대표 이미지, 스톡 사진은 안 함)

### 대표 이미지(og:image) — 전 페이지 153개
- `assets/img/og/<slug>.jpg` (1200×630, 사이트 남색·주황, 제목=H1, 태그=Guide/Calculator/Glossary/About, 약 55~70KB). slug 규칙: `blog/x.html`→`blog-x.jpg`, `tools/index.html`→`tools.jpg`, 홈→`index.jpg`.
- 모든 페이지 `<link rel="canonical">` 바로 뒤에 og:type/site_name/title/description/url/image(+width/height/alt) + `twitter:card summary_large_image`. 블로그 Article·툴 WebPage JSON-LD에 `"image"` 추가(140개).
- ⚠️ **신규 페이지는 반드시** 만든 뒤 `python3 scripts/og/make_og.py blog/새글.html tools/새툴.html` 실행(카드 생성+메타+JSON-LD image, 재실행해도 중복 안 생김). 제목 바꾼 페이지도 같은 명령으로 재생성. `--all`은 전체 재생성. (`scripts/`는 Jekyll 빌드 제외 폴더)

### 데이터 차트 — 상위 글 6개 (사이트 자체 수치로 그린 원본, HTML/CSS)
- 공통 CSS: `assets/css/style.css` 맨 아래 `.dchart`/`dc-*`. 이미지 파일 아님(가볍고 모바일 글자 크기 유지). 표는 그대로 두고 차트를 표 아래에 추가(표 = 접근성용 데이터 보기).
- salary(35% 규칙 상한가 파란 막대 + KBB 평균 신차가 $51,109 주황 막대 — 처음엔 세로 기준선이었으나 사용자가 "저 선 뭐냐"고 해서 막대로 교체, 기준선 방식은 쓰지 말 것, 본문 "$50,000" 문구도 KBB 10월 수치로 교체 + Sources 블록 신설) / fill-up(차종별 1회 주유비, 연한 끝=탱크 범위) / own-per-month($1,072 항목별) / EV vs gas(EV−가솔린 연간 차액, 발산형) / late payment(30일 연체 후 다음 대출 추가 이자) / full coverage(보장 대비 보험료 배수 선그래프 + 10x 기준선).
- 6개 모두 dateModified·"Updated November 2026"·sitemap lastmod 11-19.
- ⚠️ 차트 안 수치는 본문 표와 같은 값. **본문 수치(가스값·AAA·금리 등) 갱신 시 같은 글의 `<figure class="dchart">` 안 값·막대 width %도 같이 고칠 것** (생성 함수 참고: `scripts/charts.py`).
- 색: 파랑 #3b6ea5 / 주황 #f47c20 (색약 검증 통과), 텍스트는 본문 색만.

### 검증
- 153개 og 이미지 파일 존재 확인, verify.py ALL PASS, 모바일 390px 전체 154페이지 가로 넘침 0, 차트 6개 1280/390 스크린샷 육안 확인.

## 6-38. 11/23 주간 세션: 가스값 $3.72 전면 갱신 + MPG 글 CTR 보강 + 보험 자기부담금 클러스터(툴+블로그) + 404 광고 제거

### 자료 판독
- **Bing PageTraffic(누적형 리포트 — 매번 이전 값에 더해짐, 차이로 기간 성과 계산)** 11/2→11/23 3주: 노출 +3,406·클릭 +38. 전체 66페이지 노출 14,134·클릭 254.
  - **11/16 "Bing 클릭 하락" 원인 = salary 글 순위 하락**: 누적 평균순위 3.9→4.1, 최근 3주분 역산 ≈ **4.9위**(이전 ~3.9). 3주 노출 +626인데 클릭 +9(이전 1주 +279/+15). 순위 1단계 하락이 CTR을 반토막냄. 11/19 차트 추가 반응 대기.
  - **MPG 글: 노출 2,595(사이트 2위)·클릭 8 = CTR 0.3%** at 5.7위. 키워드는 "what is a good mpg"류 + **"is 23/25/28/30/32/35… mpg good" 숫자형 롱테일 100개 이상**. → 이번 세션 보강.
  - gas-tank 툴 노출 867→1,682(거의 2배)·클릭 23→29. fill-up 글 1,260→1,542. 주유 클러스터가 Bing 성장 축.
  - Bing 키워드: 차종별 주유비 롱테일("cost to fill up a silverado/corvette/malibu…") 다수 — 차종별 탱크 표 페이지 후보(아래 다음 과제).
- **구글 Coverage(11/16자)**: 발견됨 123→125(11/9 코사이너 2개 추가분), 크롤링됨-미색인 2→3(**what-is-good-interest-rate 11/16 크롤**됨, 색인은 안 됨). 노출 페이지 ~23, 평균 60위, 클릭 0. **변화 없음.** 11/16 풀커버리지 2개는 아직 어느 목록에도 없음.
- **GA4(10/26~11/22)**: 활성 610. ⚠️ **1위 페이지가 "Page Not Found"(404) 조회 276·사용자 276·이탈 100%**, 같은 기간 11/15·16 이틀에 직접유입 신규 302명 급증. 사이트에서 URL을 삭제/변경한 적 없음(git 이력에 삭제·이름변경 0) + 내부 깨진 링크 0 → **존재하지 않는 주소를 대량 요청한 유입**. 어떤 주소였는지는 GA4 "페이지 경로" 차원으로 사용자 확인 필요(보고에 안내함). 실제 검색 유입: bing 101·ddg 35·yahoo 12·ecosia 5.

### 작업
1. **가스값 갱신 $4.17(11/1) → $3.72 (AAA 11/20 주간 발표, 한 달 전 $4.30·1년 전 $3.09)** — 14페이지 전 파생 수치 재계산 + 홈 카드 + fill-up 차트 재생성 + editorial-policy 정정 이력.
   - fill-up 글·gas-tank 툴·fuel-cost·mpg·road-trip·gas-vs-ev·ev-charging 툴, EV 충전·EV vs gas·로드트립·고연비·연비개선 글.
   - gas-tank 툴 `PRICE = {regular:3.72, mid:4.23, premium:4.63, diesel:6.00}` — 중·고급은 AAA 11/1 등급 차(+0.51/+0.91) 유지, 디젤은 AAA 11/16 $6.00(최신 확인 가능 값). 11/1 등급별 가격·주별 가격 문장은 날짜 명시로 유지.
   - fill-up 글 디젤 문단: AAA 11/16 디젤 $6.00 vs 일반 $3.81(차 $2.19), 손익분기 35 MPG.
   - **EV vs gas 결론 일부 변경**: 5년 RAV4가 $6,510 저렴(이전 $5,610), 2만 마일·5년도 RAV4 $1,680 저렴, **1.5만 마일·8년은 이제 가솔린이 $320 앞섬**(이전 EV $1,480 우위) — 본문과 정정 이력에 명시.
   - 홈 "Numbers we're using now" 가스 $3.72(AAA 11/20). 모기지 카드는 7.18%(11/5) 유지 — Freddie Mac 11/19 7.28%이나 cosigner-risk 툴·글이 7.18% 기준이라 일관성 위해 보류(다음 금리 갱신 때 툴+글+카드 같이).
   - ⚠️ **가스값 갱신 규칙(신규)**: 전국평균이 사이트 값 대비 **±7% 이상** 움직이면 클러스터 전체 갱신. 그 미만이면 홈 카드만. 갱신 대상 목록 = `grep -rl '3\.72' --include=*.html .`
2. **MPG 글 보강**(`blog/what-is-a-good-mpg-for-a-car.html`) — CTR 개선 목적.
   - **"Check your MPG" 위젯**(MPG·차종 10종·연 주행거리 → 등급 배지·차급 기준·연료비·동급 평균 대비·"다른 차종이면 good" 목록). 차급 기준 = 기존 본문 표와 동일 값(JS `C` 객체).
   - "Look up your exact number" 표 18행→**30행**(검색되는 숫자 14·21·22·26·27·31·33·34·40·45·47·50·55·60 추가, 각 행 판정은 차급 표에서 계산해 작성). 연료비 열을 **낡은 $3.30 → $3.72**로. "Dollar terms" 표도 **낡은 $4.48(9월) → $3.72**.
   - title "What Is a Good MPG for a Car? Check Your Number by Vehicle Type (2026)", description 첫 문장에 차급별 답 + "Type your MPG". og 카드 재생성.
3. **신규 보험 클러스터 2탄** (수익화 최상위 업종 확장, 11/16 handover 후보 1번)
   - `tools/car-insurance-deductible-calculator.html` (Running Costs, 🛡️) — 현재 보험료·현재/목표 자기부담금($250~$2,500)·견적(선택)·청구 빈도(ISO 2024 평균 8.1건/100대·년 = 12년에 1번)·비상금·대출/리스 상한 → 연 절약액, 청구 1건당 추가 부담(차액), **손익분기(차액÷절약 = N년에 1번 이상 청구하면 손해)**, 기대 순이익(연/5년), 절약이 차액을 채우기 전 청구 확률(포아송), 단계별 사다리. 판정 6종(상한 초과/절약 없음/유지/현금 먼저/근소/올려라).
     - 절약률: **NerdWallet(Quadrant 4억 건, 2026-07-29)** 중앙값 $250→500 10.4%, $500→1,000 12.8%, $1,000→2,000 13.5%, $2,000→2,500 6.1%(풀커버리지 총보험료 대비, 단계 누적 곱). 기본 보험료 $1,613(NAIC 2024, 풀커버리지 툴과 동일).
     - 청구 빈도·심도: **III/ISO 2024 충돌 4.16·종합 3.95 /100 car-years, 평균 $5,489·$2,306**.
     - 보수적 가정: 모든 청구를 차액 전액으로 계산(작은 청구는 실제 추가 부담이 더 적음) — 본문에 명시.
   - `blog/should-you-raise-your-car-insurance-deductible.html` (Running Costs) — 퀵앤서($500→$1,000 = 연 $206, 2.4년에 1번 이상 청구 시에만 손해), 보험료 수준별 절약표, 단계별 손익분기표, 실제 청구 빈도, $1,000 가치 조건(현금), $2,000 조건, 충돌/종합 분리 설정, 오래된 차는 해지 검토(풀커버리지 글 연결), 흔한 실수. 키워드: "500 vs 1000 deductible", "is a 1000 deductible worth it", "should I raise my deductible", "deductible break even". 경쟁: Insurify·Bankrate·NerdWallet·Zebra 등 글 위주, 계산기는 소형 사이트뿐 → 손익분기 수학으로 차별.
   - 통합: 블로그 허브 Latest/Running Costs(94, 칩 13)·툴 허브 Running Costs(48, 칩 8)·홈 g-running 그룹·히어로 48/94·최신 카드·sitemap 155·llms·og 카드. 관련글: 풀커버리지 툴/글·보험료 낮추기 글·보험 견적기(10개 상한 유지) + 풀커버리지 글·보험료 글 본문 문맥 링크 1개씩. 30일 지난 New 배지 4개 제거(one-car·uber·defer·first-car).
4. **404 페이지에서 AdSense 스크립트 제거** — 콘텐츠 없는 오류 페이지 광고는 AdSense 정책 위반 소지(재신청 대비). GA는 유지(잘못된 주소 추적용).

### 검증
- 자기부담금 툴: 파이썬 독립 구현 ↔ 실제 브라우저 6개 시나리오 판정·수치 일치(반올림 1건 $778.5 차이뿐).
- MPG 위젯: 390/1280 동작·출력 확인, JS 오류 0.
- verify.py ALL PASS(156 files, sitemap 155), 모바일 390px 전체 156페이지 넘침 0, 신규 블로그 표 2개 모바일 폭 맞춤(열 축소·nowrap).

### ⚠️ 다음 세션 필독
1. **salary 글 순위(최근 ~4.9위) 회복 여부** — 다음 PageTraffic에서 누적값 차이로 최근 순위 역산(공식: (새노출×새순위−옛노출×옛순위)÷노출증가분).
2. **MPG 글 CTR** 0.3%에서 변하는지(제목·위젯 효과).
3. **404 급증 주소** — 사용자가 GA4에서 경로 알려주면, 실제 있을 법한 주소(오타·옛 경로)면 리다이렉트 페이지 검토, 봇 스캔(wp-admin 등)이면 무시.
4. 후보: **차종별 탱크 용량·주유비 표 페이지**("cost to fill up a silverado" 등 Bing 롱테일) — 탱크 용량은 제조사 사양으로 차종마다 확인 필요(추측 금지). 보험: "collision vs comprehensive deductible", "차량 연식별 보험료".
5. 금리 갱신 시: Freddie Mac 7.28%(11/19) → cosigner-risk 툴·글·홈 카드 함께. Experian Q3 2026 나오면 사전승인·연체·코사이너 표 갱신.

## 6-39. 11/30 주간 세션: 차종별 주유비 신규 글 + gas-tank 툴 차종 선택 + salary 연봉표

### 자료 판독
- ⚠️ **정정: Bing PageTraffic은 누적이 아니라 기간 이동형(rolling window)**. 이번에 salary 클릭 99→97, MPG 노출 2,595→2,545처럼 **줄어든 값**이 나옴 → 6-38의 "누적 차이로 최근 순위 역산" 공식은 쓰지 말 것. 주별 비교는 같은 리포트끼리 단순 비교만.
  - 11/23→11/30: 페이지 합계 노출 14,134→15,118, 클릭 254→251(정체). salary 3,002/97, 평균 4.12→4.29위(완만한 하락 지속). gas-tank 1,682→2,142(+27%)인데 클릭 29→29 → CTR 1.35%. fill-up 1,680/19. MPG 2,545/8(11/23 변경분은 아직 반영 전으로 보임).
  - 키워드: 차종·탱크 용량별 주유비 롱테일 계속("21.5 gallon tank", "fill up a jeep", "17 gallon tank", "2008 BMW 328i"), "max car payment by salary", "what percentage of salary to spend on car"(3노출 3클릭 1위).
- **구글 Coverage(11/27자)**: 발견됨 125→129(11/16·11/23 신규 4개). ⚠️ **크롤링됨-미색인 3→33 급증(11/27 하루에 +30)**. 그런데 표(다운로드)에는 여전히 3개만 나옴(표가 차트보다 늦게 갱신). 발견됨이 줄지 않았으므로 **이 30개는 사이트맵 밖 주소일 가능성이 큼**(전체 알려진 주소가 사이트맵 156개보다 많아짐). 다음 주 표에 실제 주소가 나오면 확인할 것: 사이트맵 페이지면 "구글이 크롤은 시작" 신호, 이상한 주소(쿼리 붙은 주소·확장자 없는 주소·assets 파일)면 원인 추적.
- GA4(11/2~11/29): 활성 643, 404 조회 276(11/15·16 급증분 그대로), **chatgpt.com 유입 첫 등장(세션 2)**. bing 107·ddg 36 세션.
- AAA 가스: 11/29 약 $3.52(언론 인용, AAA 공식 주간 발표는 미확인). 사이트 $3.72 대비 −5% → **±7% 규칙상 이번엔 클러스터 갱신 안 함, 홈 카드도 $3.72 유지(사이트 내 일관성)**. 다음 AAA 주간 발표가 $3.46 이하이면 전체 갱신.

### 작업
1. **신규 `blog/cost-to-fill-up-popular-cars-trucks-suvs.html`** (Running Costs) — "How Much Does It Cost to Fill Up a Truck, SUV or Car? 27 Popular 2026 Models". 픽업 7행·SUV 15행·승용/미니밴 6행: 탱크(gal)·만탱크 비용($3.72)·주행가능거리(탱크×EPA 복합연비 트림 범위). F-150·Silverado·Wrangler·RAV4/CR-V/Camry 개별 H2(롱테일 "how much does it cost to fill up a ___"), 탱크 크기별(10~36gal) × 4가격($3.25/$3.72/$4.25/$5.00) 표, 고급유 영향, 경고등 2~3갤런 남음.
   - **탱크 용량 출처: KBB 2026 사양 페이지 모델별 직접 확인**(차종마다 WebSearch→WebFetch). F-150은 Ford 2026 사양 PDF로 교차 확인: 대부분 36gal, 하이브리드 30.6, 2.7/5.0 단축 휠베이스 23. Ram 1500 33(Warlock·Rebel 26). Maverick 하이브리드 13.8/가솔린 16.5. Explorer 17.9(ST 20.2). RAV4 2026은 하이브리드 전용 14.5. Camry 13(하이브리드 전용). Elantra는 정확한 값 확인 실패로 **제외**(cars.com "about 12").
   - 확인한 값(재사용용): Tundra CrewMax 32.2·Silverado 1500 Crew 24·Tacoma Double 18.2·Suburban 28·Tahoe 24·Grand Cherokee 23·Wrangler 4D 21.5·Pilot 18.5·Outback 18·Highlander 17.9·Forester 16.6·Equinox 15.6·CX-5 15.3·Rogue 14.5·Tucson 14.3·CR-V 14·Odyssey 19.5·Sienna 18·Accord 14.8·Corolla 13.2·Civic 12.4.
2. **gas-tank 툴 보강** — "Vehicle" 드롭다운에 `optgroup` "Popular 2026 models" 28개 옵션(27차종) 추가, 모델 선택 시 탱크 + **MPG 자동 입력**(`data-mpg`, Silverado는 트림 편차가 커서 MPG 미지정). 본문에 신규 글 링크. dateModified·sitemap 11-30.
3. **salary 글 보강**(Bing 클릭 1위, 순위 완만 하락 대응) — "Every Salary From $30,000 to $200,000" 표(35% 가격 상한·10% 월 납입 상한, 11행) + 계산 예시($21,000·5년·7.5% = 월 $421) + 평균 신차 $51,109에 닿으려면 연봉 약 $146,000. dateModified·sitemap 11-30.
4. 통합: 블로그 허브 95(Running Costs 칩 14)·Latest·홈 히어로 95·최신 카드·llms·sitemap 156·og. 관련글: fill-up 글·쿼터탱크 글·gas-tank 툴·트럭 필요 글 + fill-up 글 본문 문맥 링크. 30일 지난 New 배지 1개 제거(late payment).

### 검증
- gas-tank 툴: 모델 선택 → 탱크·MPG·결과 갱신, 탱크 직접 수정 시 Custom 전환, JS 오류 0.
- verify.py ALL PASS(157 files, sitemap 156), 모바일 390px 전체 157페이지 넘침 0, 신규 글 표 4개 모바일 폭 맞춤.

### ⚠️ 다음 세션 필독
1. ~~구글 크롤링됨-미색인 33개의 정체~~ → 12/7 확인: GSC 차트 마지막 점의 일시 값(가짜 신호). 6-40 참고.
2. gas-tank 툴 CTR(노출 급증·클릭 정체) — 신규 글·차종 선택 반영 후 변화 확인. 개선 안 되면 title/description 차종 키워드 보강 검토.
3. MPG 글 CTR, salary 순위(rolling 리포트 단순 비교).
4. 가스값: AAA 공식 주간 발표 확인, ±7% 넘으면 클러스터 갱신(신규 차종 글 표·본문 금액 포함 — 생성 스크립트 없이 손으로 하면 28행×계산 많으니 `tank×가격` 재계산 스크립트로).
5. 후보 유지: 보험 "collision vs comprehensive deductible", 금리 갱신(Freddie Mac·Experian Q3).

## 6-40. 12/7 주간 세션: 세금 환급 클러스터(툴+블로그) 신규 + 작업 스크립트 저장소 이전

### ⚠️ 작업 도구 위치 변경 (컨테이너 교체로 스크래치 스크립트 소실 → 재작성해 **저장소에 보관**)
- `scripts/verify.py` — 태그 균형·커스텀 태그·JSON-LD·canonical·사이트맵 포함/누락·중복 title·깨진 내부 링크·고아 페이지. `python3 scripts/verify.py`
- `scripts/mkpage.py` — `build(kind, slug, title_tag, desc, name, ld_desc, date, content, script='')`. 템플릿: blog=자기부담금 글, tool=자기부담금 툴. 만든 뒤 반드시 `python3 scripts/og/make_og.py <경로>`.
- `scripts/sweep.js` — 390px 모바일 넘침 + JS 오류 전수 검사. 저장소 루트에서 `python3 -m http.server 8777 &` 후 `node scripts/sweep.js [경로일부]`.
- `scripts/charts.py`(데이터 차트), `scripts/og/`(대표 이미지) 기존 그대로. `scripts/`는 Jekyll 빌드 제외 폴더.

### 자료 판독
- **구글**: 발견됨 129(변화 없음), 크롤링됨-미색인 3. 이번 차트도 **마지막 날(12/4)만 33**, 그 전날까지 3 → 11/30에 본 "3→33 급증"은 **GSC 차트 마지막 점의 일시 값(가짜 신호)**. 다음부터 마지막 점 하나만 튄 건 무시. 색인 추정 ~23개 그대로. 구글 첫 클릭(홈 2, 감가상각 툴 1), 툴 몇 개 5~7위.
- **Bing**(rolling): 페이지 노출·클릭 정체(salary 2,979/95·4.34위, MPG 2,445/7, gas-tank 2,351/31, fill-up 1,696/17). 키워드 합계 2,907/237(지난주 2,882/242). 신규 검색어: "how much is half/quarter tank of gas", "is 23 mpg good", "hidden car fees at dealership", "30% salary max for car installment".
- **GA4(11/9~12/6)**: 활성 726. 404 조회 276→**313(+37, 새 404 계속 발생)**. 12/2 신규 41·11/30 37 등 직접유입 소폭 스파이크. google/organic 1·openai 1 첫 등장.
- **가스값**: AAA 12/3 주간 $3.50(12/4 $3.4956), 1년 전 $2.99. 사이트 $3.72 대비 −5.9% → 규칙(±7%)상 갱신 안 함. **$3.46 이하로 가면 전체 갱신**(차종별 27개 표 포함).
- **Experian Q3 2026(12/3 발표)**: 평균 금리 신차 6.36%·중고 11.16%, 평균 월납 $773·$551, 중고 대출액 $28,358. **신용등급별 표는 PDF에 숫자 없음** → Ask Experian 블로그가 등급별 Q3 수치로 갱신되면 사이트의 Q2 등급표(사전승인·연체·코사이너·좋은 금리 글 등) 일괄 갱신할 것.

### 작업
1. **신규 `tools/tax-refund-car-calculator.html`**(Buying & Financing, 💵) — 모드 2개: ①사는 차 다운페이먼트(환급−쿠션 → 월납 감소·이자 절감·다운 비율 vs 중고 10%/신차 20%) ②기존 대출 원금 상환(같은 월납 유지 → 이자 절감·단축 개월). 신용카드 잔액 입력 시 카드 우선 비교. 기본값: 환급 $3,273(IRS 2026 시즌 5/1 기준 평균), 쿠션 $1,000, 중고 11.16%/신차 6.36%(차종 선택 시 자동 전환).
2. **신규 `blog/should-you-use-tax-refund-on-car.html`**(Financing) — 평균 환급 $3,273(전년 동기 $2,947)의 대출액별 다운 비율표, 금리별 월납·이자 표($28k 중고 60/72개월, $40k 신차), "Should I use my tax refund to pay off my car loan?"($18k·11.16%·48개월 → 10개월 단축·$1,610), 카드·쿠션 우선, PATH Act 환급 보류(EITC/ACTC 2월 중순), "tax refund specials"/BHPH 경고, 신차 이자공제 연결.
   - 키워드/경쟁: "tax refund car down payment"는 Autotrader·Bankrate·Edmunds·KBB·CarGurus·Santander가 점령 → **"다운페이먼트 vs 기존 대출 상환" 비교 계산 + 현재 금리 수치**로 차별, 롱테일 "should I use my tax refund to pay off my car", "tax refund down payment or pay off loan". 1~3월 세금 시즌 수요 대비 선발행(Bing 반영 2~4주).
   - 검증: 툴 4시나리오 ↔ 파이썬 일치(월납·이자·단축 개월·카드 이자).
3. 통합: 블로그 허브 96(Financing 칩 32)·툴 허브 49(Buying & Financing 칩 27)·홈 g-financing 그룹·히어로 49/96·최신 카드·sitemap 158·llms·og. 관련글: 다운페이먼트 글(+본문 "tax refunds" 문맥 링크)·조기상환 글·조기상환 툴·다운페이먼트 툴. 30일 지난 New 배지 1개 제거(cosigner refinance).

### 검증
- verify.py ALL PASS(159 files, sitemap 158), sweep 159페이지 넘침·JS 오류 0, 신규 툴/글 모바일 스크린샷 확인.

### ⚠️ 다음 세션 필독
1. 가스값 $3.46 이하 여부(AAA 목요일 주간 발표) → 넘으면 전체 갱신.
2. Experian Q3 등급별 금리 공개 여부 → 사이트 등급표 일괄 갱신.
3. 404 계속 증가(313) — 경로 확인은 사용자 GA4 "페이지 경로"로만 가능(이미 안내함, 재요청 금지 수준으로 짧게만).
4. 세금 시즌 연계: 1월 중 이자공제 툴·글을 2026 과세연도 신고 기준으로 점검(Schedule 1-A 등 IRS 최종 서식 확인).
5. 후보: "collision vs comprehensive deductible", "half/quarter tank cost" 표(gas-tank 툴 보강).

## 6-41. 12/14 주간 세션: 가스값 $3.46 전면 갱신 + 반 탱크 글 신규 + 차종 27→35

### 자료 판독
- **구글**: 발견됨 129·크롤링됨 3 그대로(차트 마지막 점도 정상). 노출 페이지 소수, 툴 몇 개 5~7위(affordability 4.8, loan 7.1, fuel cost 5.6, insurance estimator 6.4). 클릭 0~1/일. 변화 없음.
- **Bing**(rolling): salary 2,946/91·4.39위(완만 하락 지속), gas-tank 2,584/32(노출 계속 증가), MPG 2,343/7, fill-up 1,697/13(CTR 0.77%로 하락), 신규 차종 글 15/1. 키워드 합계 2,937/227(지난주 2,907/237).
  - **신규 검색어 신호: "how much is half a tank (of gas)" 4노출 2클릭, "half tank $40", "quarter tank of gas cost", "$3.27 gal half tank" 등 반/쿼터 탱크 질문 다수 클릭** → 이번 세션 신규 글. 차종 질문도 계속(Highlander, Altima, Pathfinder, Telluride, Crosstrek, Compass, Malibu, Golf, Civic).
- **GA4(11/16~12/13)**: 활성 619, 404 221(11/15·16 급증분이 기간에서 빠지는 중), bing 66 세션.
- **AAA 12/10 주간 발표: $3.46(정확히 $3.4631)**, 한 달 전 $3.98, 1년 전 $2.94. 디젤 $5.38(12/10). 12/5 기준 중급 $4.02·고급 $4.41(→ 고급-일반 차 $0.93, 중급 차 $0.54), 주별 범위 약 $2.84~$5.56(AAA 지도 범례).

### 작업
1. **가스값 $3.72 → $3.46 전면 갱신**(±7% 규칙 도달) — 16페이지 파생 수치 전부 재계산 + 차트 + 홈 카드 + editorial-policy 정정 이력.
   - gas-tank 툴 `PRICE = {regular:3.46, mid:4.00, premium:4.39, diesel:5.38}`, 힌트·주별 문장 12/5 AAA 지도 범위로(옛 11/1 NC/CA 수치 교체), 등급 문장 12/5 AAA 값, "Grade changes the price by about a quarter"(고급 27%).
   - fill-up 글: 범위 $42~$69, 표/차트, 월 $148, 연간 $1,483/$1,996/$2,595, 1년 전 $2.94 비교(+$390), 디젤 12/10 $5.38(갭 $1.91, 손익분기 34 MPG), 고급 12/5 $4.41 vs $3.48.
   - **EV vs gas: 5년 가솔린 우위 $7,030(이전 $6,510), 2만 마일·5년 RAV4 $2,550 저렴, 1.5만 마일·8년 가솔린 $1,360 앞섬**.
   - MPG 글: 숫자 조회표 30행·달러 표 재계산(스크립트 정규식), JS `GAS=3.46`, EPA $4.15 환산 ×1.2.
   - ⚠️ 다음 갱신 기준: $3.46 대비 ±7% = **$3.22 이하 또는 $3.70 이상**.
2. **신규 `blog/how-much-is-half-a-tank-of-gas.html`**(Running Costs) — 탱크 크기별(10~36gal) ¼·½·¾·만탱크 비용표, 인기 20개 모델 ½·¼→만탱크 표, $20~$60로 채워지는 비율표(12.4/14.5/24gal), 쿼터 탱크 = 경고등 근처, 게이지 비선형, 쿼터 주유 여부는 기존 글로 연결, 고급·디젤. gas-tank 툴 H2 "How Much Is Half a Tank"와 겹치지만 툴은 계산기, 글은 즉답 표로 역할 분리 + 상호 링크.
3. **차종별 주유비 글 27 → 35개 모델**(전부 KBB 사양 직접 확인): Ford Ranger SuperCrew 18gal·21MPG(Raptor 17), Chevrolet Traverse 21.7·21, Ford Bronco 20.8·17~20(Raptor 15 제외), **Kia Telluride는 2026 연식이 없어 2027 모델** 18.8·20~22, Nissan Pathfinder 18.5·21~23, Subaru Crosstrek(가솔린) 16.6·29, Jeep Compass 13.5·26, Nissan Altima 16·28. Highlander/Pathfinder/Altima H2 신설. 전체 $3.46 재계산(표는 스크립트로 재생성), 크기표 가격 열 $3.00/$3.46/$4.00/$5.00. 제목·허브 카드·llms·문맥 링크의 "27" 전부 35로. gas-tank 툴 드롭다운에도 8개 추가(36옵션, Silverado만 MPG 미지정).
4. 통합: 블로그 허브 97(Running Costs 칩 15)·Latest·홈 히어로 97·최신 카드·sitemap 159·llms·og. 관련글: gas-tank 툴(+본문 문맥 링크)·쿼터탱크 글·fill-up 글·차종 글. 30일 지난 New 배지 1개 제거(will-cosigning).

### 검증
- verify.py ALL PASS(160 files, sitemap 159), sweep 160페이지 넘침·JS 오류 0, 신규 글 표 3개·차종 글 표 4개 모바일 폭 맞춤, 드롭다운 Altima 선택 → 16gal·28MPG·$3.46.
- `grep -rn '3\.72'` = 정정 이력 1건만 남음(정상).

### ⚠️ 다음 세션 필독
1. 가스값 $3.22 이하/$3.70 이상 → 전체 갱신(이번 세션 스크립트 `sub()` 쌍 방식 참고, 차종 글은 표 재생성).
2. Experian Q3 등급별 금리 공개 여부(아직 미공개) → 등급표 일괄 갱신.
3. 세금 시즌: 1월 중 이자공제 툴·글 2026 과세연도 기준 점검, 세금 환급 글 반응 확인.
4. 반 탱크 글·차종 35개 글 Bing 반응, fill-up 글 CTR(0.77%) 추이.
5. 후보: "collision vs comprehensive deductible".

## 9. GitHub 작업 방식 안내 (신규 세션 시작 시 참고)

- 이 저장소는 사용자가 매 세션 GitHub Personal Access Token을 직접 발급해서 대화 중에 전달하는 방식으로 운영됨. 토큰이 없으면 clone은 되지만(public repo) push는 불가.
- 작업 시작 시: `git clone` → `git remote set-url origin https://<username>:<token>@github.com/canghun13/autocalchub.git` → `git config user.email/name` → `git pull`로 최신화 후 작업.
- 작업은 사용자가 명시적으로 지시했을 때만 진행 (규칙 1). 신규 콘텐츠는 방향 보고 후 승인받고 작성 시작 (규칙 4).
- 완료 후 커밋 메시지에 변경 이유와 근거(경쟁 강도 확인 결과, 어떤 GSC 신호 때문인지 등)를 상세히 남길 것 — 다음 세션에서 이 로그가 유일한 판단 근거가 됨.
