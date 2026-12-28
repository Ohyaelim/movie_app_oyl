import json, copy

p = 'office/data.json'
d = json.load(open(p))

d['updated'] = '2026-12-28T10:00:00+09:00'
d['updatedLabel'] = '12.28 10:00'

jobs = [
  {"company": "토스(토스뱅크)", "title": "DevOps Engineer", "group": "fintech",
   "terms": ["연차 요건 없음", "서울", "마감 미표기"],
   "due": "마감 미표기 · 12/27 게시 · 25명 미만",
   "note": "★★★ 신규 · 링크드인 4505528540 · 토스뱅크 Server Platform Division DevOps 팀 — Kubernetes+Istio 서비스 클러스터 운영, 빌드/배포 시스템·모니터링·고가용성, 보안/규제 준수, On-prem 경험 우대. 연차 숫자 요건 없음",
   "star": "★★★", "link": "https://www.linkedin.com/jobs/view/4505528540"},
  {"company": "토스(토스뱅크)", "title": "AIOps Platform Engineer", "group": "fintech",
   "terms": ["3년+", "서울", "마감 미표기"],
   "due": "마감 미표기 · 12/27 게시",
   "note": "★★ 신규 · 링크드인 4505531392 · 토스뱅크 Infra 팀 — 인프라 특화 AIOps 플랫폼 설계·구축·운영(탐지→진단→대응 Closed-loop), 데이터 파이프라인/플랫폼/SRE/인프라 엔지니어링 3년+",
   "star": "★★", "link": "https://www.linkedin.com/jobs/view/4505531392"},
  {"company": "현대오토에버", "title": "[Tech] Service Security Engineer – 글로벌 보안 취약점 진단 관리", "group": "enterprise",
   "terms": ["4~12년(본문 3년+)", "강남", "~12/28 23:30"],
   "due": "~2026-12-28 23:30 (오늘)",
   "note": "★★ 신규 포착 · 리멤버 358693 · 애플리케이션 소스코드·오픈소스 취약점 진단, SAST/SCA 운영, 오탐 판단·우선순위, 영어 커뮤니케이션 요건",
   "star": "★★", "link": "https://career.rememberapp.co.kr/job/posting/358693"},
  {"company": "리더스시스템즈", "title": "NVIDIA Omniverse 인프라 엔지니어 (Kubernetes / Linux)", "group": "enterprise",
   "terms": ["3년+", "서울", "~12/31 23:59"],
   "due": "~2026-12-31 23:59",
   "note": "★ 신규 포착 · 리멤버 358161 · Ubuntu/RHEL·Docker·Kubernetes 클러스터 구성·워크로드 관리, TCP/IP·LB·Shell 로그 추적",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/358161"},
  {"company": "비즈테크아이", "title": "어플리케이션 아키텍트(클라우드·컨테이너)", "group": "enterprise",
   "terms": ["3~5년", "서울", "~12/31 23:00"],
   "due": "~2026-12-31 23:00",
   "note": "★ 신규 포착 · 리멤버 358413 · 퍼블릭 클라우드(AWS/GCP/Azure) 프로젝트·운영, Docker/Kubernetes 구축·운영",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/358413"},
  {"company": "비즈테크아이", "title": "서버 인프라 엔지니어(TA/SM)", "group": "enterprise",
   "terms": ["3~13년", "서울", "~12/31 23:00"],
   "due": "~2026-12-31 23:00",
   "note": "★ 신규 포착 · 리멤버 358387 · 관련 업무 3년 이상 · 서버 인프라 TA/SM",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/358387"},
  {"company": "원익에이치앤엑스", "title": "[원익H&X] 정보보안 담당자 (3~7년차)", "group": "enterprise",
   "terms": ["3~7년", "서울", "~12/31 23:59"],
   "due": "~2026-12-31 23:59",
   "note": "★ 신규 포착 · 리멤버 358106 · DLP·NAC·계정/접근통제·백신 구축·운영, SIEM 로그 분석, ISMS·ISMS-P 대응",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/358106"},
  {"company": "부드러운돌멩이", "title": "전자금융 정보보안전문가", "group": "fintech",
   "terms": ["3~10년", "서울", "~12/31 23:59"],
   "due": "~2026-12-31 23:59",
   "note": "★ 신규 포착 · 리멤버 323262 · 정보보호 정책·관리체계 수립, 규제 대응, 방화벽·IPS·VPN·망분리 운영",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/323262"},
  {"company": "MCM Korea", "title": "Cybersecurity Specialist (경력 3~5년차)", "group": "enterprise",
   "terms": ["3~5년", "서울", "~12/31 23:59"],
   "due": "~2026-12-31 23:59",
   "note": "★ 신규 포착 · 리멤버 350957 · 사고 대응·취약점 관리·SIEM·EDR/XDR·MS 보안, KnowBe4 우대 · 영어 (연차 요건 충족, 사내 보안 운영 색채)",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/350957"},
  {"company": "카카오픽코마", "title": "DevOps엔지니어", "group": "enterprise",
   "terms": ["3~10년", "판교", "상시"],
   "due": "상시 · 12/24 등재",
   "note": "★★ 신규 · AWS 멀티 계정·네트워크 아키텍처(IDC 연동)·Terraform/Ansible IaC·Python/Shell 자동화·Linux/네트워크·관측",
   "star": "★★", "link": "https://www.wanted.co.kr/wd/404935"},
  {"company": "브레이브모바일(숨고)", "title": "Security Engineer", "group": "enterprise",
   "terms": ["3년+", "강남", "~2027-01-08 23:30"],
   "due": "~2027-01-08 23:30",
   "note": "★ 신규 · 3년+ 충족 · MDM/UEM(Kandji·Intune)·ZeroTrust 인증·접근통제·Okta/AD — 사내 IT·엔드포인트 운영 색채 · 리멤버 362865·원티드 404964",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/362865"},
  {"company": "케이비핀테크", "title": "보안 엔지니어 (AWS IAM 엔드포인트 보안)", "group": "fintech",
   "terms": ["4~8년", "서초", "상시"],
   "due": "상시 · 원티드 404659",
   "note": "★★ · AWS GuardDuty·Security Hub·Inspector·WAF 운영, 계정 생명주기·SSO·MFA 접근통제, IdP·EDR·DLP·MDM",
   "star": "★★", "link": "https://www.wanted.co.kr/wd/404659"},
  {"company": "비댁스", "title": "Security Engineer (Cloud & Infrastructure)", "group": "fintech",
   "terms": ["2~7년", "강남", "~2027-01-10"],
   "due": "~2027-01-10",
   "note": "★★ · 12/06 마감분 재공고(원티드 404564) · 정보보안·시스템/네트워크 2년+, Linux, 접근통제·취약점 점검·로그 분석, AWS 보안 설정",
   "star": "★★", "link": "https://www.wanted.co.kr/wd/404564"},
]
urgent = [
  {"company": "롯데백화점", "title": "정보보호 담당자", "terms": ["2~7년", "중구", "충족"], "due": "D-0 (12/28) 17:00", "dueDate": "2026-12-28", "link": "https://career.rememberapp.co.kr/job/posting/362507"},
  {"company": "신한은행", "title": "AI 보안(AX Security) 경력직", "terms": ["3년+", "중구", "충족"], "due": "D-0 (12/28) 22:00", "dueDate": "2026-12-28", "link": "https://shinhandigital.recruiter.co.kr/career/jobs/137336"},
  {"company": "LG유플러스", "title": "[정보보안센터] 보안사업지원TF 리더", "terms": ["4년+", "강서", "경계"], "due": "D-0 (12/28) 23:00", "dueDate": "2026-12-28", "link": "https://career.rememberapp.co.kr/job/posting/361615"},
  {"company": "현대오토에버", "title": "[Tech] Service Security Engineer – 글로벌 보안 취약점 진단 관리", "terms": ["4~12년", "강남", "충족"], "due": "D-0 (12/28) 23:30", "dueDate": "2026-12-28", "link": "https://career.rememberapp.co.kr/job/posting/358693"},
  {"company": "현대오토에버", "title": "[Tech] Infra Security Engineer - 퍼블릭클라우드 보안 Technical Architect", "terms": ["3~10년", "강남", "충족"], "due": "D-0 (12/28) 23:59", "dueDate": "2026-12-28", "link": "https://career.rememberapp.co.kr/job/posting/354883"},
  {"company": "KB증권", "title": "상시 취약점 진단 분야 경력직(연봉계약직)", "terms": ["3~10년", "영등포", "충족"], "due": "D-0 (12/28) 23:59", "dueDate": "2026-12-28", "link": "https://career.rememberapp.co.kr/job/posting/361849"},
  {"company": "채널톡", "title": "Security Engineer (연장)", "terms": ["3~8년", "강남", "충족"], "due": "D-3 (12/31) 23:59", "dueDate": "2026-12-31", "link": "https://career.rememberapp.co.kr/job/posting/349137"},
]
d['jobScan'] = {"scannedAt": "2026-12-28 10:00", "newCount": 10, "urgentCount": len(urgent), "jobs": jobs, "urgent": urgent}

# events
ev = [e for e in d['events'] if e['id'] not in ('e38', 'e80')]
note_upd = {
  'e21': "D-0 23:59 · 3~10년 충족 · 강남 · 비즈니스 영어 요건 명시 · 리멤버 published 12/28 확인",
  'e48': "D-0 22:00 · 6개 분야 중복지원 불가 · **AI 보안(AX Security) 요건 3년 이상 = 충족** / 보안 인프라 아키텍트 5년 이상 경계 · 12/26 브라우저 원문 확인(지원하기 활성·마감 12/28 22:00) 유지 · 오늘 원문 재확인은 못 함",
  'e65': "D-0 23:59 · 본문 3~10년 충족 · 영등포 · 연봉계약직 · 모의해킹·취약점 진단 보안점검 트랙 · 리멤버 published 12/28 확인",
  'e70': "D-0 23:00 · 관련직무 4년+(충족)이나 조직 운영(리더) 경험 요건 — 경계 · 강서 · 리멤버 published 12/28 확인",
  'e75': "D-0 17:00 · 2~7년 충족 · AWS IAM·VPC 보안·GuardDuty·Security Hub·WAF 정면 · 중구 · 리멤버 362507 · 12/28 published 확인",
  'e81': "오늘(12/28) 가족 아쿠아필드 하남 방문 계획 · 12/26(토) 방어회+아쿠아필드 다녀옴(임직원 30% 할인) · 오늘 잠실 눈 그침·오전 8시 이후 맑음 -3~2°",
}
for e in ev:
    if e['id'] in note_upd:
        e['note'] = note_upd[e['id']]
ev.append({"id": "e82", "date": "2026-12-28", "title": "현대오토에버 Service Security Engineer – 글로벌 보안 취약점 진단 관리 마감 (NEW)", "note": "D-0 23:30 · 4~12년(본문 3년+) 충족 · 강남 · 소스코드·오픈소스 취약점 진단(SAST/SCA)·영어 · 리멤버 358693 · 12/28 published 확인", "tag": "마감"})
ev.append({"id": "e83", "date": "2026-12-31", "title": "12/31 신규 타깃 6건 마감 — MCM·원익H&X·부드러운돌멩이·비즈테크아이 2건·리더스시스템즈", "note": "23:00~23:59 · 3~5년~3~13년 모두 요건 충족 · MCM Cybersecurity Specialist(350957) · 원익H&X 정보보안(358106) · 부드러운돌멩이 전자금융 정보보안(323262) · 비즈테크아이 서버 인프라 TA/SM(358387)·앱 아키텍트(358413) · 리더스시스템즈 NVIDIA Omniverse 인프라(358161)", "tag": "마감"})
ev.append({"id": "e84", "date": "2026-12-31", "title": "가비아 클라우드 엔지니어·보안 엔지니어 SOC 마감", "note": "~12/31 23:59 · 클라우드 엔지니어 2~7년(403174)·보안 엔지니어 SOC 1~4년(403175) · 원티드 12/15 신규 · 요건 충족", "tag": "마감"})
ev.sort(key=lambda x: (x['date'], x['id']))
d['events'] = ev

news = [
  {"tag": "날씨", "icon": "❄️", "title": "잠실 눈 그침 · 오전 8시 이후 맑음 -3~2° — 송파 PM10 30 좋음 · PM2.5 16 보통",
   "body": "오늘 잠실은 **눈이 그치고 오전 8시 이후 맑음**, 기온은 **-3~2°**예요. 미세먼지는 **송파구 PM10 30㎍/㎥ 좋음**, **PM2.5 16㎍/㎥ 보통**(09:00)이에요. 밤사이 쌓인 눈이 얼어붙은 곳이 있으니 이동 시 미끄럼에 주의하세요.",
   "foot": "Apple Weather · AirKorea(송파구) · 잠실 12/28 09:00"},
  {"tag": "이직", "icon": "🟢", "title": "월요일 신규 요건 충족 10건 — 토스뱅크 DevOps·AIOps, 현대오토에버 앱 취약점 진단(오늘), 12/31 신규 6건",
   "body": "**토스(토스뱅크) DevOps Engineer**(링크드인 4505528540 · 연차 숫자 요건 없음 · K8s+Istio·빌드/배포·모니터링·On-prem 우대) ★★★, **토스뱅크 AIOps Platform Engineer**(4505531392 · 3년+) ★★, 토스뱅크 Security Analyst(4505535189 · 연차 미명시) 참고. 리멤버에서 오늘 첫 포착: **현대오토에버 Service Security Engineer – 글로벌 보안 취약점 진단 관리**(358693 · 4~12년 · D-0 23:30) ★★, D-3(12/31) **리더스시스템즈 NVIDIA Omniverse 인프라**(358161)·**비즈테크아이 앱 아키텍트**(358413)·**서버 인프라 TA/SM**(358387)·**원익H&X 정보보안**(358106)·**부드러운돌멩이 전자금융 정보보안**(323262)·**MCM Cybersecurity Specialist**(350957). 리멤버 갱신 139건 중 타깃 3건은 전부 제외·중복, 원티드 신규 24건 타깃 0, 링크드인 신규 18건(토스·NHN Cloud·SAP 등).",
   "foot": "12/28 10:00 스캔 · 리멤버 139 / 원티드 24 / 링크드인 18"},
  {"tag": "마감", "icon": "⏰", "title": "오늘(D-0) 6건 마감 — 롯데백화점 17:00 · 신한은행 22:00 · LG유플러스 23:00 · 현대오토에버 2건 · KB증권 23:59 (전부 접수 중)",
   "body": "어제 마감 **코웨이 클라우드 보안(360519)은 closed 종료 확인**. **오늘(D-0)**: **롯데백화점 정보보호**(2~7년·17:00)·**신한은행 AI 보안**(3년+·22:00)·**LG유플러스 보안사업지원TF 리더**(4년+·리더 경험 요건 경계·23:00)·**현대오토에버 Service Security Engineer**(358693·4~12년·23:30)·**현대오토에버 퍼블릭클라우드 보안 TA**(3~10년·23:59)·**KB증권 취약점 진단**(3~10년·23:59). **12/29 신규 진입 없음**, **12/30** 라이나생명 Full-Stack 1건(개발 비타깃), **12/31** 신규 타깃 6건 포함. 감시 공고 조건 변경 없음.",
   "foot": "12/28 09:55~09:57 원문 확인 · 리멤버·원티드"},
  {"tag": "일정", "icon": "🏠", "title": "오늘 12/28 아쿠아필드 하남(가족) — 진에어 LJ6410 취소 확인 리마인드",
   "body": "**오늘(12/28 월)은 가족과 아쿠아필드 하남** 일정이에요(12/26 토요일에도 방어회+아쿠아필드 다녀옴, 임직원 30% 할인). 오늘 잠실은 오전 8시 이후 맑음·**-3~2°**, 밤사이 쌓인 눈에 미끄럼 주의하세요. **진에어 LJ6410(제주 여행 취소 건) 취소·환불 확인 아직 필요**하니 잊지 마세요.",
   "foot": "2026-12-28 기준 · 비서실 일정"},
]
d['news'] = news

json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print('updated', d['updatedLabel'], 'jobs', len(jobs), 'urgent', len(urgent), 'events', len(ev), 'news', len(news))
