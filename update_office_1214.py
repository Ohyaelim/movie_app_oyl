import json, copy

P = 'office/data.json'
d = json.load(open(P))

d['updated'] = '2026-12-14T10:00:00+09:00'
d['updatedLabel'] = '12.14 10:00'

jobs = [
    {"company": "CJ올리브영", "title": "SRE", "group": "enterprise",
     "terms": ["표기 없음", "서울", "지원자 200+"],
     "due": "상시 · 12/13 게시",
     "note": "★★ 옴니채널·글로벌 매장 시스템 SRE · 연차 숫자 요건 없음 · AWS/GCP/OCI 구축·설계·운영, 클라우드-IDC 전용선 연동과 네트워크 아키텍처(VPC·라우팅·VPN·Direct Connect)·DR 설계, 대규모 트래픽 모니터링·장애 대응 · 우대: 컨테이너 오케스트레이션 설계/운영, IaC · 경력 정면 일치",
     "star": True, "link": "https://www.linkedin.com/jobs/view/4404075794"},
    {"company": "롯데이노베이트", "title": "[보안] SOC 운영 인프라 운영", "group": "enterprise",
     "terms": ["3~6년", "금천", "~12/31"],
     "due": "~12/31 23:59",
     "note": "★ 보안플랫폼팀 · 요건 3~6년으로 충족 · 정보보호 규정·ISMS-P/ISO 인증기준 이해, 보안시스템 설치·구성, 정보보안 아키텍처 분석, 장애대응 · 오늘 마감이던 원티드 401809와 별개로 12/31까지 새로 올라온 재공고",
     "star": True, "link": "https://career.rememberapp.co.kr/job/posting/360803"},
    {"company": "롯데이노베이트", "title": "[보안] 취약점진단 수행", "group": "enterprise",
     "terms": ["2~10년", "금천", "~12/31"],
     "due": "~12/31 23:59",
     "note": "★ 보안 취약점 분석·대응, 자동화 스크립트 작성, 모의해킹/침투 수행, 정보통신기반시설 취약점 분석·평가 · 요건 2~10년 충족 · 12/31 마감 재공고",
     "star": True, "link": "https://career.rememberapp.co.kr/job/posting/360787"},
    {"company": "롯데이노베이트", "title": "[보안직무] 관제·CERT분석", "group": "enterprise",
     "terms": ["2~10년", "금천", "~12/31"],
     "due": "~12/31 23:59",
     "note": "★ 보안관제·보안운영 3년 이상, AWS/FW/IPS/WAF/DDoS/APT/EDR 이벤트·로그 분석, SIEM 쿼리 추적 · 다만 24X365 교대근무 가능자 조건 · 12/31 마감 재공고",
     "star": True, "link": "https://career.rememberapp.co.kr/job/posting/360790"},
    {"company": "토스뱅크", "title": "Security Researcher (취약점진단·모의해킹)", "group": "fintech",
     "terms": ["연차 표기 없음", "서울", "지원자 93"],
     "due": "상시 · 12/13 게시",
     "note": "★ Security Red Team · 인프라(서버·네트워크·DBMS) 취약점 진단, 전자금융기반시설·주요정보통신기반시설 취약점 분석·평가, 자체 진단 도구 개발(Python/Django·Shell) · 결은 진단·모의해킹 쪽이라 클라우드 SA 경력과 부분 일치",
     "star": True, "link": "https://www.linkedin.com/jobs/view/4439985035"},
    {"company": "토스증권", "title": "IDC Infrastructure Engineer (Network & System)", "group": "fintech",
     "terms": ["네트워크 5년+", "IDC 상주", "경계"],
     "due": "상시 · 12/13 게시",
     "note": "경계 Spinc-Leaf·NIC·광모듈 등 IDC 네트워크 HW 아키텍처 중심이고 'IDC 등 대규모 인프라 5년 이상' 요건 → 4년 9개월로 2.5개월 부족 · 주 근무지가 데이터센터, 클라우드 비중 낮음 · 지원자 82",
     "star": False, "link": "https://www.linkedin.com/jobs/view/4429364048"},
]
urgent = [
    {"company": "시큐아이", "title": "보안컨설팅", "terms": ["5년+", "용인", "23:00"],
     "due": "오늘 마감", "dueDate": "2026-12-14",
     "link": "https://career.rememberapp.co.kr/job/posting/358356"},
    {"company": "롯데이노베이트", "title": "보안 3건 — SOC운영·CERT분석·Security(칠성IS)", "terms": ["금천", "3건", "active"],
     "due": "오늘 마감", "dueDate": "2026-12-14",
     "link": "https://www.wanted.co.kr/wd/401809"},
    {"company": "카카오게임즈", "title": "게임보안 담당자", "terms": ["1년+", "분당", "리버싱"],
     "due": "내일 (D-1)", "dueDate": "2026-12-15",
     "link": "https://career.rememberapp.co.kr/job/posting/360263"},
    {"company": "지마켓", "title": "AX Engineer (FDE)", "terms": ["5~10년", "성수", "경계"],
     "due": "D-2 (12/16)", "dueDate": "2026-12-16",
     "link": "https://www.wanted.co.kr/wd/401343"},
    {"company": "카카오뱅크", "title": "ClickHouse 엔지니어", "terms": ["3년+", "판교", "active"],
     "due": "D-2 (12/16)", "dueDate": "2026-12-16",
     "link": "https://www.wanted.co.kr/wd/401358"},
    {"company": "LG유플러스", "title": "정보보안 컨설팅 및 제안", "terms": ["4년+", "강서", "충족"],
     "due": "D-2 (12/16) 23:00", "dueDate": "2026-12-16",
     "link": "https://career.rememberapp.co.kr/job/posting/359110"},
    {"company": "교원그룹", "title": "정보보안기획", "terms": ["4~12년", "종로", "충족"],
     "due": "D-2 (12/16) 23:00", "dueDate": "2026-12-16",
     "link": "https://career.rememberapp.co.kr/job/posting/360003"},
    {"company": "HD한국조선해양", "title": "AI 보안 거버넌스·보안관제·DevSecOps 4건", "terms": ["5년+", "분당", "4건"],
     "due": "D-3 (12/17)", "dueDate": "2026-12-17",
     "link": "https://career.rememberapp.co.kr/job/posting/358892"},
]
d['jobScan'] = {"scannedAt": "2026-12-14 10:00", "newCount": len(jobs), "urgentCount": len(urgent),
                "jobs": jobs, "urgent": urgent}

ev = {e['id']: e for e in d['events']}
ev.pop('e35', None)  # 12/13 마감 지난 일정 제거
ev['e22'].update({"title": "롯데이노베이트 보안 3건 마감",
                  "note": "오늘(D-0) · SOC운영 인프라·CERT분석·Security(칠성IS) · 원티드 401809·401808·401803 셋 다 active · 같은 3개 직무가 12/31 마감으로도 새로 올라옴(리멤버 360803·360787·360790)"})
ev['e44'].update({"note": "오늘(D-0) 23:00 · 5년+ 경계 · 용인 · 원문 '오늘 마감' 접수 중"})
ev['e36'].update({"note": "내일(D-1) 23:59 · 1년+ · 분당 · 리버스 엔지니어링(IDA/Ghidra) 직무라 적합도 낮음"})
ev['e14'].update({"note": "D-2 · FDE · 5~10년 · 성수 · 5년 요건 경계(4년 9개월)"})
ev['e20'].update({"note": "D-2 · 3년+ · 판교 · 금융권 · 원티드 active"})
ev['e24'].update({"note": "D-2 23:00 · 4년+ 요건 충족(4년 9개월) · 강서 · 원문 접수 중"})
ev['e28'].update({"note": "D-3 · 12/20 → 12/17로 단축 · AI 보안 거버넌스·보안관제·SDV OT·DevSecOps 4건 모두 접수 중"})
ev['e45'] = {"id": "e45", "date": "2026-12-31", "title": "롯데이노베이트 보안 3건 재공고 마감",
             "note": "3~6년 SOC운영 인프라 · 2~10년 취약점진단 · 2~10년 관제/CERT(교대) · 금천", "tag": "마감"}
ev['e46'] = {"id": "e46", "date": "2026-12-18", "title": "채널톡 CISO 지원 마감",
             "note": "12/18 23:30 · 사내 정보보호·개인정보보호 5년+ 경계 · 강남", "tag": "마감"}
d['events'] = sorted(ev.values(), key=lambda x: (x['date'], x['id']))

d['news'] = [
    {"tag": "날씨", "icon": "☁️", "title": "잠실 흐림 3~7°, 이슬비 가능성",
     "body": "잠실은 오늘 **흐림**에 최저 3°·최고 7°로 어제보다 쌀쌀해요. 낮 한때 **이슬비가 스칠 수 있으니** 우산 하나 챙기시는 게 좋아요. 공기는 아주 깨끗해요 — **송파구 PM10 5㎍/㎥·PM2.5 1㎍/㎥ '좋음'**.",
     "foot": "Apple Weather · AirKorea(송파구) · 잠실 12/14"},
    {"tag": "이직", "icon": "🟢", "title": "CJ올리브영 SRE — 요건 숫자 없이 경력 정면",
     "body": "오늘 새로 뜬 **CJ올리브영 SRE**(12/13 게시·지원자 200+)가 이번 주 가장 잘 맞아요. 연차 숫자 요건 없이 **AWS/GCP/OCI 구축·설계·운영, 클라우드-IDC 전용선 연동과 VPC·라우팅·VPN·Direct Connect 네트워크 아키텍처, DR 설계, 대규모 트래픽 모니터링·장애 대응**을 봐요. 우대는 컨테이너 오케스트레이션과 IaC예요. 함께 **롯데이노베이트 보안 3건이 12/31 마감으로 새로 올라왔어요**(SOC운영 인프라 3~6년·취약점진단 2~10년·관제/CERT 2~10년).",
     "foot": "12/14 10:00 스캔 · 리멤버 6 / 원티드 0 / 링크드인 28"},
    {"tag": "마감", "icon": "⏰", "title": "오늘 시큐아이 23:00·롯데이노베이트 3건, 12/16엔 4건",
     "body": "**오늘(D-0)** 시큐아이 보안컨설팅(5년+ 경계·23:00)과 롯데이노베이트 원티드 3건이 마감이에요. **12/16(D-2)** 에 지마켓 AX FDE(5~10년 경계)·카카오뱅크 ClickHouse(3년+)·**LG유플러스 정보보안 컨설팅(4년+ 충족)**·교원그룹 정보보안기획(4~12년) 4건이 몰려 있고, **12/17(D-3)** HD한국조선해양 4건이 있어요. 8건 모두 원문에서 접수 중인 걸 확인했어요.",
     "foot": "12/14 09:52~09:56 원문 마감일·공고 상태 확인"},
    {"tag": "이직", "icon": "🔍", "title": "경계로 정리한 3건 — 토스증권 IDC·채널톡 CISO·Anthropic",
     "body": "**토스증권 IDC Infrastructure Engineer**는 IDC 네트워크 HW 아키텍처 중심에 '대규모 인프라 5년 이상' 요건이라 2.5개월 부족으로 **경계**. **채널톡 CISO**는 5년+ 사내 정보보호 실무·ISMS 대응·팀 빌딩이라 리더십 트랙이고, **Anthropic Manager, Applied AI Architect**는 프리세일즈 조직 관리자 포지션이에요. **토스뱅크 Security Researcher**는 취약점 진단·모의해킹(Red Team)이라 결이 조금 달라요.",
     "foot": "12/14 링크드인 상세(429 재시도 포함)"}
]

json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('OK', d['updatedLabel'], d['jobScan']['newCount'], d['jobScan']['urgentCount'], len(d['events']), len(d['news']))
