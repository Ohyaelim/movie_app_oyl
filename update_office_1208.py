import json, collections

P = 'office/data.json'
d = json.load(open(P), object_pairs_hook=collections.OrderedDict)

d['updated'] = '2026-12-08T10:00:00+09:00'
d['updatedLabel'] = '12.08 10:00'

# --- trip ---
d['trip']['facts'] = [
 {"k": "12.08 (화)", "v": "인천 T1 09:10 → 센트레아 10:55 · 히다 13호 14:48 → 게로 온천(카와카미야 카수이테이 1박)"},
 {"k": "12.09 (수)", "v": "게로 11:00 체크아웃 · 히다 8호 12:22 → 나고야 14:04 · 나루야 본점 14:30 · 토끼신사 · 로바타 20:00"},
 {"k": "12.10 (목)", "v": "시라카와고 당일치기 · 비 예보 88%"},
 {"k": "12.11 (금)", "v": "여행 마지막 날 · 나고야 → 인천 귀국"},
]

# --- jobScan ---
js = d['jobScan']
js['scannedAt'] = '2026-12-08 09:55'
js['newCount'] = 13
js['urgentCount'] = 7

js['jobs'] = [
 {"company": "Toss", "title": "DevOps Engineer", "group": "finance",
  "terms": ["서울", "DevOps", "요건 미확인"], "due": "상시 · 12/07 게시",
  "note": "★ 어제 새로 올라온 공고 · 토스 DevOps 트랙 (링크드인 상세 429로 연차·JD 미확인)",
  "star": True, "link": "https://www.linkedin.com/jobs/view/4498421042"},
 {"company": "Toss", "title": "Site Reliability Engineer (SRE Team)", "group": "finance",
  "terms": ["서울", "SRE", "요건 미확인"], "due": "상시 · 12/07 게시",
  "note": "★ 토스 SRE 팀 신규 공고 · 상세 미확인",
  "star": True, "link": "https://www.linkedin.com/jobs/view/4498400917"},
 {"company": "TVING", "title": "DevOps/SRE Engineer (경력)", "group": "enterprise",
  "terms": ["서울", "DevOps·SRE", "요건 미확인"], "due": "상시 · 12/07 게시",
  "note": "★ 티빙 DevOps/SRE 경력채용 · 미디어 플랫폼 인프라 · 상세 미확인",
  "star": True, "link": "https://www.linkedin.com/jobs/view/4498049142"},
 {"company": "Toss", "title": "Security Engineer (클라우드 보안)", "group": "finance",
  "terms": ["5년 이상", "서울", "AWS/GCP/Azure 보안 아키텍처"], "due": "상시 · 12/07 게시",
  "note": "★ 14시간 전 · 지원자 25명 미만 · IAM·WAF·KMS·GuardDuty·Control Tower·SCP, Python/Terraform 자동화, K8s 보안 우대 · 5년 요건 약 2.5개월 부족",
  "star": True, "link": "https://www.linkedin.com/jobs/view/4498422028"},
 {"company": "Toss", "title": "Security Engineer (네트워크 보안)", "group": "finance",
  "terms": ["3년+", "서울", "F/W·WAF·SASE·ZTNA"], "due": "상시 · 12/07 게시",
  "note": "★ 14시간 전 · 25명 미만 · 기업 보안 실무 3년 이상이라 요건 충족 · 네트워크 보안 솔루션 구축·운영 특화",
  "star": True, "link": "https://www.linkedin.com/jobs/view/4498406666"},
 {"company": "카카오페이증권", "title": "VulnOps 담당자 (시니어)", "group": "finance",
  "terms": ["5년+", "성남", "취약점 재현·자동화"], "due": "상시 · 12/07 게시",
  "note": "★ 22시간 전 · 25명 미만 · VulnOps 파이프라인 자동화·PoC 검증 · Python/API 자동화 · 금융권 신규 · 5년 요건 경계",
  "star": True, "link": "https://www.linkedin.com/jobs/view/4499205676"},
 {"company": "인핸스", "title": "Infra Field Engineer", "group": "enterprise",
  "terms": ["3년+", "서울", "인프라 FE"], "due": "상시 · 12/07 등록",
  "note": "★ 경력 하한 3년으로 낮음 · 고객사 인프라 구축·기술지원",
  "star": True, "link": "https://career.rememberapp.co.kr/job/posting/359542"},
 {"company": "크몽", "title": "정보보안 담당자 (5년 이상)", "group": "enterprise",
  "terms": ["5~8년", "서초", "ISMS·취약점·보안성 검토"], "due": "~12/20",
  "note": "★ AWS 이해 우대 · 인증 대응·취약점 점검·보안성 검토 중 하나 이상 실무",
  "star": True, "link": "https://career.rememberapp.co.kr/job/posting/359560"},
 {"company": "카디오엑스", "title": "Forward Deployed Engineer", "group": "enterprise",
  "terms": ["5년+", "강남", "FDE"], "due": "상시 · 12/07 등록",
  "note": "★ 의료 AI FDE · 고객사 배포·기술 리드",
  "star": True, "link": "https://career.rememberapp.co.kr/job/posting/359694"},
 {"company": "무하유", "title": "DevOps 엔지니어 (3년 이상)", "group": "enterprise",
  "terms": ["3년+", "성동", "EKS·FinOps"], "due": "오늘 12/08 마감 (D-0)",
  "note": "★★ EKS/AWS·on-prem K8s·IaC·SLI/SLO·FinOps · 경력 정면 일치 · 원문 '오늘 마감·간편 지원하기' 접수 중",
  "star": True, "link": "https://career.rememberapp.co.kr/job/posting/353319"},
 {"company": "푸본현대생명", "title": "정보보안팀 (보안 관리 운영)", "group": "finance",
  "terms": ["4~8년", "영등포", "보험권"], "due": "오늘 12/08 마감 (D-0)",
  "note": "★ 보험권 · 4년 이상 요건 충족 · 오늘 마감 접수 중",
  "star": True, "link": "https://career.rememberapp.co.kr/job/posting/356715"},
 {"company": "푸본현대생명", "title": "정보보안팀 (보안 기획)", "group": "finance",
  "terms": ["5~10년", "영등포", "전자금융 규제"], "due": "오늘 12/08 마감 (D-0)",
  "note": "전자금융 취약점 분석·규제 대응 · 5년 요건에 약 2.5개월 부족",
  "link": "https://career.rememberapp.co.kr/job/posting/356718"},
 {"company": "유니코써치(대기업 계열사)", "title": "Security Engineer", "group": "enterprise",
  "terms": ["5~10년", "분당", "AWS 보안 운영"], "due": "~12/09 (D-1)",
  "note": "Network Firewall·WAF·GuardDuty·Terraform 코드화 · 5년 요건 경계 · D-1 접수 중",
  "link": "https://career.rememberapp.co.kr/job/posting/352922"},
 {"company": "유니코써치(대기업 계열사)", "title": "클라우드 설계/구축 엔지니어", "group": "enterprise",
  "terms": ["5~10년", "중구", "Landing Zone"], "due": "~12/09 (D-1)",
  "note": "Landing Zone·계정 체계·마이그레이션 설계·비용/권한 거버넌스 · D-1 접수 중",
  "link": "https://career.rememberapp.co.kr/job/posting/320553"},
 {"company": "준아이앤씨", "title": "Kubernetes & Cloud-Native PaaS 컨설팅 리드", "group": "enterprise",
  "terms": ["5년+", "송파", "K8s·PaaS"], "due": "~12/10 (D-2)",
  "note": "Nutanix Premier 파트너 · K8s 플랫폼 컨설팅 리드 · 5년 요건 경계",
  "link": "https://career.rememberapp.co.kr/job/posting/357570"},
 {"company": "카카오뱅크", "title": "네트워크 아키텍트", "group": "finance",
  "terms": ["5년+", "판교", "라우팅·L4/L7·GSLB"], "due": "~12/11 (D-3)",
  "note": "★ 금융권 · 트래픽 엔지니어링·로드밸런싱 구축·운영 · 5년 요건 경계",
  "star": True, "link": "https://www.wanted.co.kr/wd/400723"},
 {"company": "엘리스", "title": "보안 GRC 매니저", "group": "enterprise",
  "terms": ["정보보호 5년+", "강남", "ISMS-P·CSAP"], "due": "상시 · 12/08 확인",
  "note": "표기 3~15년이나 본문 요건은 정보보호 경력 5년 이상 · 인증 취득·사후관리 실무",
  "link": "https://www.wanted.co.kr/wd/402218"},
 {"company": "엘리스", "title": "엔드포인트 보안 엔지니어", "group": "enterprise",
  "terms": ["3년+", "강남", "M365 보안·EDR"], "due": "상시 · 12/08 확인",
  "note": "Intune·Defender·Entra ID 정책 설계·운영 · 보안 인프라 운영 3년 이상",
  "link": "https://www.wanted.co.kr/wd/402217"},
 {"company": "인포그랩", "title": "DevOps 엔지니어 (금융권 CI/CD 플랫폼, 계약직)", "group": "enterprise",
  "terms": ["3년+", "분당", "GitLab CI/CD"], "due": "~2027-01-03",
  "note": "GitLab Self-Managed 운영·Runner·Pipeline 설계 · 계약직",
  "link": "https://career.rememberapp.co.kr/job/posting/359565"},
 {"company": "퓨리오사에이아이", "title": "Site Reliability Engineer", "group": "enterprise",
  "terms": ["연차 표기 없음", "강남", "SRE·K8s"], "due": "상시 · 12/04 게시",
  "note": "★ AI 반도체 유니콘 · bare-metal K8s·SLI/SLO·관측성·자동화",
  "star": True, "link": "https://career.rememberapp.co.kr/job/posting/359255"},
 {"company": "토스뱅크", "title": "DevOps Engineer", "group": "finance",
  "terms": ["서울", "K8s·Istio"], "due": "상시 · 12/07 안내",
  "note": "K8s/Istio 클러스터 운영·빌드배포 자동화·모니터링·보안·규제 준수",
  "link": "https://www.linkedin.com/jobs/view/4464863534"},
]

js['urgent'] = [
 {"company": "무하유", "title": "DevOps 엔지니어", "terms": ["3년+", "EKS·FinOps"],
  "due": "D-0 · 오늘 마감", "dueDate": "2026-12-08",
  "link": "https://career.rememberapp.co.kr/job/posting/353319"},
 {"company": "푸본현대생명", "title": "정보보안팀 (보안 관리 운영)", "terms": ["4~8년", "보험권"],
  "due": "D-0 · 오늘 마감", "dueDate": "2026-12-08",
  "link": "https://career.rememberapp.co.kr/job/posting/356715"},
 {"company": "푸본현대생명", "title": "정보보안팀 (보안 기획)", "terms": ["5~10년", "전자금융"],
  "due": "D-0 · 오늘 마감", "dueDate": "2026-12-08",
  "link": "https://career.rememberapp.co.kr/job/posting/356718"},
 {"company": "유니코써치(대기업 계열사)", "title": "Security Engineer", "terms": ["5~10년", "분당"],
  "due": "D-1", "dueDate": "2026-12-09",
  "link": "https://career.rememberapp.co.kr/job/posting/352922"},
 {"company": "유니코써치(대기업 계열사)", "title": "클라우드 설계/구축", "terms": ["5~10년", "Landing Zone"],
  "due": "D-1", "dueDate": "2026-12-09",
  "link": "https://career.rememberapp.co.kr/job/posting/320553"},
 {"company": "준아이앤씨", "title": "K8s PaaS 컨설팅 리드", "terms": ["5년+", "송파"],
  "due": "D-2", "dueDate": "2026-12-10",
  "link": "https://career.rememberapp.co.kr/job/posting/357570"},
 {"company": "카카오뱅크", "title": "네트워크 아키텍트", "terms": ["5년+", "판교"],
  "due": "D-3", "dueDate": "2026-12-11",
  "link": "https://www.wanted.co.kr/wd/400723"},
]

# --- events ---
ev = {e['id']: e for e in d['events']}
ev['e08'].update({"title": "나고야·게로 출국 (오늘)",
                  "note": "12/8 인천 T1 09:10 → 10:55 센트레아 · 히다 13호 14:48 → 게로 온천(카와카미야 카수이테이 1박)"})
ev['e26'].update({"title": "무하유 DevOps·푸본현대생명 보안 2건 마감 (오늘)",
                  "note": "오늘 마감 · 무하유 3년+·EKS/FinOps · 푸본현대생명 영등포 2건 원문 접수 중 확인"})
ev['e27'].update({"note": "D-1 · 대기업 계열사 · 5~10년 · AWS 보안 운영/Landing Zone · 원문 접수 중"})
ev['e10'].update({"note": "D-2 · K8s & Cloud-Native PaaS 컨설팅 리드 · 5년+ · 송파 · 원문 접수 중"})
ev['e12'].update({"note": "D-3 · 5년+ · 판교 · 라우팅·L4/L7·GSLB · 원문 '관련 업무 경력 5년 이상'"})
if 'e30' not in ev:
    d['events'].append({"id": "e30", "date": "2026-12-20", "title": "크몽 정보보안 담당자 마감",
                        "note": "5~8년 · 서초 · ISMS 대응·취약점 점검·보안성 검토 · 신규"})
d['events'].sort(key=lambda e: (e['date'], e['id']))

# --- news ---
d['news'] = [
 {"tag": "날씨", "icon": "🌧️",
  "title": "잠실 비, 7~8° · 강수 100%",
  "body": "오전부터 비가 내리고 오후 3시쯤 이슬비로 약해져요(강수확률 100%). 바람은 북쪽 8km/h, 미세먼지 PM2.5는 '좋음'이에요. 오늘 나고야는 낮 21°로 포근하지만 오후부터 비(강수 98%)예요.",
  "foot": "AirKorea 송파구 · 최고 8° / 최저 7° · 강수 100%"},
 {"tag": "여행", "icon": "✈️",
  "title": "오늘 출국 — 나고야 21°·오후 비",
  "body": "12/8 인천 T1 09:10 출발이에요. **나고야는 낮 21°까지 올라 한국보다 13°쯤 따뜻해요** — 겉옷은 얇게, 우산은 필수예요. 12/9 게로→나고야는 17°/10° 이슬비, 12/10 시라카와고는 비 확률 88%라 방수 신발을 챙기는 게 좋아요.",
  "foot": "Apple Weather · 나고야 12/08~12/10"},
 {"tag": "이직", "icon": "🏢",
  "title": "Toss DevOps·SRE, TVING DevOps/SRE 신규",
  "body": "링크드인에 **Toss DevOps·SRE**, **Toss 보안(클라우드·네트워크)**, **TVING DevOps/SRE**, **토스인컴 DevOps**, **카카오페이증권 VulnOps**가 새로 올라왔어요. 리멤버에서는 **인핸스 Infra Field Engineer**(3년+)와 **크몽 정보보안**(5~8년·~12/20)이 눈에 띄어요.",
  "foot": "12/08 10:15 스캔 · 리멤버 10 / 원티드 181 / 링크드인 39"},
 {"tag": "마감", "icon": "⏰",
  "title": "오늘 3건 마감 — 무하유·푸본현대생명",
  "body": "**무하유 DevOps**(3년+·EKS·FinOps)와 **푸본현대생명 보안 관리 운영**(4~8년)·**보안 기획**(5~10년)이 오늘 마감이에요. 셋 다 원문에 '오늘 마감·간편 지원하기'로 접수 중인 걸 확인했어요. 이어 유니코써치 2건이 내일(D-1) 마감이에요.",
  "foot": "12/08 09:53 원문 마감일 확인"},
]

# --- career ---
for a in d['career']['applications']:
    if a['company'] == '카카오뱅크':
        a['note'] = '서류 발표 12/02 예정이었으나 12/08 06:14 현재까지 미게시 유지 — 마이페이지 확인 필요'

json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('OK', d['updatedLabel'], js['newCount'], js['urgentCount'], len(js['jobs']), len(js['urgent']), len(d['events']))
