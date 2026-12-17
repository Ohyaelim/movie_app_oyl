#!/usr/bin/env python3
"""office/data.json 갱신 — 2026-12-17 10:00 스캔 반영"""
import json

P = 'office/data.json'
d = json.load(open(P, encoding='utf-8'))

d['updated'] = '2026-12-17T10:00:00+09:00'
d['updatedLabel'] = '12.17 10:00'

# ── jobScan ──────────────────────────────────────────────
d['jobScan']['scannedAt'] = '2026-12-17 10:00'
d['jobScan']['newCount'] = 9
d['jobScan']['urgentCount'] = 5

d['jobScan']['jobs'] = [
    {
        "company": "채널톡",
        "title": "DevOps Engineer (재공고)",
        "group": "enterprise",
        "terms": ["3~10년", "강남", "~2027-01-15"],
        "due": "~2027-01-15 23:59",
        "note": "★★ 12/16 14:23 closed된 352558의 재공고(새 ID 361492) · Kubernetes 프로덕션 클러스터 운영·트러블슈팅 + Terraform IaC + 프로그래밍 언어 숙련 + CS 기초 — 요건 충족 · 마감이 2027-01-15로 연장",
        "star": True,
        "link": "https://career.rememberapp.co.kr/job/posting/361492"
    },
    {
        "company": "채널톡",
        "title": "DevOps Engineer, On-Premises",
        "group": "enterprise",
        "terms": ["4~10년", "강남", "~2027-01-15"],
        "due": "~2027-01-15 23:59",
        "note": "★★ DevOps/인프라 4년 이상 · K8s 프로덕션 운영 · Helm chart 작성·관리 · Linux·네트워크(TCP/IP·DNS·TLS·프록시·LB·방화벽) · Terraform·Ansible · 전 계층 장애 원인 분석 · 고객사 인프라/보안 담당자 소통 및 고객사 출장 가능 — 요건 충족",
        "star": True,
        "link": "https://career.rememberapp.co.kr/job/posting/361493"
    },
    {
        "company": "오케이포스",
        "title": "인프라운영팀 보안 및 IT기획 담당자",
        "group": "enterprise",
        "terms": ["3~8년", "강남", "~2027-01-03"],
        "due": "~2027-01-03 23:59",
        "note": "★ 12/13 마감 400840의 재공고 · 자사 서비스·사내 IT 운영 조직 3년 이상 실무(개발·인프라·보안·IT 기획 무관) · 법령·규정·기술 문서를 '할 일'로 정리, 부서 간 이슈 추적·완료 · 보안성 검토·IT 기획 트랙 — 요건 충족",
        "star": True,
        "link": "https://career.rememberapp.co.kr/job/posting/361467"
    },
    {
        "company": "센트비",
        "title": "Cybersecurity Engineering Manager",
        "group": "fintech",
        "terms": ["3~8년", "영등포", "상시"],
        "due": "상시 · 9/10 등록분 첫 포착",
        "note": "★ 인프라·네트워크·보안 운영 3~5년 · Linux 서버·방화벽·VPN 구조 · DLP·백신·PMS·MDM·접근통제·모니터링 솔루션 운영·개선 · 취약점 위험도 파악·개선 조치 — 보안 운영 결, 요건 충족",
        "star": True,
        "link": "https://career.rememberapp.co.kr/job/posting/340085"
    },
    {
        "company": "티냅스",
        "title": "AI Agent Engineer (FDE)",
        "group": "enterprise",
        "terms": ["3년+", "강남 삼성동", "상시"],
        "due": "상시",
        "note": "★ LLM 기반 AI Agent·RAG를 실제 서비스·고객 환경에 적용한 경험, 고객 요구사항을 일정 안에 결과로 만드는 경험 · AI Agent 보안 스캐너 경험과 접점 · ⚠️ 고객사 현장 상주 근무 상시 가능 조건 — 상주 경계",
        "star": False,
        "link": "https://career.rememberapp.co.kr/job/posting/361578"
    },
    {
        "company": "미래에셋증권",
        "title": "정보보호 경력직 — Specialist",
        "group": "fintech",
        "terms": ["요건 미확인", "서울", "12/16 게시"],
        "due": "요건·마감 미확인",
        "note": "금융사 신규(12/16 게시) · 링크드인 상세 API 429로 자격요건·마감일 원문 미확인 — 확인 필요",
        "star": False,
        "link": "https://www.linkedin.com/jobs/view/4492151083"
    },
    {
        "company": "TVING",
        "title": "보안정책 및 Compliance 담당",
        "group": "enterprise",
        "terms": ["요건 미확인", "서울", "12/16 게시"],
        "due": "요건·마감 미확인",
        "note": "12/16 게시 신규 · TVING DevOps/SRE와 같은 회사(공고에 진행 중 공고 중복지원 불가 명시) · 상세 429로 요건·마감 미확인",
        "star": False,
        "link": "https://www.linkedin.com/jobs/view/4493406861"
    },
    {
        "company": "GitLab",
        "title": "Senior Solutions Architect (South Korea)",
        "group": "vendor",
        "terms": ["연차 미확인", "대한민국", "18시간 전"],
        "due": "게시 18시간 전 · 25명 미만",
        "note": "AI-powered DevSecOps 플랫폼 프리세일즈 SA · 대기업(Chaebol) 고객 경험 우대 · 연차 요건은 본문 절단으로 미확인",
        "star": False,
        "link": "https://www.linkedin.com/jobs/view/4503036908"
    },
    {
        "company": "넷앱",
        "title": "AI Solutions Architect (APAC)",
        "group": "vendor",
        "terms": ["연차 미확인", "서울", "17시간 전"],
        "due": "게시 17시간 전 · 25명 미만",
        "note": "AI 인프라·데이터 프리세일즈 SA · 인프라·DB·코딩 기술 배경 필수 · 연차 요건 미확인",
        "star": False,
        "link": "https://www.linkedin.com/jobs/view/4503039922"
    },
]

d['jobScan']['urgent'] = [
    {"company": "HD한국조선해양", "title": "AI 보안 거버넌스·보안관제·SDV OT·DevSecOps 4건",
     "terms": ["5년+", "분당", "4건"], "due": "오늘 (D-0) 23:59", "dueDate": "2026-12-17",
     "link": "https://career.rememberapp.co.kr/job/posting/358892"},
    {"company": "크몽", "title": "정보보안 담당자", "terms": ["5~8년", "서초", "경계"],
     "due": "D-3 (12/20) 23:59", "dueDate": "2026-12-20",
     "link": "https://career.rememberapp.co.kr/job/posting/359560"},
    {"company": "TVING", "title": "DevOps/SRE Engineer", "terms": ["3년+", "강남 선릉", "충족"],
     "due": "D-3 (12/20) 23:00", "dueDate": "2026-12-20",
     "link": "https://www.linkedin.com/jobs/view/4498049142"},
    {"company": "신성통상", "title": "굿웨어몰 클라우드 운영 엔지니어", "terms": ["2~7년", "서울", "충족"],
     "due": "D-3 (12/20) 23:59", "dueDate": "2026-12-20",
     "link": "https://career.rememberapp.co.kr/job/posting/360243"},
    {"company": "SK ecoplant", "title": "사내 정보보호 담당자 (물리+IT보안)", "terms": ["3년+", "종로", "물리+IT"],
     "due": "D-3 (12/20)", "dueDate": "2026-12-20",
     "link": "https://www.wanted.co.kr/wd/403180"},
]

# ── events ───────────────────────────────────────────────
d['events'] = [e for e in d['events'] if e['id'] not in ('e14', 'e20', 'e24', 'e53')]

notes = {
    'e28': "오늘(D-0) 23:59 · AI 보안 거버넌스 5년+·보안관제 5년+·SDV OT 7년+·DevSecOps 5년+ (네 건 모두 5년 이상 요건) · 페이지 '오늘 마감' 접수 중",
    'e30': "D-3 · 크몽 5~8년 경계 · TVING 3년+ 충족 · 신성통상 2~7년 충족 · SK ecoplant 3년+ · 12/20 23:00 — 넷 다 접수 중",
    'e46': "23:30 · 5년+·정보보호/IT 10년 요건 경계 · 12/18 → 12/31 연장",
}
for e in d['events']:
    if e['id'] in notes:
        e['note'] = notes[e['id']]
    if e['id'] == 'e46':
        e['date'] = '2026-12-31'
        e['note'] = notes['e46']
    if e['id'] == 'e23':
        e['date'] = '2027-01-15'
        e['title'] = "채널톡 DevOps 2건 마감 (재공고)"
        e['note'] = "352558 closed → 361492 DevOps(3~10년)·361493 On-Premises(4~10년) 재공고 · ~2027-01-15 23:59 · 요건 충족"

if not any(e['id'] == 'e57' for e in d['events']):
    d['events'].append({
        "id": "e57", "date": "2026-12-17",
        "title": "KBS 더 시즌즈 방청 당첨 발표 (17:00 이후)",
        "note": "2026 KBS 라이브 뮤직 프로젝트 더 시즌즈 #9 <성시경의 고막남친> 크리스마스 특집 · 12/22(화) 19:00 KBS 신관공개홀 · 2인 1매 지정석 접수 · 당첨자에게 등록 연락처 문자 발표",
        "tag": "일정"})
if not any(e['id'] == 'e58' for e in d['events']):
    d['events'].append({
        "id": "e58", "date": "2027-01-03",
        "title": "오케이포스 보안·IT기획 담당자 마감",
        "note": "3~8년 · 강남 · 12/13 400840 재공고 · 요건 충족",
        "tag": "마감"})
if not any(e['id'] == 'e60' for e in d['events']):
    d['events'].append({
        "id": "e60", "date": "2026-12-31",
        "title": "채널톡 Security Engineer 마감 (연장)",
        "note": "3~8년 충족 · AWS 보안 운영(IAM·VPC)·보안 업무 코드 자동화 · 12/18 → 12/31 23:59 연장",
        "tag": "마감"})

d['events'].sort(key=lambda e: e['date'])

# ── news ─────────────────────────────────────────────────
d['news'] = [
    {
        "tag": "날씨", "icon": "🌫️",
        "title": "잠실 아침 이슬비 지나고 흐림 4~6°, 미세먼지 좋음",
        "body": "아침에 내리던 **이슬비는 곧 그치고 낮은 흐린 하늘**이에요. 오늘 최저 4°·최고 6°로 어제와 비슷하고, 바람은 약해 체감도 크게 떨어지지 않아요. 미세먼지는 아주 깨끗해요 — **송파구 PM10 4㎍/㎥·PM2.5 3㎍/㎥ '좋음'**(09:00). 내일(12/18)부터는 기온이 뚝 떨어지니 외투 꼭 챙기세요.",
        "foot": "Apple Weather · AirKorea(송파구) · 잠실 12/17"
    },
    {
        "tag": "이직", "icon": "🟢",
        "title": "채널톡 DevOps 재공고·On-Premises 신규 — 요건 충족",
        "body": "어제 D-1이던 **채널톡 DevOps**가 12/16 14:23 마감되고 **새 ID로 재공고**됐어요 — DevOps(3~10년)와 **On-Premises(4~10년, Helm·Linux 네트워크·고객사 출장)** 모두 **~2027-01-15**까지 열려 있고 요건 충족이에요. **채널톡 Security는 12/31로 연장**(CISO도 12/31). 함께 **오케이포스 보안·IT기획**(3~8년, ~2027-01-03, 재공고), **센트비 Cybersecurity Engineering Manager**(3~8년, 영등포), **티냅스 AI Agent FDE**(상주 조건 경계)가 새로 떴고, 금융권은 **미래에셋증권 정보보호 Specialist**, 벤더는 **GitLab Senior SA**·**넷앱 AI SA**·Databricks SA가 올라왔어요(셋 다 요건 미확인).",
        "foot": "12/17 10:00 스캔 · 리멤버 407 / 원티드 214 / 링크드인 40"
    },
    {
        "tag": "마감", "icon": "⏰",
        "title": "오늘 HD한국조선해양 4건 마감, 12/20 넷은 D-3",
        "body": "어제 마감한 **LG유플러스·교원그룹·카카오뱅크 ClickHouse·지마켓 AX 4건은 모두 종료**됐어요. **오늘(D-0) 23:59** 마감은 **HD한국조선해양 4건**(AI 보안 거버넌스·보안관제·DevSecOps·SDV OT — 모두 5년 이상 요건 경계, 페이지 '오늘 마감' 접수 중)이에요. **12/20(D-3)**에는 **크몽**(5~8년 경계)·**TVING DevOps/SRE**(3년+ 충족)·**신성통상 클라우드 운영**(2~7년 충족)·**SK ecoplant**(3년+)가 접수 중이에요.",
        "foot": "12/17 원문 확인 · 리멤버·원티드·링크드인"
    },
    {
        "tag": "KBS", "icon": "🎤",
        "title": "오늘 오후 5시, 더 시즌즈 방청 당첨 발표",
        "body": "**오늘 17:00 이후** KBS <더 시즌즈 #9 성시경의 고막남친> 크리스마스 특집(12/22 화 19:00 KBS 신관공개홀) **방청 당첨자가 등록 연락처 문자로 발표**돼요. 2인 1매 지정석으로 접수했으니 오후 5시 이후 **문자함을 확인**해 주세요.",
        "foot": "2026 KBS 라이브 뮤직 프로젝트 더 시즌즈 · 접수 12/15"
    },
]

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('OK', d['updatedLabel'], 'jobs', len(d['jobScan']['jobs']), 'urgent', len(d['jobScan']['urgent']),
      'events', len(d['events']), 'news', len(d['news']))
