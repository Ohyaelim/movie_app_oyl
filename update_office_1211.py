import json, collections

P = 'office/data.json'
d = json.load(open(P), object_pairs_hook=collections.OrderedDict)

d['updated'] = '2026-12-11T10:00:00+09:00'
d['updatedLabel'] = '12.11 10:00'

# ---------- jobScan ----------
js = d['jobScan']
js['scannedAt'] = '2026-12-11 09:58'
js['newCount'] = 12
js['urgentCount'] = 9

js['jobs'] = [
 {"company": "코웨이", "title": "클라우드 보안 운영 담당 (경력)", "group": "enterprise",
  "terms": ["2년+", "구로", "AWS 보안 운영"], "due": "~12/27", 
  "note": "★★ AWS/GCP 보안 운영·IAM·VPC·보안그룹·로깅 + Python으로 탐지·알림·차단·설정 교정 자동화 — 경력 정면 일치, 요건도 여유",
  "star": True, "link": "https://career.rememberapp.co.kr/job/posting/360519"},
 {"company": "Anthropic", "title": "[Seoul] Applied AI Architect, Cyber", "group": "vendor",
  "terms": ["서울", "AI 보안", "연차 요건 없음"], "due": "상시 · 12/10 게시",
  "note": "★★ 지원자 25명 미만 · 금융·보험·헬스케어·반도체 고객의 사이버보안 오버레이 전문가 · AI Agent 보안 스캐너 경험과 CISO 대화가 그대로 쓰임",
  "star": True, "link": "https://www.linkedin.com/jobs/view/4500699127"},
 {"company": "핀다", "title": "인프라 엔지니어", "group": "enterprise",
  "terms": ["3~20년", "강남", "EKS·Terraform"], "due": "상시 · 12/10 게시",
  "note": "★★ VPC·EC2·EKS·RDS·IAM, Terraform IaC, Python/Bash 자동화, 장애 원인 분석·문서화",
  "star": True, "link": "https://career.rememberapp.co.kr/job/posting/360428"},
 {"company": "SK inc.(AX)", "title": "AI Security 전문가", "group": "enterprise",
  "terms": ["5년+", "분당", "~2027-01-28"], "due": "~2027-01-28",
  "note": "★ 요건 5년은 2.5개월 경계 · SK 보안 아키텍트·CERT와 별개 포지션",
  "star": True, "link": "https://www.wanted.co.kr/wd/402877"},
 {"company": "에이블리코퍼레이션", "title": "보안 엔지니어", "group": "enterprise",
  "terms": ["5년+", "서초", "클라우드 보안"], "due": "상시 · 12/10 게시",
  "note": "★ 퍼블릭 클라우드 보안 위험 발굴·보호조치 설계 · 접근통제·네트워크·로그·모니터링 중 2개 이상",
  "star": True, "link": "https://career.rememberapp.co.kr/job/posting/360448"},
 {"company": "쿠팡", "title": "Staff Security Engineer (Platform Security)", "group": "enterprise",
  "terms": ["6~14년", "광진", "EKS·KMS·mTLS"], "due": "상시 · 12/10 게시",
  "note": "★ EKS·워크로드 ID·IaC 보안 아키텍처 리뷰, PKI/mTLS·KMS, K8s RBAC · AI Agent 보안 구조 우대 (요건 6년 경계)",
  "link": "https://www.linkedin.com/jobs/view/4499643444"},
 {"company": "쿤텍", "title": "보안 솔루션 엔지니어 (CrowdStrike / Zscaler)", "group": "vendor",
  "terms": ["3년+", "성남", "보안 SE"], "due": "상시 · 12/10 게시",
  "note": "★ Falcon·ZIA/ZPA 구축·운영, 고객사 기술지원 — 벤더 SE 전환 트랙",
  "link": "https://career.rememberapp.co.kr/job/posting/360457"},
 {"company": "Rimini Street", "title": "Sr. Solution Engineer – Security & Technology Solutions", "group": "vendor",
  "terms": ["시니어", "서울", "프리세일즈"], "due": "상시 · 12/11 게시",
  "note": "★ 서울 하이브리드 프리세일즈 SE · 지원자 25명 미만",
  "link": "https://www.linkedin.com/jobs/view/4501054514"},
 {"company": "Cato Networks", "title": "Sales Engineer (South Korea)", "group": "vendor",
  "terms": ["4년+", "서울", "SASE SE"], "due": "상시 · 12/11 게시",
  "note": "★ SSE/SASE 프리세일즈 · 지원자 25명 미만",
  "link": "https://www.linkedin.com/jobs/view/4482511451"},
 {"company": "IntroKR (대기업 계열)", "title": "AI Infrastructure Engineer", "group": "enterprise",
  "terms": ["경기", "GPU 클러스터", "K8s·Slurm"], "due": "상시 · 12/10 게시",
  "note": "수천 장 GPU 멀티 데이터센터 운영 · Linux·네트워크 트러블슈팅 · Prometheus·Terraform 우대",
  "link": "https://www.linkedin.com/jobs/view/4498381924"},
 {"company": "무하유", "title": "DevOps 엔지니어 (3년+)", "group": "enterprise",
  "terms": ["3년+", "성동", "EKS·FinOps"], "due": "~2027-01-08",
  "note": "★★ 12/08 마감 후 새 공고로 재개 · EKS/on-prem K8s·IaC·관제·FinOps 비용 최적화",
  "star": True, "link": "https://career.rememberapp.co.kr/job/posting/360068"},
 {"company": "카카오뱅크", "title": "네트워크 아키텍트", "group": "finance",
  "terms": ["5년+", "판교", "GSLB·L4/L7"], "due": "D-0 · 오늘 마감",
  "note": "원문 active·due 12/11 · 요건 5년 경계 · 금융권 네트워크 특화",
  "link": "https://www.wanted.co.kr/wd/400723"},
 {"company": "피에프씨테크놀로지스", "title": "DevOps · DevOps Lead · Security IR", "group": "enterprise",
  "terms": ["5년+ / 7년+ / 3년+"], "due": "D-0 · 오늘 23:59",
  "note": "원문 접수 중 · DevOps는 '또는 그에 준하는 역량' 문구 있음 · IR은 AWS 로그·SIEM·Python",
  "link": "https://career.rememberapp.co.kr/job/posting/319266"},
 {"company": "케이뱅크", "title": "SRE 엔지니어", "group": "finance",
  "terms": ["3~13년", "서울", "k8s 3년+"], "due": "D-2 · 12/13 23:30",
  "note": "접수 중 · k8s 버전 업그레이드 경험 필수 · Cilium/Istio·Observability",
  "link": "https://career.rememberapp.co.kr/job/posting/357218"},
 {"company": "오케이포스", "title": "사내 보안 및 IT 기획 담당자", "group": "enterprise",
  "terms": ["3~8년", "강남"], "due": "D-2 · 12/13",
  "note": "접수 중 · 사내 보안·IT 기획",
  "link": "https://www.wanted.co.kr/wd/400840"},
 {"company": "롯데이노베이트", "title": "보안 3건 (SOC운영 인프라·CERT분석·Security 칠성IS)", "group": "enterprise",
  "terms": ["금천", "원티드 401809·401808·401803"], "due": "D-3 · 12/14",
  "note": "접수 중 · 12/10 마감분(리멤버 4건)은 종료, 원티드 3건만 12/14까지",
  "link": "https://www.wanted.co.kr/wd/401809"},
]

js['urgent'] = [
 {"company": "카카오뱅크", "title": "네트워크 아키텍트", "terms": ["5년+", "판교", "GSLB·L4/L7"],
  "due": "D-0 · 오늘", "dueDate": "2026-12-11", "link": "https://www.wanted.co.kr/wd/400723"},
 {"company": "피에프씨테크놀로지스", "title": "DevOps Engineer", "terms": ["5년+", "서울"],
  "due": "D-0 · 오늘 23:59", "dueDate": "2026-12-11", "link": "https://career.rememberapp.co.kr/job/posting/319266"},
 {"company": "피에프씨테크놀로지스", "title": "DevOps Lead", "terms": ["7년+", "서울"],
  "due": "D-0 · 오늘 23:59", "dueDate": "2026-12-11", "link": "https://career.rememberapp.co.kr/job/posting/317327"},
 {"company": "피에프씨테크놀로지스", "title": "Security Engineer – Incident Response", "terms": ["3년+", "서울"],
  "due": "D-0 · 오늘 23:59", "dueDate": "2026-12-11", "link": "https://career.rememberapp.co.kr/job/posting/354312"},
 {"company": "케이뱅크", "title": "SRE 엔지니어", "terms": ["3~13년", "서울", "k8s 3년+"],
  "due": "D-2 · 12/13 23:30", "dueDate": "2026-12-13", "link": "https://career.rememberapp.co.kr/job/posting/357218"},
 {"company": "오케이포스", "title": "사내 보안 및 IT 기획", "terms": ["3~8년", "강남"],
  "due": "D-2 · 12/13", "dueDate": "2026-12-13", "link": "https://www.wanted.co.kr/wd/400840"},
 {"company": "롯데이노베이트", "title": "SOC운영 인프라운영", "terms": ["금천"],
  "due": "D-3 · 12/14", "dueDate": "2026-12-14", "link": "https://www.wanted.co.kr/wd/401809"},
 {"company": "롯데이노베이트", "title": "CERT분석", "terms": ["금천"],
  "due": "D-3 · 12/14", "dueDate": "2026-12-14", "link": "https://www.wanted.co.kr/wd/401808"},
 {"company": "롯데이노베이트", "title": "Security (칠성IS팀)", "terms": ["금천"],
  "due": "D-3 · 12/14", "dueDate": "2026-12-14", "link": "https://www.wanted.co.kr/wd/401803"},
]

# ---------- events ----------
drop = {'e27', 'e33', 'e34'}   # 12/10 지난 일정
events = [e for e in d['events'] if e['id'] not in drop]
by_id = {e['id']: e for e in events}

by_id['e12'].update({"title": "카카오뱅크 네트워크 아키텍트 마감 (오늘)",
                     "note": "D-0 · 5년+ · 판교 · 원문 active·due 12/11 · 라우팅·L4/L7·GSLB"})
by_id['e32'].update({"title": "피에프씨테크놀로지스 3건 마감 (오늘)",
                     "note": "D-0 23:59 · DevOps 5년+·DevOps Lead 7년+·Security IR 3년+ · 원문 접수 중"})
by_id['e13'].update({"title": "오늘 귀국 — 7C1202 11:55 나고야 T2 → 14:15 인천 T1",
                     "note": "11:00 체크아웃 · 13:40까지 탑승구 · 나고야 낮 11~18°·비 소식(강수 92%) · 인천 도착 후 15:00 이후 네이버페이 2만 원"})
by_id['e35'].update({"note": "D-2 · 케이뱅크 3~13년 23:30(k8s 3년+ 필수) · 오케이포스 3~8년 사내 보안·IT 기획"})

events += [
 {"id": "e38", "date": "2026-12-27", "title": "코웨이 클라우드 보안 운영 마감", "note": "2년+ · 구로 · AWS IAM·VPC·로깅 + Python 자동화 · 요건 여유", "tag": "마감"},
 {"id": "e39", "date": "2027-01-08", "title": "무하유 DevOps 재공고 마감", "note": "3년+ · 성동 · EKS/on-prem K8s·IaC·FinOps", "tag": "마감"},
 {"id": "e40", "date": "2027-01-28", "title": "SK inc.(AX) AI Security 마감", "note": "5년+ 경계 · 분당", "tag": "마감"},
]
events.sort(key=lambda e: (e['date'], e['id']))
d['events'] = events

# ---------- trip ----------
for f in d['trip']['facts']:
    if f['k'].startswith('12.11'):
        f['v'] = "오늘 귀국 · 제주항공 7C1202 11:55 나고야 T2 → 14:15 인천 T1 · 11:00 체크아웃 · 나고야 낮 11~18°·비 소식(강수 92%)"

# ---------- news ----------
d['news'] = [
 {"tag": "날씨", "icon": "⛅",
  "title": "잠실 구름 조금 3~8°, 미세먼지 좋음",
  "body": "잠실은 오늘 **구름 조금(낮 강수확률 0%)**, 최고 8°·최저 3°로 어제보다 덜 춥고 바람은 약해요. **미세먼지 PM2.5 6㎍/㎥ '좋음'**(송파구 측정소 09:00). 나고야는 지금 15° 구름 조금, 낮 11~18°지만 **하루 강수확률 92%**로 비 소식이 있어요.",
  "foot": "Apple Weather · AirKorea(송파구) · 잠실/나고야 12/11"},
 {"tag": "여행", "icon": "✈️",
  "title": "오늘 귀국 — 7C1202 11:55, 11:00 체크아웃",
  "body": "**제주항공 7C1202, 11:55 나고야 T2 출발 → 14:15 인천 T1 도착**. 11:00 체크아웃이니 10:20엔 숙소를 나서는 게 안전해요. 나고야 오전은 15°·구름 조금이지만 하루 비 소식(92%)이 있어 우산을 챙기고, 공항 가는 길 여유를 두세요. **인천 도착 뒤 15:00 이후 담양 고향사랑 네이버페이 2만 원이 순차 지급**됩니다.",
  "foot": "Apple Weather · 나고야 12/11"},
 {"tag": "이직", "icon": "🏢",
  "title": "코웨이 클라우드 보안 · Anthropic AI Cyber · 핀다 인프라",
  "body": "오늘 새로 뜬 공고 중 **코웨이 클라우드 보안 운영(2년+·~12/27·AWS IAM/VPC/로깅+Python 자동화)**, **Anthropic [Seoul] Applied AI Architect, Cyber(연차 요건 없음·지원자 25명 미만)**, **핀다 인프라 엔지니어(3~20년·EKS/Terraform)** 가 눈에 띄어요. 벤더 SE로는 **쿤텍 CrowdStrike/Zscaler·Rimini Street·Cato Networks**가 신규예요.",
  "foot": "12/11 09:58 스캔 · 리멤버 28 / 원티드 194 / 링크드인 36"},
 {"tag": "마감", "icon": "⏰",
  "title": "오늘 카카오뱅크 네트워크·피에프씨 3건",
  "body": "**카카오뱅크 네트워크 아키텍트(5년+)**와 **피에프씨테크놀로지스 3건(23:59)**이 오늘 마감이고 넷 다 원문에서 접수 중이에요. 어제 마감한 **준아이앤씨·시큐리티인사이드·롯데이노베이트 4건은 '마감된 공고'로 종료** 처리했어요. 12/13은 케이뱅크 SRE·오케이포스, 12/14는 롯데이노베이트 3건입니다.",
  "foot": "12/11 09:52~10:05 원문 마감일 확인"},
]

d['career']['applications'] = d['career'].get('applications', [])

json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('events', len(d['events']), 'jobs', len(js['jobs']), 'urgent', len(js['urgent']))
