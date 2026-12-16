#!/usr/bin/env python3
"""office/data.json 갱신 — 2026-12-16 10:00 스캔 반영"""
import json, io

P = 'office/data.json'
d = json.load(open(P, encoding='utf-8'))

d['updated'] = '2026-12-16T10:00:00+09:00'
d['updatedLabel'] = '12.16 10:00'

# ── jobScan ──────────────────────────────────────────────
d['jobScan']['scannedAt'] = '2026-12-16 10:00'
d['jobScan']['newCount'] = 8
d['jobScan']['urgentCount'] = 7

d['jobScan']['jobs'] = [
    {
        "company": "오픈소스컨설팅",
        "title": "DevOps엔지니어",
        "group": "enterprise",
        "terms": ["3~14년", "강남 삼성동", "상시"],
        "due": "상시 · 12/15 게시",
        "note": "★★ 컨테이너 환경 CI/CD 구축 경력 4년 이상 · GitHub/GitLab/Bitbucket + Jenkins 필수 · 솔루션 간 API 연동·Python/Shell 자동화 · 쿠버네티스 전문 컨설팅사 · 어제 검토한 403382(5~18년)와 별개 신규로 요건 3년으로 하향 · 요건 충족",
        "star": True,
        "link": "https://www.wanted.co.kr/wd/403386"
    },
    {
        "company": "크래프트테크놀로지스",
        "title": "Infra Engineer (Data ML Platform)",
        "group": "enterprise",
        "terms": ["5~8년", "영등포", "상시"],
        "due": "상시",
        "note": "★★ K8s 서비스 배포·운영·장애 처리 + AWS VPC·IAM·컴퓨팅 + Terraform IaC + Python/Shell + Linux·TCP/IP·DNS·라우팅·VPN — JD가 경력과 정면 일치. 단 '직무 유관 5년 이상'이라 2.5개월 부족 경계 · 사무실·IDC 현장 작업 포함",
        "star": True,
        "link": "https://career.rememberapp.co.kr/job/posting/361177"
    },
    {
        "company": "트러스트옵스랩스",
        "title": "Forward Deployed Engineer",
        "group": "enterprise",
        "terms": ["3~7년", "성동 뚝섬", "상시"],
        "due": "상시",
        "note": "★ 백엔드·풀스택·시스템/인프라 3~7년 프로덕션 운영 + LLM·에이전트(CLI 에이전트·Tool Use·MCP·멀티에이전트) 실무 적용 경험 · 고객 대면 문제 구조화 — AI Agent 보안 스캐너 경험과 접점 · 요건 충족",
        "star": True,
        "link": "https://www.wanted.co.kr/wd/403283"
    },
    {
        "company": "아타드",
        "title": "클라우드 · DevOps 엔지니어",
        "group": "enterprise",
        "terms": ["1년+", "서초", "~2027-01-05"],
        "due": "~2027-01-05 23:59",
        "note": "★ 클라우드 구축·운영·자동화 1년 이상 · AWS/Azure/GCP/OCI · Docker·K8s · Terraform·Ansible · ELK·Prometheus·Grafana · 비용·보안·운영 트레이드오프 설명력 강조 · 소규모 회사라 다운레벨 소지 · 요건 충족",
        "star": True,
        "link": "https://career.rememberapp.co.kr/job/posting/361333"
    },
    {
        "company": "LG유플러스",
        "title": "[정보보안센터] 침해사고 예방 및 대응",
        "group": "enterprise",
        "terms": ["5년+", "서울", "~2027-01-04"],
        "due": "~2027-01-04 23:00",
        "note": "통신사 보안센터 신규(12/15 게시) · 다만 요건이 '개인정보보호 관리체계 관련 직무 5년 이상'·개인정보보호법·AI기본법 거버넌스라 개인정보 트랙 · 5년 요건 경계",
        "star": False,
        "link": "https://career.rememberapp.co.kr/job/posting/311172"
    },
    {
        "company": "토스플레이스",
        "title": "Security Engineer (이벤트 분석/위협 대응)",
        "group": "fintech",
        "terms": ["5~15년", "서초", "~2027-01-10"],
        "due": "~2027-01-10",
        "note": "인하우스 위협 탐지·대응/CERT, 보안관제체계 구축 5년 이상 · 탐지 룰·시나리오 직접 설계 — 보안관제 결이라 경계 · 같은 팀 Security Researcher(403375)·Privacy Manager(403376)도 신규",
        "star": False,
        "link": "https://www.wanted.co.kr/wd/403374"
    },
    {
        "company": "오늘의집",
        "title": "AI 보안전문가(Red)",
        "group": "enterprise",
        "terms": ["5년+", "서울", "수시"],
        "due": "수시 채용",
        "note": "LLM·AI 에이전트 모의해킹(프롬프트 인젝션·데이터 유출)·RAG/MCP/도구 호출 구조 점검·AI 보안 평가 기준 수립 — AI 보안 접점은 크지만 5년 이상 모의해킹·취약점 진단 경력 요구 · 경계",
        "star": False,
        "link": "https://www.linkedin.com/jobs/view/4493994368"
    },
    {
        "company": "CJ올리브네트웍스",
        "title": "네트워크/OT 보안 엔지니어",
        "group": "enterprise",
        "terms": ["5년+", "서울", "경력"],
        "due": "수시",
        "note": "대규모 네트워크보안·OT 보안 설계·운영 5년 이상 · DDoS·IPS·WAF 등 장비 운영, IEC 62443 우대 — 네트워크/OT 장비 결 · 경계",
        "star": False,
        "link": "https://www.linkedin.com/jobs/view/4449982961"
    },
]

d['jobScan']['urgent'] = [
    {"company": "LG유플러스", "title": "정보보안 컨설팅 및 제안", "terms": ["4년+", "강서", "충족"],
     "due": "오늘 (D-0) 23:00", "dueDate": "2026-12-16",
     "link": "https://career.rememberapp.co.kr/job/posting/359110"},
    {"company": "교원그룹", "title": "정보보안기획", "terms": ["4~12년", "종로", "충족"],
     "due": "오늘 (D-0) 23:00", "dueDate": "2026-12-16",
     "link": "https://career.rememberapp.co.kr/job/posting/360003"},
    {"company": "카카오뱅크", "title": "ClickHouse 엔지니어", "terms": ["3년+", "판교", "충족"],
     "due": "오늘 (D-0)", "dueDate": "2026-12-16",
     "link": "https://www.wanted.co.kr/wd/401358"},
    {"company": "지마켓", "title": "AX Engineer (FDE)", "terms": ["5~10년", "성수", "경계"],
     "due": "오늘 (D-0)", "dueDate": "2026-12-16",
     "link": "https://www.wanted.co.kr/wd/401343"},
    {"company": "HD한국조선해양", "title": "AI 보안 거버넌스·보안관제·SDV OT·DevSecOps 4건", "terms": ["5년+", "분당", "4건"],
     "due": "내일 (D-1)", "dueDate": "2026-12-17",
     "link": "https://career.rememberapp.co.kr/job/posting/358892"},
    {"company": "채널톡", "title": "DevOps Engineer", "terms": ["3~10년", "강남", "충족"],
     "due": "D-2 (12/18)", "dueDate": "2026-12-18",
     "link": "https://career.rememberapp.co.kr/job/posting/352558"},
    {"company": "채널톡", "title": "Security Engineer", "terms": ["3~8년", "강남", "충족"],
     "due": "D-2 (12/18)", "dueDate": "2026-12-18",
     "link": "https://career.rememberapp.co.kr/job/posting/349137"},
]

# ── events ───────────────────────────────────────────────
d['events'] = [e for e in d['events'] if e['id'] != 'e36']

notes = {
    'e14': "오늘(D-0) 마감 · FDE · 5~10년 · 성수 · 5년 요건 경계(4년 10개월) · 원티드 active 확인",
    'e20': "오늘(D-0) 마감 · 3년+ · 판교 · 요건 충족 · 원티드 active 확인",
    'e24': "오늘(D-0) 23:00 마감 · 4년+ · 강서 · 요건 충족 · 페이지 '오늘 마감' 접수 중",
    'e28': "내일(D-1) · 12/20 → 12/17 단축 · AI 보안 거버넌스 5년+·보안관제 5년+·SDV OT 7년+·DevSecOps 5년+ (네 건 모두 5년 이상 요건) · 전부 접수 중",
    'e23': "D-2 · DevOps 3~10년·Security 3~8년 · 둘 다 요건 충족 · 접수 중",
    'e46': "D-2 23:30 · 5년+ 사내 정보보호·ISMS·팀빌딩 · 경계",
}
for e in d['events']:
    if e['id'] in notes:
        e['note'] = notes[e['id']]
# 교원그룹(360003)이 빠져 있으면 today 마감으로 추가
if not any(e['id'] == 'e53' for e in d['events']):
    d['events'].append({"id": "e53", "date": "2026-12-16", "title": "교원그룹 정보보안기획 마감",
                        "note": "오늘(D-0) 23:00 · 4~12년 · 종로 · 요건 충족 · 정보보호 관리체계 심사 대응·AI 보안 위협 대응 · 페이지 '오늘 마감'",
                        "tag": "마감"})
if not any(e['id'] == 'e54' for e in d['events']):
    d['events'].append({"id": "e54", "date": "2027-01-04", "title": "LG유플러스 정보보안센터 침해사고 예방·대응 마감",
                        "note": "23:00 · 5년+ · 개인정보보호 관리체계 5년 이상 요건(개인정보 트랙) · 12/15 신규 게시",
                        "tag": "마감"})
if not any(e['id'] == 'e55' for e in d['events']):
    d['events'].append({"id": "e55", "date": "2027-01-05", "title": "아타드 클라우드·DevOps 엔지니어 마감",
                        "note": "1년+ · 서초 · AWS/K8s/Terraform · 요건 충족(다운레벨 소지)",
                        "tag": "마감"})
if not any(e['id'] == 'e56' for e in d['events']):
    d['events'].append({"id": "e56", "date": "2027-01-10", "title": "토스플레이스 Security Engineer·Researcher 마감",
                        "note": "5~15년 · 서초 신논현 · 보안관제/CERT 5년+ 결 · 경계",
                        "tag": "마감"})

d['events'].sort(key=lambda e: e['date'])

# ── news ─────────────────────────────────────────────────
d['news'] = [
    {
        "tag": "날씨", "icon": "🌧️",
        "title": "잠실 이슬비 4~6°, 오후엔 제법 오는 비",
        "body": "10시 현재 **이슬비에 4°·체감 3°**(습도 85%)예요. 오늘 최저 4°·최고 6°, **하루 강수확률 100%**로 낮(10~18시) 98%예요. 시간대별로는 09~14시가 이슬비, **15~19시가 비(강수 79~82%)**로 가장 세요 — 퇴근길 우산 챙기세요. 미세먼지는 깨끗해요 — **송파구 PM10 9㎍/㎥·PM2.5 7㎍/㎥ '좋음'**(09:00). **내일도 비 96%에 2~6°**, 모레(12/18)는 구름 많고 -3~2°로 급격히 추워져요.",
        "foot": "Apple Weather · AirKorea(송파구) · 잠실 12/16"
    },
    {
        "tag": "이직", "icon": "🟢",
        "title": "신규 8건 — 오픈소스컨설팅 DevOps·크래프트테크놀로지스 Infra",
        "body": "**오픈소스컨설팅 DevOps엔지니어**(3~14년·상시·삼성동)는 컨테이너 CI/CD 구축 4년 이상·Jenkins 필수를 봐서 **요건 충족**이고, **크래프트테크놀로지스 Infra Engineer**(5~8년·영등포)는 K8s 운영·AWS VPC/IAM·Terraform·Linux 네트워크로 **JD가 경력과 정면 일치**해요(5년 요건 2.5개월 부족 경계). **트러스트옵스랩스 FDE**(3~7년)는 LLM·에이전트 MCP 실무 적용 경험을 봐요. 그 밖에 아타드 클라우드·DevOps(~2027-01-05), LG유플러스 보안센터 침해사고 예방·대응(~2027-01-04), 토스플레이스 보안 2건(~2027-01-10)이 새로 떴어요.",
        "foot": "12/16 10:00 스캔 · 리멤버 398 / 원티드 185 / 링크드인 39"
    },
    {
        "tag": "마감", "icon": "⏰",
        "title": "오늘 4건 마감 — 넷 다 접수 중",
        "body": "**오늘(D-0)** 마감은 **LG유플러스 정보보안 컨설팅·제안**(4년+ 충족, 23:00), **교원그룹 정보보안기획**(4~12년 충족, 23:00), **카카오뱅크 ClickHouse 엔지니어**(3년+ 충족), **지마켓 AX FDE**(5~10년 경계)예요 — 네 건 모두 원문에서 접수 중으로 확인했어요. **내일(12/17)** HD한국조선해양 4건, **12/18** 채널톡 DevOps(3~10년)·Security(3~8년)는 요건 충족이에요. 12/15 카카오게임즈는 종료됐어요.",
        "foot": "12/16 원문 확인 · 리멤버·원티드"
    },
    {
        "tag": "데이트", "icon": "🎂",
        "title": "크리스마스이브는 눈발 0~5°, 클래스 시간엔 비 없음",
        "body": "12/24(목) 잠실은 **최저 0°·최고 5°에 눈발(Flurries) 30%**인데, **낮 시간대(케이크 클래스 12:00~13:40)는 구름 많고 강수 0%**예요. 눈발은 밤에 몰려 있어서 **캠백 포토부스 → 버터플레이어 클래스 → 저녁** 동선에 우산 부담은 적어 보여요. 다만 0°까지 떨어지니 **따뜻한 외투**는 꼭 챙기세요. 12/25는 이슬비 60%에 -5°까지 내려가요.",
        "foot": "Apple Weather · 잠실 12/24 예보(12/16 10시 기준)"
    },
]

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('OK', d['updatedLabel'], 'jobs', len(d['jobScan']['jobs']), 'urgent', len(d['jobScan']['urgent']), 'events', len(d['events']))
