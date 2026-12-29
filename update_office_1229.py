import json

p = 'office/data.json'
d = json.load(open(p))

d['updated'] = '2026-12-29T10:00:00+09:00'
d['updatedLabel'] = '12.29 10:00'

jobs = [
  {"company": "교원그룹", "title": "정보보안기획 (재공고)", "group": "enterprise",
   "terms": ["4~12년", "종로", "~2027-01-10 23:00"],
   "due": "~2027-01-10 23:00",
   "note": "★★ 신규(재공고) · 리멤버 363126 · 12/09 안내 360003(~12/16) 종료 후 새 ID 재게시 — 정보보호 법·규제 대응, 보안 이슈 모니터링, 사전 보안성 검토, ISMS/ISMS-P 관리·운영 · 우대 AI 활용 자동화·정보보안 자격",
   "star": "★★", "link": "https://career.rememberapp.co.kr/job/posting/363126"},
  {"company": "비즈테크아이", "title": "클라우드 운영 담당자(경력)", "group": "enterprise",
   "terms": ["2~10년", "마포", "~2027-01-27 23:59"],
   "due": "~2027-01-27 23:59",
   "note": "★★ 신규 · 리멤버 363037 · 퍼블릭 클라우드(AWS·Azure·GCP) 인프라 운영, 모니터링, VM 유지보수, 네트워크 모니터링·운영, 운영 개선·자동화, AI 인프라 환경 운영 · 클라우드 운영 2년+",
   "star": "★★", "link": "https://career.rememberapp.co.kr/job/posting/363037"},
  {"company": "신성통상(굿웨어몰)", "title": "굿웨어몰 클라우드 운영 엔지니어 (재게시)", "group": "enterprise",
   "terms": ["2~7년", "강동", "상시"],
   "due": "상시 · 12/28 재게시",
   "note": "★ 신규(재게시) · 리멤버 360243 · 12/20 closed 후 12/28 재게시 — EC2·ECS·RDS·S3·ElastiCache, CloudFront·WAF, VPC·Transit Gateway, IAM·CloudTrail·GuardDuty·ISMS-P, CloudWatch, GitLab CI/CD·Terraform·Bash/Python",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/360243"},
  {"company": "카카오뱅크", "title": "모의해킹 및 취약점분석 담당자 Red Team", "group": "fintech",
   "terms": ["2~10년", "성남 분당", "~2027-01-14 23:30"],
   "due": "~2027-01-14 23:30",
   "note": "참고 · 리멤버 363134 · 경력 요건 충족(2~10년)·금융권 신규이나 웹·모바일 모의해킹·PoC 색채 · JD에 AI Agentic 자율형 모의해킹 도구 운영·온프렘/클라우드 침투테스트 포함",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/363134"},
  {"company": "Toss", "title": "Forward Deployed Engineer", "group": "fintech",
   "terms": ["연차 요건 없음", "서울", "마감 미표기"],
   "due": "마감 미표기 · 12/28 게시 · 지원자 35명",
   "note": "참고 · 링크드인 4498406662 · AIOC 첫 FDE — AI가 업무 매뉴얼·도메인 지식을 이해해 전화 상담 자동화, 백엔드·데이터 연동 설계·구현·안정화 · FDE 색채",
   "star": "★", "link": "https://www.linkedin.com/jobs/view/4498406662"},
  {"company": "토스(토스뱅크)", "title": "DevOps Engineer", "group": "fintech",
   "terms": ["연차 요건 없음", "서울", "마감 미표기"],
   "due": "마감 미표기 · 12/27 게시 · 25명 미만",
   "note": "★★★ 유지 · 링크드인 4505528540 · 토스뱅크 Server Platform Division DevOps 팀 — Kubernetes+Istio 서비스 클러스터 운영, 빌드/배포 시스템·모니터링·고가용성, 보안/규제 준수, On-prem 경험 우대. 연차 숫자 요건 없음",
   "star": "★★★", "link": "https://www.linkedin.com/jobs/view/4505528540"},
  {"company": "토스(토스뱅크)", "title": "AIOps Platform Engineer", "group": "fintech",
   "terms": ["3년+", "서울", "마감 미표기"],
   "due": "마감 미표기 · 12/27 게시",
   "note": "★★ 유지 · 링크드인 4505531392 · 토스뱅크 Infra 팀 — 인프라 특화 AIOps 플랫폼 설계·구축·운영(탐지→진단→대응 Closed-loop), 데이터 파이프라인/플랫폼/SRE/인프라 엔지니어링 3년+",
   "star": "★★", "link": "https://www.linkedin.com/jobs/view/4505531392"},
  {"company": "카카오픽코마", "title": "DevOps엔지니어", "group": "enterprise",
   "terms": ["3~10년", "판교", "상시"],
   "due": "상시 · 12/24 등재",
   "note": "★★ 유지 · AWS 멀티 계정·네트워크 아키텍처(IDC 연동)·Terraform/Ansible IaC·Python/Shell 자동화·Linux/네트워크·관측",
   "star": "★★", "link": "https://www.wanted.co.kr/wd/404935"},
  {"company": "케이비핀테크", "title": "보안 엔지니어 (AWS IAM 엔드포인트 보안)", "group": "fintech",
   "terms": ["4~8년", "서초", "상시"],
   "due": "상시 · 원티드 404659",
   "note": "★★ 유지 · AWS GuardDuty·Security Hub·Inspector·WAF 운영, 계정 생명주기·SSO·MFA 접근통제, IdP·EDR·DLP·MDM",
   "star": "★★", "link": "https://www.wanted.co.kr/wd/404659"},
  {"company": "비댁스", "title": "Security Engineer (Cloud & Infrastructure)", "group": "fintech",
   "terms": ["2~7년", "강남", "~2027-01-10"],
   "due": "~2027-01-10",
   "note": "★★ 유지 · 12/06 마감분 재공고(원티드 404564) · 정보보안·시스템/네트워크 2년+, Linux, 접근통제·취약점 점검·로그 분석, AWS 보안 설정",
   "star": "★★", "link": "https://www.wanted.co.kr/wd/404564"},
  {"company": "브레이브모바일(숨고)", "title": "Security Engineer", "group": "enterprise",
   "terms": ["3년+", "강남", "~2027-01-08 23:30"],
   "due": "~2027-01-08 23:30",
   "note": "★ 유지 · 3년+ 충족 · MDM/UEM(Kandji·Intune)·ZeroTrust 인증·접근통제·Okta/AD — 사내 IT·엔드포인트 운영 색채 · 리멤버 362865·원티드 404964",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/362865"},
]

urgent = [
  {"company": "채널톡", "title": "Security Engineer (연장)", "terms": ["3~8년", "강남", "충족"], "due": "D-2 (12/31) 23:59", "dueDate": "2026-12-31", "link": "https://career.rememberapp.co.kr/job/posting/349137"},
  {"company": "비즈테크아이", "title": "어플리케이션 아키텍트(클라우드·컨테이너)", "terms": ["3~5년", "서울", "충족"], "due": "D-2 (12/31) 23:00", "dueDate": "2026-12-31", "link": "https://career.rememberapp.co.kr/job/posting/358413"},
  {"company": "비즈테크아이", "title": "서버 인프라 엔지니어(TA/SM)", "terms": ["3~13년", "서울", "충족"], "due": "D-2 (12/31) 23:00", "dueDate": "2026-12-31", "link": "https://career.rememberapp.co.kr/job/posting/358387"},
  {"company": "리더스시스템즈", "title": "NVIDIA Omniverse 인프라 엔지니어 (Kubernetes / Linux)", "terms": ["3년+", "서울", "충족"], "due": "D-2 (12/31) 23:59", "dueDate": "2026-12-31", "link": "https://career.rememberapp.co.kr/job/posting/358161"},
  {"company": "원익에이치앤엑스", "title": "[원익H&X] 정보보안 담당자 (3~7년차)", "terms": ["3~7년", "서울", "충족"], "due": "D-2 (12/31) 23:59", "dueDate": "2026-12-31", "link": "https://career.rememberapp.co.kr/job/posting/358106"},
  {"company": "부드러운돌멩이", "title": "전자금융 정보보안전문가", "terms": ["3~10년", "서울", "충족"], "due": "D-2 (12/31) 23:59", "dueDate": "2026-12-31", "link": "https://career.rememberapp.co.kr/job/posting/323262"},
  {"company": "MCM Korea", "title": "Cybersecurity Specialist (경력 3~5년차)", "terms": ["3~5년", "서울", "충족"], "due": "D-2 (12/31) 23:59", "dueDate": "2026-12-31", "link": "https://career.rememberapp.co.kr/job/posting/350957"},
  {"company": "롯데이노베이트", "title": "[보안] 취약점진단 수행 직무 경력", "terms": ["2~10년", "금천", "충족"], "due": "D-2 (12/31) 23:59", "dueDate": "2026-12-31", "link": "https://career.rememberapp.co.kr/job/posting/360787"},
  {"company": "롯데이노베이트", "title": "[보안직무] 관제,CERT분석", "terms": ["2~10년", "금천", "충족"], "due": "D-2 (12/31) 23:59", "dueDate": "2026-12-31", "link": "https://career.rememberapp.co.kr/job/posting/360790"},
  {"company": "롯데이노베이트", "title": "[보안] SOC 운영 인프라 운영", "terms": ["3~6년", "금천", "충족"], "due": "D-2 (12/31) 23:59", "dueDate": "2026-12-31", "link": "https://career.rememberapp.co.kr/job/posting/360803"},
  {"company": "가비아", "title": "클라우드 엔지니어", "terms": ["2~7년", "서울", "충족"], "due": "D-2 (12/31) 23:59", "dueDate": "2026-12-31", "link": "https://www.wanted.co.kr/wd/403174"},
  {"company": "가비아", "title": "보안 엔지니어 (SOC운영/정보보안)", "terms": ["1~4년", "서울", "충족"], "due": "D-2 (12/31) 23:59", "dueDate": "2026-12-31", "link": "https://www.wanted.co.kr/wd/403175"},
  {"company": "채널톡", "title": "Forward Deployed Engineer", "terms": ["연차 미명시", "강남", "참고"], "due": "D-3 (01/01) 23:59", "dueDate": "2027-01-01", "link": "https://career.rememberapp.co.kr/job/posting/359030"},
]
d['jobScan'] = {"scannedAt": "2026-12-29 10:00", "newCount": 3, "urgentCount": len(urgent), "jobs": jobs, "urgent": urgent}

# events
ev = [e for e in d['events'] if e['id'] not in ('e21', 'e48', 'e65', 'e70', 'e75', 'e81', 'e82')]
note_upd = {
  'e16': "D-2 · 10만 원 남음 · 네이버페이 2만P 조건 · 실부담 6,000원 · 12/31 마감",
  'e17': "D-2 · 기부·카드·의료비 증빙 모으기 · 12/31 마감",
  'e45': "D-2 · 3~6년 SOC운영 인프라(360803) · 2~10년 취약점진단(360787) · 2~10년 관제/CERT(360790) · 금천 · 12/29 published 확인",
  'e46': "D-2 23:30 · 5년+·정보보호/IT 10년 요건 경계 · 12/18 → 12/31 연장 · 12/29 published 확인",
  'e60': "D-2 · 3~8년 충족 · AWS 보안 운영(IAM·VPC)·보안 업무 코드 자동화 · 12/18 → 12/31 23:59 연장 · 12/29 published 확인",
  'e83': "D-2 · 23:00~23:59 · 3~5년~3~13년 모두 요건 충족 · MCM Cybersecurity Specialist(350957) · 원익H&X 정보보안(358106) · 부드러운돌멩이 전자금융 정보보안(323262) · 비즈테크아이 서버 인프라 TA/SM(358387)·앱 아키텍트(358413) · 리더스시스템즈 NVIDIA Omniverse 인프라(358161) · 12/29 published 확인",
  'e84': "D-2 · ~12/31 23:59 · 클라우드 엔지니어 2~7년(403174)·보안 엔지니어 SOC 1~4년(403175) · 원티드 12/15 신규 · 12/29 active 확인",
}
for e in ev:
    if e['id'] in note_upd:
        e['note'] = note_upd[e['id']]
ev.append({"id": "e85", "date": "2027-01-01", "title": "채널톡 Forward Deployed Engineer 마감 (D-3)", "note": "D-3 23:59 · 연차 표기 없음 · 강남 · 12/04 안내분 · AX 과제 발굴·설계·구현, AI 기술 PoC·현장 적용 · 리멤버 359030 · 12/29 published 확인", "tag": "마감"})
ev.append({"id": "e86", "date": "2027-01-10", "title": "교원그룹 정보보안기획 마감 (재공고·NEW)", "note": "23:00 · 4~12년 충족 · 종로 · ISMS/ISMS-P·법규 대응·사전 보안성 검토 · 12/09 360003 종료 후 새 ID 363126 재공고 · 12/29 published 확인", "tag": "마감"})
ev.append({"id": "e87", "date": "2027-01-14", "title": "카카오뱅크 Red Team (모의해킹·취약점분석) 마감", "note": "23:30 · 2~10년 충족 · 성남 분당 · 모의해킹·PoC 색채·JD에 AI Agentic 자율형 모의해킹 도구 · 리멤버 363134 · 참고", "tag": "마감"})
ev.append({"id": "e88", "date": "2027-01-27", "title": "비즈테크아이 클라우드 운영 담당자 마감 (NEW)", "note": "23:59 · 2~10년(클라우드 운영 2년+) 충족 · 마포 · AWS·Azure·GCP 운영·모니터링·자동화·AI 인프라 · 리멤버 363037 · 12/29 published 확인", "tag": "마감"})
ev.sort(key=lambda x: (x['date'], x['id']))
d['events'] = ev

news = [
  {"tag": "날씨", "icon": "❄️", "title": "잠실 맑음 -7~3° — 송파 PM10 30 좋음 · PM2.5 20 보통 · 12/31 눈 예보 62%",
   "body": "오늘(12/29 화) 잠실은 **맑음**, 기온은 **-7~3°**(09:58 현재 -4°)예요. 미세먼지는 **송파구 PM10 30㎍/㎥ 좋음**, **PM2.5 20㎍/㎥ 보통**(09:00)이에요. 어제 내린 눈이 얼어붙은 곳이 있으니 출근길 미끄럼 조심하세요. 모레 **12/31(목)엔 눈 예보(62%)**가 있어요.",
   "foot": "Apple Weather · AirKorea(송파구) · 잠실 12/29 09:58"},
  {"tag": "이직", "icon": "🟢", "title": "화요일 신규 요건 충족 3건 — 교원 정보보안기획(재공고)·비즈테크아이 클라우드 운영·신성통상 클라우드 운영(재게시)",
   "body": "**교원그룹 정보보안기획**(리멤버 363126 · 4~12년 · ~2027-01-10 23:00 · 종로) ★★ — 12/09 360003 종료 후 재공고, 정보보호 법·규제 대응·ISMS/ISMS-P, AI 보안 위협 대응. **비즈테크아이 클라우드 운영 담당자**(363037 · 2~10년 · ~2027-01-27 23:59 · 마포) ★★ — AWS·Azure·GCP 인프라 운영·모니터링·네트워크·자동화·AI 인프라. **신성통상(굿웨어몰) 클라우드 운영 엔지니어**(360243 · 2~7년 · 상시 · 강동) ★ — 12/20 closed 후 12/28 재게시, EC2·ECS·RDS·VPC·IAM·CloudTrail·GuardDuty·Terraform·GitLab CI/CD. 참고: **카카오뱅크 Red Team**(363134 · 2~10년 · ~01-14, 모의해킹 색채·AI Agentic 점검 도구) · **Toss Forward Deployed Engineer**(링크드인 4498406662 · 연차 요건 없음) · **카카오모빌리티 MLOps**(363072 · 3년+) · **SK AX 보안 솔루션 온보딩 컨설턴트**. 리멤버 갱신 376·원티드 신규 185·링크드인 신규 22 중 타깃은 이 3건.",
   "foot": "12/29 10:00 스캔 · 리멤버 376 / 원티드 185 / 링크드인 22"},
  {"tag": "마감", "icon": "⏰", "title": "12/31(D-2) 요건 충족 12건 — 채널톡·비즈테크아이 2건·리더스시스템즈·원익H&X·부드러운돌멩이·MCM·롯데이노베이트 3건·가비아 2건",
   "body": "어제(12/28) D-0 6건은 **전부 종료 확인**(롯데백화점·신한은행·LG유플러스·현대오토에버 2건·KB증권; 신한은행은 원문 「접수 마감된 포지션입니다」) + 한화비전·코웨이 357501 closed. **오늘(12/29) D-0 타깃 없음**(한화생명 Backend 1건 비타깃), **12/30** 라이나생명 22건 비타깃. **12/31(목) D-2 요건 충족 12건**: 채널톡 Security Engineer(3~8년)·비즈테크아이 앱 아키텍트(3~5년)·서버 인프라 TA/SM(3~13년)·리더스시스템즈 Omniverse 인프라(3년+)·원익H&X 정보보안(3~7년)·부드러운돌멩이 전자금융 정보보안(3~10년)·MCM Cybersecurity(3~5년)·롯데이노베이트 취약점진단·관제CERT·SOC 인프라 3건·가비아 클라우드/SOC 2건. **01/01(D-3)** 채널톡 Forward Deployed Engineer(359030 · 연차 미명시). 감시 공고 조건 변경 없음.",
   "foot": "12/29 09:50~09:58 원문 확인 · 리멤버·원티드·브라우저"},
  {"tag": "일정", "icon": "✈️", "title": "제주 진에어 LJ6410 취소 확인 리마인드 — 12/28 18:50 출발 시각 지남 · 12/31 고향사랑기부 D-2",
   "body": "어제 18:50 제주발 진에어 LJ6410 출발 시각이 지났어요. **5단계 취소·환불(제주항공·렌터카·숙소·진에어·식당) 중 완료가 확인된 건이 아직 없으니**, 진에어 취소·환불이 잘 마무리됐는지 알려 주시면 기록 정리해 둘게요. **고향사랑기부 남은 10만 원도 12/31(목) 마감(D-2)** — 올해 세액공제 받으려면 이번 주 안에 넣어야 해요.",
   "foot": "2026-12-29 기준 · 비서실 일정"},
]
d['news'] = news

json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print('updated', d['updatedLabel'], 'jobs', len(jobs), 'urgent', len(urgent), 'events', len(ev), 'news', len(news))
