#!/usr/bin/env python3
"""office/data.json 갱신 — 2026-12-18 10:00 스캔 반영"""
import json

P = 'office/data.json'
d = json.load(open(P, encoding='utf-8'))

d['updated'] = '2026-12-18T10:00:00+09:00'
d['updatedLabel'] = '12.18 10:00'

# ── jobScan ──────────────────────────────────────────────
d['jobScan']['scannedAt'] = '2026-12-18 10:00'
d['jobScan']['newCount'] = 11
d['jobScan']['urgentCount'] = 6

d['jobScan']['jobs'] = [
    {
        "company": "LG유플러스",
        "title": "[CTO] SRE",
        "group": "enterprise",
        "terms": ["3~20년", "강서 마곡", "~2027-01-06"],
        "due": "~2027-01-06 23:00",
        "note": "★★★ 신규 · AWS 퍼블릭 클라우드 Production 운영 · Kubernetes/EKS 구축·운영 · 대규모 장애 분석·대응 · Monitoring/Logging/Tracing · CI/CD · Python/Go 자동화 · 가용성·확장성·성능·비용 Trade-off — 요건 충족",
        "star": True,
        "link": "https://career.rememberapp.co.kr/job/posting/361608"
    },
    {
        "company": "LG유플러스",
        "title": "[CTO] 클라우드 인프라 엔지니어",
        "group": "enterprise",
        "terms": ["3~20년", "강서 마곡", "~2027-01-06"],
        "due": "~2027-01-06 23:00",
        "note": "★★★ 신규 · AWS 등 퍼블릭 클라우드 인프라 구축·운영 · Kubernetes/EKS 컨테이너 환경 · Terraform 등 IaC · 대규모 장애 대응 · 고가용성·확장성 설계 — 요건 충족",
        "star": True,
        "link": "https://career.rememberapp.co.kr/job/posting/361606"
    },
    {
        "company": "LG유플러스",
        "title": "[CTO] 클라우드 자동화 엔지니어",
        "group": "enterprise",
        "terms": ["3~20년", "강서 마곡", "~2027-01-06"],
        "due": "~2027-01-06 23:00",
        "note": "★★★ 신규 · Terraform IaC Infrastructure Automation · AWS · CI/CD 파이프라인 · EKS 배포·운영 · Python/Go/TypeScript 자동화 Tool · Prometheus/Grafana/Datadog/OpenTelemetry Observability Automation — 요건 충족",
        "star": True,
        "link": "https://career.rememberapp.co.kr/job/posting/361607"
    },
    {
        "company": "LG유플러스",
        "title": "[CTO] DevOps Engineer",
        "group": "enterprise",
        "terms": ["3~20년", "강서 마곡", "~2027-01-06"],
        "due": "~2027-01-06 23:00",
        "note": "★★★ 신규 · 대용량 하이브리드 퍼블릭 클라우드 구축·운영 · 퍼블릭 클라우드·네트워크 레이어 지식 · 모니터링·로그·알람 환경 · SDLC 전체 빌드~배포 후 모니터링 · Claude/Codex/Gemini 활용 스크립트 자동화 — 요건 충족",
        "star": True,
        "link": "https://career.rememberapp.co.kr/job/posting/361605"
    },
    {
        "company": "카카오뱅크",
        "title": "[Boost] 플랫폼 엔지니어 — Kubernetes",
        "group": "fintech",
        "terms": ["3년+", "판교", "~2027-01-03"],
        "due": "~2027-01-03 23:59 · 서류발표 01-08",
        "note": "★★★ 금융사 신규 · 온프레미스 K17S + AWS EKS · K8s 표준 환경 구축·운영, 프로비저닝·형상 관리, 오퍼레이터 개발(Go/Python/Java), GitOps·ArgoCD, IaC 자동화, 모니터링·트러블슈팅 — 요건 충족 · 지원자 25명 미만",
        "star": True,
        "link": "https://www.linkedin.com/jobs/view/4502357001"
    },
    {
        "company": "오늘의집",
        "title": "Cloud Security Engineer (Incident Response)",
        "group": "enterprise",
        "terms": ["연차 요건 없음", "서울", "수시"],
        "due": "수시 · 12/17 게시 · 25명 미만",
        "note": "★★ 신규 · AWS 보안 아키텍처 검토·설정 진단(IAM·네트워크 보안) · 컨테이너·Kubernetes 보안 점검·정책 · SIEM 시나리오 기반 위협 탐지·대응 · Terraform IaC 보안 검토 우대 — 연차 숫자 요건 없음, 요건 충족",
        "star": True,
        "link": "https://www.linkedin.com/jobs/view/4503490251"
    },
    {
        "company": "테이텀",
        "title": "Forward Deployed Engineer (AI Solution Architect)",
        "group": "enterprise",
        "terms": ["연차 요건 없음", "강남", "~2027-01-31"],
        "due": "~2027-01-31 23:59",
        "note": "★ 신규 · 소프트웨어 개발·IT 인프라 엔지니어링 실무, 클라우드·네트워크·운영체제 이해, 고객 요구를 기술 문제로 구조화·해결안 설계 — 연차 숫자 요건 없음",
        "star": True,
        "link": "https://career.rememberapp.co.kr/job/posting/361741"
    },
    {
        "company": "아카라라이프",
        "title": "클라우드 운영 엔지니어 (AWS), 대리급",
        "group": "enterprise",
        "terms": ["3년+", "강남", "상시"],
        "due": "상시",
        "note": "★ 신규 · AWS 클라우드 운영, 3년 이상 — 요건 충족",
        "star": True,
        "link": "https://www.wanted.co.kr/wd/403966"
    },
    {
        "company": "카카오뱅크",
        "title": "[Boost] 플랫폼 엔지니어 — 관찰가능성",
        "group": "fintech",
        "terms": ["5년+", "판교", "~2027-01-03"],
        "due": "~2027-01-03 23:59 · 서류발표 01-08",
        "note": "★ 금융사 신규 · LGTM 텔레메트리 파이프라인, K8s·클라우드 네이티브, 대용량 수집 파이프라인, SLA/SLI/SLO 설계 — 단 관련 경력 5년 이상(2.5개월 부족 경계) · 지원자 25명 미만",
        "star": False,
        "link": "https://www.linkedin.com/jobs/view/4502353090"
    },
    {
        "company": "카카오뱅크",
        "title": "[Boost] 플랫폼 엔지니어 — 공용 플랫폼",
        "group": "fintech",
        "terms": ["3년+", "판교", "~2027-01-03"],
        "due": "~2027-01-03 23:59 · 서류발표 01-08",
        "note": "★ 금융사 신규 · Kafka·Redis·Sentry·LGTM 공용 플랫폼 운영·고도화, 멀티 IDC Active-Active, Python/Shell 자동화 — 단 Kafka·Redis 내부 아키텍처 구축·운영 경험 필수로 경계 · 지원자 25명 미만",
        "star": False,
        "link": "https://www.linkedin.com/jobs/view/4502352278"
    },
    {
        "company": "미래에셋증권",
        "title": "정보보호 경력직 — Specialist",
        "group": "fintech",
        "terms": ["분야별 3~5년+", "중구·여의도", "수시"],
        "due": "수시 · 12/16 게시 · 지원자 33명",
        "note": "★ 금융사 신규(요건 확인 완료) · 5개 분야 — 개인정보보호(3년+), ZT·신기술 보안(5년+ 경계), Splunk 위협분석(2년+), 클라우드/온프렘 정보보호시스템 운영(3년+ — CNAPP·SWG·CASB, 가장 가까움), 모의해킹/보안성 심의(3년+) · 채용 홈페이지 점검 중으로 현재 이메일 접수",
        "star": False,
        "link": "https://www.linkedin.com/jobs/view/4492151083"
    },
]

d['jobScan']['urgent'] = [
    {"company": "크몽", "title": "정보보안 담당자", "terms": ["5~8년", "서초", "경계"],
     "due": "D-2 (12/20) 23:59", "dueDate": "2026-12-20",
     "link": "https://career.rememberapp.co.kr/job/posting/359560"},
    {"company": "TVING", "title": "DevOps/SRE Engineer", "terms": ["3년+", "강남 선릉", "충족"],
     "due": "D-2 (12/20) 23:00", "dueDate": "2026-12-20",
     "link": "https://www.linkedin.com/jobs/view/4498049142"},
    {"company": "신성통상", "title": "굿웨어몰 클라우드 운영 엔지니어", "terms": ["2~7년", "서울", "충족"],
     "due": "D-2 (12/20) 23:59", "dueDate": "2026-12-20",
     "link": "https://career.rememberapp.co.kr/job/posting/360243"},
    {"company": "SK ecoplant", "title": "사내 정보보호 담당자 (물리+IT보안)", "terms": ["3년+", "종로", "물리+IT"],
     "due": "D-2 (12/20)", "dueDate": "2026-12-20",
     "link": "https://www.wanted.co.kr/wd/403180"},
    {"company": "수퍼게이트", "title": "클라우드 플랫폼 엔지니어", "terms": ["3년+", "강남", "충족"],
     "due": "D-3 (12/21) 23:59", "dueDate": "2026-12-21",
     "link": "https://www.wanted.co.kr/wd/402515"},
    {"company": "SK쉴더스", "title": "[EQST Lab] AI 보안 연구원", "terms": ["연차 요건 없음", "분당", "리버싱 색채"],
     "due": "D-3 (12/21) 23:59", "dueDate": "2026-12-21",
     "link": "https://career.rememberapp.co.kr/job/posting/347322"},
]

# ── events ───────────────────────────────────────────────
d['events'] = [e for e in d['events'] if e['id'] not in ('e28', 'e57')]

notes = {
    'e30': "D-2 · 크몽 5~8년 경계 · TVING 3년+ 충족 · 신성통상 2~7년 충족 · SK ecoplant 3년+ · 12/20 23:00 — 넷 다 접수 중(12/18 원문 확인)",
    'e37': "D-3 · 3년+ · 강남 · CMP·K8s·GPU 인프라 · 12/18 원문 active 확인",
    'e43': "D-3 · 연차 숫자 요건 없음 · 성남 분당 · AI 보안 Red Teaming · 12/18 published 확인",
    'e54': "23:00 · 5년+ · 개인정보보호 관리체계 5년 이상 요건(개인정보 트랙) · 12/17 별개 ID 361612(~01-06, 5년+) 추가 게시",
}
for e in d['events']:
    if e['id'] in notes:
        e['note'] = notes[e['id']]

if not any(e['id'] == 'e61' for e in d['events']):
    d['events'].append({
        "id": "e61", "date": "2027-01-03",
        "title": "카카오뱅크 Boost 플랫폼 엔지니어 3건 마감",
        "note": "~2027-01-03 23:59 · 판교 · 서류발표 01-08 · 25명 미만 · Kubernetes(3년+ 충족) · 관찰가능성(5년+ 경계) · 공용 플랫폼(3년+, Kafka·Redis 필수 경계)",
        "tag": "마감"})
if not any(e['id'] == 'e62' for e in d['events']):
    d['events'].append({
        "id": "e62", "date": "2027-01-06",
        "title": "LG유플러스 CTO 4건·정보보안센터 4건 마감",
        "note": "23:00 · 강서 마곡 · CTO SRE·클라우드 인프라·클라우드 자동화·DevOps 3년+ 충족 / AI 보안·침해사고 대응 5년+ 경계 · 디바이스 모의해킹(2년+) · 무선망 보안(신입~경력)",
        "tag": "마감"})
if not any(e['id'] == 'e63' for e in d['events']):
    d['events'].append({
        "id": "e63", "date": "2027-01-31",
        "title": "테이텀 FDE (AI Solution Architect) 마감",
        "note": "23:59 · 강남 · 연차 숫자 요건 없음 · IT 인프라·SW 개발 실무, 고객 기술 문제 구조화·제안",
        "tag": "마감"})

d['events'].sort(key=lambda e: e['date'])

# ── news ─────────────────────────────────────────────────
d['news'] = [
    {
        "tag": "날씨", "icon": "🌫️",
        "title": "잠실 흐림 -2~4°, 체감 -3°·송파구 미세먼지 보통",
        "body": "오늘은 **온종일 흐린 하늘**에 기온이 어제보다 뚝 떨어져요. 잠실 최저 -2°·최고 4°로 **체감온도는 -3°**까지 내려가니 두꺼운 외투를 꼭 챙기세요. 미세먼지는 **송파구 PM10 44㎍/㎥·PM2.5 32㎍/㎥ '보통'** 수준이에요.",
        "foot": "Apple Weather · AirKorea(송파구) · 잠실 12/18"
    },
    {
        "tag": "이직", "icon": "🟢",
        "title": "LG유플러스 CTO 4건·카카오뱅크 Boost 3건 — 요건 충족 신규",
        "body": "오늘은 **LG유플러스 [CTO] 4건**이 새로 떴어요 — **SRE·클라우드 인프라·클라우드 자동화·DevOps**(모두 3년+, ~2027-01-06, 마곡)로 EKS·Terraform·관측성 자동화까지 **정면 일치**예요. 금융권은 **카카오뱅크 Boost 플랫폼 엔지니어 3건**(~2027-01-03, 판교) 중 **Kubernetes(3년+)가 요건 충족**, 관찰가능성(5년+)·공용 플랫폼(Kafka·Redis 필수)은 경계예요. **오늘의집 Cloud Security Engineer**(연차 요건 없음, 수시), **미래에셋증권 정보보호 Specialist**(5개 분야·요건 확인 완료), **테이텀 FDE**(~2027-01-31), **아카라라이프 AWS 운영**(3년+)도 새로 들어왔어요.",
        "foot": "12/18 10:00 스캔 · 리멤버 291 / 원티드 189 / 링크드인 43"
    },
    {
        "tag": "마감", "icon": "⏰",
        "title": "HD한국조선해양 4건 종료, 12/20 D-2 넷·12/21 D-3 둘",
        "body": "어제 마감한 **HD한국조선해양 4건은 모두 종료**됐어요. **12/20(D-2)**에는 **크몽**(5~8년 경계)·**TVING DevOps/SRE**(3년+ 충족)·**신성통상 클라우드 운영**(2~7년 충족)·**SK ecoplant**(3년+)가 접수 중이고, **12/21(D-3)**에는 **수퍼게이트 클라우드 플랫폼**(3년+ 충족)·**SK쉴더스 EQST AI 보안 연구원**(연차 요건 없음)이 남아 있어요.",
        "foot": "12/18 원문 확인 · 리멤버·원티드·링크드인"
    },
    {
        "tag": "일정", "icon": "🎄",
        "title": "연말 주요 일정 — 12/24 케이크 클래스, 12/28 신한은행 마감",
        "body": "**12/24(목) 12:00** 강남 **버터플레이어** 크리스마스이브 눈사람 케이크 원데이클래스(전에 **캠백 강남점** 포토부스). **12/28 22:00** **신한은행 정보보호**(AI 보안 3년+ 충족·6개 분야 중 1개만). **12/31**에는 **채널톡 Security·CISO**(연장)와 **롯데이노베이트 보안 3건**이 마감돼요.",
        "foot": "2026-12-18 기준 · 비서실 일정"
    },
]

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('OK', d['updatedLabel'], 'jobs', len(d['jobScan']['jobs']), 'urgent', len(d['jobScan']['urgent']),
      'events', len(d['events']), 'news', len(d['news']))
