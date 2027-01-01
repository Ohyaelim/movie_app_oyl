import json, re

p = 'office/data.json'
d = json.load(open(p))

d['updated'] = '2027-01-01T10:00:00+09:00'
d['updatedLabel'] = '01.01 10:00'

jobs = [
  {"company": "아정네트웍스(아정당)", "title": "[아정당] 보안시스템 운영 담당자 (서울)", "group": "enterprise",
   "terms": ["3~7년", "강남", "상시"],
   "due": "상시 · 원티드 405758",
   "note": "★ 신규 · 12/31 등재 — 정보보안 실무 3~7년, EDR·DLP·NAC 중 하나 이상 구축·운영, Windows·macOS 단말 에이전트 트러블슈팅, 보안시스템 운영·정책 관리",
   "star": "★", "link": "https://www.wanted.co.kr/wd/405758"},
  {"company": "지신", "title": "[ML Application] MLOps Engineer", "group": "enterprise",
   "terms": ["3~10년", "강남", "~2027-01-04 23:59"],
   "due": "~2027-01-04 23:59",
   "note": "★ D-3 신규 포착 · 리멤버 359913 · MLOps·DevOps·백엔드 3년+ 또는 준하는 역량, Docker 배포·Kubernetes 이해, Python, ML 학습·서빙 이해, 장애 RCA, CI/CD 파이프라인 — 고객사 온프렘·에어갭 제조 현장",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/359913"},
  {"company": "에너자이", "title": "ML Platform(Infra) Engineer", "group": "enterprise",
   "terms": ["3~10년", "강남", "~2027-01-03 23:59"],
   "due": "~2027-01-03 23:59",
   "note": "★ 경계 D-2 · 리멤버 359869 · 서버·인프라 3년+, Docker/K8s, 모니터링, Python·Shell 자동화, Linux — 단 GPU 서버 구축·운영(NVIDIA 드라이버·CUDA) 필수 요건",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/359869"},
  {"company": "롯데이노베이트", "title": "[바이오로직스IS팀] 보안솔루션 운영", "group": "enterprise",
   "terms": ["4~6년", "인천 연수구", "~2027-01-04 23:59"],
   "due": "~2027-01-04 23:59",
   "note": "★ 참고 D-3 · 리멤버 362283 · 엔드포인트·서버보안 솔루션 운영, 보안점검·모니터링, 보안 진단·감사 대응, 보안솔루션 설계·구축 — 온프렘 바이오 제조 IS",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/362283"},
  {"company": "롯데이노베이트", "title": "[바이오로직스IS팀] 인프라 운영", "group": "enterprise",
   "terms": ["3~6년", "인천 연수구", "~2027-01-04 23:59"],
   "due": "~2027-01-04 23:59",
   "note": "★ 참고 D-3 · 리멤버 362281 · 온프렘·클라우드 서버 구성안 설계, DB·미들웨어·서버 운영, 백업·DR, SAP 인프라 아키텍처 이해 우대",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/362281"},
  {"company": "아정네트웍스(아정당)", "title": "[아정당] 클라우드 보안 담당자 (서울)", "group": "enterprise",
   "terms": ["7~10년(본문 5년+)", "강남", "상시"],
   "due": "상시 · 원티드 405764",
   "note": "★ 경계 · AWS IAM·네트워크·로깅·암호화 설계·운영, WAF·CloudTrail·GuardDuty·Security Hub 탐지·분석, 클라우드 보안 정책·모니터링 — 5년 요건 3개월 부족, JD는 정면 일치",
   "star": "★", "link": "https://www.wanted.co.kr/wd/405764"},
  {"company": "아정네트웍스(아정당)", "title": "[아정당] 네트워크 보안 담당자 (서울)", "group": "enterprise",
   "terms": ["7~10년(본문 5년+)", "강남", "상시"],
   "due": "상시 · 원티드 405762",
   "note": "★ 경계 · L2/L3 스위칭·라우팅(VLAN·STP·OSPF·BGP), 방화벽 정책·IPsec/SSL VPN, 거점 네트워크 운영",
   "star": "★", "link": "https://www.wanted.co.kr/wd/405762"},
  {"company": "아로아랩스", "title": "AI 국제 물류 스타트업 Forward Deployed Engineer (FDE)", "group": "enterprise",
   "terms": ["2~7년", "종로", "~2027-03-31"],
   "due": "~2027-03-31",
   "note": "★ 경계 · 원티드 405725 · 웹 FE+BE 개발 경험 필수, AI 도구 활용 개발 → 개발 색채 경계",
   "star": "★", "link": "https://www.wanted.co.kr/wd/405725"},
  {"company": "토스증권", "title": "Network Security Engineer (5년 미만)", "group": "fintech",
   "terms": ["5년 미만", "서울", "접수중"],
   "due": "1일 전 게시 · 지원자 62명",
   "note": "★ 경계 · 링크드인 4429347080(12/31 429 이월분 상세 확보) · 온프렘·클라우드 네트워크 보안, VPC 설계·인라인 트래픽 검사·세그멘테이션, Fortinet 방화벽·VPN·DDoS·NPB 운영, API·Python·Terraform·Ansible 자동화, AI/GPU 워크로드 트래픽 통제 — 네트워크 보안 장비 운영 경험 관건",
   "star": "★", "link": "https://www.linkedin.com/jobs/view/4429347080"},
  {"company": "채널톡", "title": "Security Engineer (재공고)", "group": "enterprise",
   "terms": ["3~8년", "강남", "~2027-01-28 23:59"],
   "due": "~2027-01-28 23:59",
   "note": "★★ 유지 · 리멤버 363658 · 12/30 349137 closed 후 새 ID 재공고 — AWS 보안(IAM·VPC·보안그룹)·GuardDuty·Security Hub·Config·WAF, Terraform IaC 보안 정책 코드화, 보안 점검·증적 자동화·CI/CD SAST/DAST/SCA, 사고 대응·탐지 룰, ISMS-P·ISO 27001 대응 · 01/01 published 확인",
   "star": "★★", "link": "https://career.rememberapp.co.kr/job/posting/363658"},
  {"company": "노타(Nota)", "title": "[Tech Ops] Security Engineer", "group": "enterprise",
   "terms": ["4년+", "강남 파르나스타워", "상시"],
   "due": "상시 · 원티드 405582",
   "note": "★★ 유지 · 리멤버 363667 · 원티드 405582 · Secure SDLC(SAST·DAST·SCA/SBOM·Secret/Container Scanning), Production Access Control·Logging·Egress·Hardening, Zero Trust(MDM·SASE)·DLP, AI 제품(Agent)·LLM Threat Modeling·Security Review·Prompt Injection 차단, AI 활용 Security Automation · 01/01 published 확인",
   "star": "★★", "link": "https://career.rememberapp.co.kr/job/posting/363667"},
  {"company": "피아스페이스", "title": "기술 보안 엔지니어 (실무자급)", "group": "enterprise",
   "terms": ["3~7년", "서초 서울AI허브", "상시"],
   "due": "상시 · 원티드 405533",
   "note": "★★ 유지 · AI 영상분석(VLM) 스타트업 — AI 인프라·네트워크 분리·Endpoint 보안, VPN·Firewall·IAM·Endpoint Security 운영·자동화(Python/Go/Shell), 로그·모니터링, 고객사 보안 점검·감사 대응 · 01/01 active 확인",
   "star": "★★", "link": "https://www.wanted.co.kr/wd/405533"},
  {"company": "42dot", "title": "AI Infrastructure Engineer", "group": "enterprise",
   "terms": ["연차 미명시", "성남", "게시 12/30"],
   "due": "게시 12/30 · 지원자 25명 미만",
   "note": "★★ 유지 · 링크드인 4507527685 · Kubernetes+Slurm으로 수천 GPU 클러스터 운영, 장애 모니터링·진단, Python/Shell 자동화, GPU Quota·분산 학습 환경 설계 — Linux·Docker/K8s·네트워크·Python 정면 일치",
   "star": "★★", "link": "https://www.linkedin.com/jobs/view/4507527685"},
  {"company": "플리토", "title": "정보보안 정책 담당자 (3년 이상)", "group": "enterprise",
   "terms": ["3년+", "강남", "~2027-01-10 23:59"],
   "due": "~2027-01-10 23:59",
   "note": "★ 유지 · 리멤버 363807 · 원티드 405699 · 개인정보보호법·정보통신망법·AI기본법 정책, ISMS·ISMS-P·ISO 27001·SOC 2 인증 대응, 감사·실사 · 01/01 published 확인",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/363807"},
  {"company": "신성통상(굿웨어몰)", "title": "정보보안팀 개인정보 담당자", "group": "enterprise",
   "terms": ["2년+", "강동", "상시"],
   "due": "상시 · 리멤버 363783",
   "note": "★ 유지 · 개인정보 관리체계 운영·점검·진단, 내부관리계획·처리방침·수탁사 점검, ISMS-P 인증심사 대응 · 01/01 published 확인",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/363783"},
  {"company": "교원그룹", "title": "정보보안기획 (재공고)", "group": "enterprise",
   "terms": ["4~12년", "종로", "~2027-01-10 23:00"],
   "due": "~2027-01-10 23:00",
   "note": "★★ 유지 · 리멤버 363126 · 정보보호 법·규제 대응, 보안 이슈 모니터링, 사전 보안성 검토, ISMS/ISMS-P 관리·운영 · 01/01 published 확인",
   "star": "★★", "link": "https://career.rememberapp.co.kr/job/posting/363126"},
  {"company": "비즈테크아이", "title": "클라우드 운영 담당자(경력)", "group": "enterprise",
   "terms": ["2~10년", "마포", "~2027-01-27 23:59"],
   "due": "~2027-01-27 23:59",
   "note": "★★ 유지 · 리멤버 363037 · 퍼블릭 클라우드(AWS·Azure·GCP) 인프라 운영·모니터링·VM 유지보수·네트워크 모니터링·운영 개선·자동화, AI 인프라 운영 · 01/01 published 확인",
   "star": "★★", "link": "https://career.rememberapp.co.kr/job/posting/363037"},
  {"company": "원익에이치앤엑스", "title": "[원익H&X] 정보보안 담당자 (3~7년차)", "group": "enterprise",
   "terms": ["3~7년", "강남", "~2027-01-31 23:59"],
   "due": "~2027-01-31 23:59 (연장)",
   "note": "★ 유지 · 리멤버 358106 · 마감 12/31 → 01/31 연장 · DLP·NAC·계정/접근통제·백신 운영·정책 고도화, SIEM 로그 분석·탐지·대응, ISMS-P 인증 대응",
   "star": "★", "link": "https://career.rememberapp.co.kr/job/posting/358106"},
  {"company": "노타(Nota)", "title": "[Technical Operations] Infrastructure Platform Engineer", "group": "enterprise",
   "terms": ["4년+", "강남 파르나스타워", "상시"],
   "due": "상시 · 리멤버 363505 · 원티드 405465",
   "note": "★★ 유지 · Kubernetes 기반 Platform 설계·구축·운영, Ansible·Terraform IaC와 CI/CD 자동화, Python/Go 인프라 툴 개발, Linux·Network·Storage 트러블슈팅 · On-call·국내외 출장 필수 · 01/01 published 확인",
   "star": "★★", "link": "https://career.rememberapp.co.kr/job/posting/363505"},
  {"company": "CJ올리브영", "title": "AI/SaaS 보안 및 접근권한 담당자", "group": "enterprise",
   "terms": ["3년+", "용산", "상시"],
   "due": "상시 · 원티드 405373",
   "note": "★★ 유지 · 생성형 AI·SaaS 보안성 검토와 사용 기준 수립, 계정·접근권한(SSO·MFA·OAuth) 관리, 이상징후 모니터링과 대응, 로그 분석 · 01/01 active 확인",
   "star": "★★", "link": "https://www.wanted.co.kr/wd/405373"},
  {"company": "토스(토스뱅크)", "title": "DevOps Engineer", "group": "fintech",
   "terms": ["연차 요건 없음", "서울", "마감 미표기"],
   "due": "마감 미표기 · 12/27 게시 · 25명 미만",
   "note": "★★★ 유지 · 링크드인 4505528540 · 토스뱅크 Server Platform Division DevOps 팀 — Kubernetes+Istio 서비스 클러스터 운영, 빌드/배포 시스템·모니터링·고가용성, 보안/규제 준수, On-prem 경험 우대",
   "star": "★★★", "link": "https://www.linkedin.com/jobs/view/4505528540"},
  {"company": "라포랩스", "title": "DevOps Engineer", "group": "enterprise",
   "terms": ["6~12년", "강남", "상시"],
   "due": "상시 · 원티드 405669",
   "note": "★ 경계 유지 · 리멤버 363782 · 원티드 405669 · 6년+ 1년 3개월 부족 — AWS·EKS/GKE·Istio, Terraform·ArgoCD GitOps, Karpenter, FinOps, Victoria·Grafana, Ray Serve·K8s Operator, 인프라 보안 오너십 · JD 정면 일치",
   "star": "★", "link": "https://www.wanted.co.kr/wd/405669"},
]

urgent = [
  {"company": "오케이포스", "title": "인프라운영팀 보안 및 IT기획 담당자", "terms": ["3~8년", "강남", "충족"], "due": "D-2 (01/03) 23:59", "dueDate": "2027-01-03", "link": "https://career.rememberapp.co.kr/job/posting/361467"},
  {"company": "수퍼게이트", "title": "클라우드 플랫폼 엔지니어 (재공고)", "terms": ["3년+", "강남", "충족"], "due": "D-2 (01/03) 23:59", "dueDate": "2027-01-03", "link": "https://www.wanted.co.kr/wd/404730"},
  {"company": "지신", "title": "[ML Application] MLOps Engineer", "terms": ["3~10년", "강남", "충족"], "due": "D-3 (01/04) 23:59", "dueDate": "2027-01-04", "link": "https://career.rememberapp.co.kr/job/posting/359913"},
  {"company": "에너자이", "title": "ML Platform(Infra) Engineer", "terms": ["3~10년", "강남", "경계"], "due": "D-2 (01/03) 23:59", "dueDate": "2027-01-03", "link": "https://career.rememberapp.co.kr/job/posting/359869"},
  {"company": "인포그랩", "title": "DevOps 엔지니어 (금융권 CI/CD 플랫폼, 계약직)", "terms": ["3년+", "성남 분당", "참고"], "due": "D-2 (01/03) 23:59", "dueDate": "2027-01-03", "link": "https://career.rememberapp.co.kr/job/posting/359565"},
  {"company": "삼양데이타시스템", "title": "삼양그룹 보안 시스템 운영 (계약직)", "terms": ["3~7년", "종로", "참고"], "due": "D-2 (01/03) 23:59", "dueDate": "2027-01-03", "link": "https://career.rememberapp.co.kr/job/posting/358439"},
  {"company": "롯데이노베이트", "title": "[바이오로직스IS팀] 보안솔루션 운영", "terms": ["4~6년", "인천 연수구", "참고"], "due": "D-3 (01/04) 23:59", "dueDate": "2027-01-04", "link": "https://career.rememberapp.co.kr/job/posting/362283"},
  {"company": "롯데이노베이트", "title": "[바이오로직스IS팀] 인프라 운영", "terms": ["3~6년", "인천 연수구", "참고"], "due": "D-3 (01/04) 23:59", "dueDate": "2027-01-04", "link": "https://career.rememberapp.co.kr/job/posting/362281"},
  {"company": "LG유플러스", "title": "[정보보안센터] 침해사고 예방 및 대응", "terms": ["5년+", "강서 마곡", "경계"], "due": "D-3 (01/04) 23:00", "dueDate": "2027-01-04", "link": "https://career.rememberapp.co.kr/job/posting/311172"},
  {"company": "D&O", "title": "[LG그룹 D&O] 본사 개인정보보호 담당 경력사원", "terms": ["5년+(본문 2년+)", "강서", "경계"], "due": "D-3 (01/04) 23:59", "dueDate": "2027-01-04", "link": "https://career.rememberapp.co.kr/job/posting/362425"},
  {"company": "서브원", "title": "전사 Network 매니저", "terms": ["5~12년", "종로", "경계"], "due": "D-3 (01/04) 23:59", "dueDate": "2027-01-04", "link": "https://career.rememberapp.co.kr/job/posting/359093"},
]
d['jobScan'] = {"scannedAt": "2027-01-01 10:00", "newCount": 1, "urgentCount": len(urgent), "jobs": jobs, "urgent": urgent}

ev = d['events']
# 12/31 종료분 제거
drop = {'e16', 'e17', 'e45', 'e83', 'e84'}
ev = [e for e in ev if e['id'] not in drop]
byid = {e['id']: e for e in ev}

def setnote(i, note):
    if i in byid:
        byid[i]['note'] = note

# D-day 자동 갱신 (2027-01-01 기준) + 확인일 갱신
import datetime
base = datetime.date(2027, 1, 1)
for e in ev:
    if e['date'] >= '2027-01-01':
        dday = (datetime.date.fromisoformat(e['date']) - base).days
        e['note'] = re.sub(r'^D-\d+', f'D-{dday}', e['note'])
    e['note'] = e['note'].replace('12/31 published 확인', '01/01 published 확인').replace('12/31 active 확인', '01/01 active 확인')

setnote('e58', "D-2 23:59 · 3~8년 충족 · 강남 · 12/13 400840 재공고 · 인프라운영팀 보안 및 IT기획 · 01/01 published 확인")
setnote('e61', "D-2 23:59 · 판교 · 서류발표 01-08 · 25명 미만 · Kubernetes(3년+ 충족) · 관찰가능성(5년+ 경계) · 공용 플랫폼(3년+, Kafka·Redis 필수 경계)")
setnote('e73', "D-2 23:59 · 3년+ 충족 · 강남 · 원티드 404730 재공고 · Docker/K8s·Python/Go/Shell 자동화 · 01/01 active 확인")
setnote('e54', "D-3 23:00 · 5년+ · 개인정보보호 관리체계 5년 이상 요건(개인정보 트랙) · 12/17 별개 ID 361612(~01-06, 5년+) 추가 게시 · 01/01 published 확인")
setnote('e43' if 'e43' in byid else 'e42', byid.get('e42', {}).get('note', '')) if False else None

# 신규 이벤트
ev.append({"id": "e95", "date": "2027-01-03", "title": "에너자이 ML Platform(Infra) Engineer 마감 (NEW·경계)", "note": "D-2 23:59 · 3~10년 · 강남 · GPU 서버(NVIDIA·CUDA) 필수, Docker/K8s·모니터링·Python/Shell 자동화 · 리멤버 359869 · 01/01 published 확인", "tag": "마감"})
ev.append({"id": "e96", "date": "2027-01-04", "title": "지신 [ML Application] MLOps Engineer 마감 (NEW)", "note": "D-3 23:59 · 3~10년 충족 · 강남 · Docker·K8s·Python·CI/CD, 온프렘·에어갭 제조 현장 · 리멤버 359913 · 01/01 published 확인", "tag": "마감"})
ev.append({"id": "e97", "date": "2027-01-04", "title": "롯데이노베이트 바이오로직스IS 보안솔루션·인프라 운영 마감 (NEW·참고)", "note": "D-3 23:59 · 보안솔루션 운영 4~6년(362283) · 인프라 운영 3~6년(362281) · 인천 연수구 · 01/01 published 확인", "tag": "마감"})
ev.append({"id": "e98", "date": "2027-01-31", "title": "원익H&X 정보보안 담당자 마감 (연장)", "note": "D-30 23:59 · 3~7년 충족 · 강남 · 마감 12/31 → 01/31 연장 · DLP·NAC·SIEM·ISMS-P · 리멤버 358106 · 01/01 published 확인", "tag": "마감"})
ev.append({"id": "e99", "date": "2027-01-04", "title": "위기브 1:1 문의 답변 확인 (담양 네이버페이 2만P)", "note": "01/04(월) 오전 재조회 예정 · 12/31 17:35 접수(답변대기, 내부번호 00026118) · 고객센터 1660-2888 평일 10:00~17:00", "tag": "확인"})
ev.sort(key=lambda x: (x['date'], x['id']))
d['events'] = ev

news = [
  {"tag": "날씨", "icon": "🥶", "title": "잠실 맑음 한파 -13°/-6° — 현재 -11°(체감 -15°) · 해돋이 07:46 · 송파 PM10 26·PM2.5 9 좋음",
   "body": "오늘(1/1 금·신정) 잠실은 **맑음**, 10:01 현재 **-11°(체감 -15°)**에요. 아침 최저 **-13°**, 낮 최고 **-6°**, 북서풍 17km/h로 체감이 더 낮습니다. **해돋이 07:46 · 일몰 17:23**. 내일 1/2(토) -10~-4° 맑음, 1/3(일) -11~-1° 눈발 34%, 1/4(월) -6~0° 눈발 43% 전망. 미세먼지는 **송파구 PM10 26㎍/㎥ 좋음 · PM2.5 9㎍/㎥ 좋음**(01/01 00:00, AirKorea). 한파니 외출 시 목도리·장갑 꼭 챙기세요.",
   "foot": "Apple Weather · AirKorea(송파구) · 잠실 01/01 10:01"},
  {"tag": "이직", "icon": "🟢", "title": "신정 신규 요건 충족 1건 — 아정네트웍스 보안시스템 운영 · D-3 안에 새로 포착된 지신 MLOps(D-3)·에너자이 GPU 인프라(D-2)",
   "body": "**아정네트웍스(아정당) 보안시스템 운영 담당자**(원티드 405758 · 3~7년 · 상시 · 강남) ★ — EDR·DLP·NAC 중 하나 이상 구축·운영, Windows·macOS 단말 트러블슈팅. **지신 [ML Application] MLOps Engineer**(리멤버 359913 · 3~10년 · ~01/04 D-3 · 강남) ★ — Docker·K8s·Python·CI/CD, 온프렘·에어갭 제조 현장. **에너자이 ML Platform(Infra) Engineer**(리멤버 359869 · 3~10년 · ~01/03 D-2 · 강남) ★ 경계 — GPU 서버(NVIDIA·CUDA) 필수. 경계: 아정네트웍스 클라우드 보안 405764·네트워크 보안 405762(본문 5년+), 아로아랩스 FDE 405725(웹 개발 필수), 토스증권 Network Security Engineer 4429347080(12/31 429 이월분 상세 확보 — Fortinet 방화벽·VPN·DDoS 운영).",
   "foot": "01/01 10:00 스캔 · 리멤버 신규 타깃 1 / 원티드 신규 140 · 타깃 10 / 링크드인 카드 30 · 신규 13(DevOps·Cloud Security·Solutions Architect·Forward Deployed 429)"},
  {"tag": "마감", "icon": "⏰", "title": "12/31 D-0 9건 종료 · 원익H&X 01/31 연장 · 크몽 closed · 오늘·내일 비어 있음 → 01/03(D-2) 6건 · 01/04(D-3) 3건",
   "body": "**12/31(D-0) 요건 충족 10건 중 9건 종료** — 비즈테크아이 2건, 리더스시스템즈, 부드러운돌멩이, 롯데이노베이트 3건, 가비아 2건 모두 `closed`. **원익H&X 정보보안 358106은 12/31 → 01/31 23:59 연장**, **크몽 362078은 조기 `closed`**. 오늘(01/01 D-0)·내일(01/02 D-1)은 타깃 없음. **01/03(D-2)**: 오케이포스 361467(3~8년)·수퍼게이트 404730(3년+)·지신 MLOps 359913·에너자이 359869(경계)·인포그랩 359565(계약직)·삼양데이타 358439(계약직). **01/04(D-3)**: 롯데이노베이트 바이오로직스IS 362283·362281, LG유플러스 침해사고 311172(5년+ 경계), D&O 362425, 서브원 359093. 429 미확인 이월: HYBE 4506518081, AIA생명 4506504194·4506501167.",
   "foot": "01/01 09:50~10:05 원문 확인 · 리멤버·원티드·링크드인"},
  {"tag": "일정", "icon": "📮", "title": "위기브 1:1 문의(담양 네이버페이 2만P) — 01/04(월) 오전 답변 확인·재조회 예정 · 고향사랑기부 2차 마감(12/31) 경과",
   "body": "**위기브 1:1 문의**(담양군 네이버페이 20,000P 미수신, 12/31 17:35 접수 · `답변대기`)는 신정·주말이 지나 **01/04(월) 오전**에 답변이 달렸는지 확인할 차례예요. 고객센터 1660-2888도 01/04 10:00 이후 통화 가능. **고향사랑기부 2차**(10만 원)는 12/31 마감으로 지났고, 연말정산 증빙도 마감됐어요. 오늘은 한파(-13°/-6°)니 약속 없으면 집에서 따뜻하게 쉬세요.",
   "foot": "2027-01-01 기준 · 비서실 일정"},
]
d['news'] = news

for b in d.get('benefits', []):
    if '고향사랑기부 2차' in b.get('title', ''):
        b['state'] = '마감(12/31)'

json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print('updated', d['updatedLabel'], 'jobs', len(jobs), 'urgent', len(urgent), 'events', len(ev), 'news', len(news))
