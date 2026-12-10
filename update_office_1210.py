import json, collections

P = 'office/data.json'
d = json.load(open(P), object_pairs_hook=collections.OrderedDict)

d['updated'] = '2026-12-10T10:00:00+09:00'
d['updatedLabel'] = '12.10 10:00'

# --- trip ---
d['trip']['facts'] = [
 {"k": "12.08 (화)", "v": "인천 T1 09:10 → 센트레아 10:55 · 히다 13호 14:48 → 게로 온천(카와카미야 카수이테이 1박)"},
 {"k": "12.09 (수)", "v": "게로 11:00 체크아웃 · 히다 8호 12:22 → 나고야 14:04 · 마루야 본점 · 토끼신사 · 로바타 20:00"},
 {"k": "12.10 (목)", "v": "시라카와고 당일치기 · 저녁 7시경 나고야 복귀 · 오후 비(강수 96%)"},
 {"k": "12.11 (금)", "v": "제주항공 7C1202 11:55 나고야 T2 → 14:15 인천 T1 · 11:00 체크아웃"},
]

# --- jobScan ---
js = d['jobScan']
js['scannedAt'] = '2026-12-10 09:55'
js['newCount'] = 16
js['urgentCount'] = 9

js['jobs'] = [
 {"company": "OpenAI", "title": "Deployment Lead (DL), FDE - Seoul", "group": "vendor",
  "terms": ["서울", "FDE·딜리버리 리드", "요건 미확인"], "due": "상시 · 12/10 게시",
  "note": "★★ 한국 첫 founding DL · 엔터프라이즈 AI 배포 리드(임원 협의→프로토타입→확산) · 지원자 143명",
  "star": True, "link": "https://www.linkedin.com/jobs/view/4490856484"},
 {"company": "OpenAI", "title": "Applied AI Architect", "group": "vendor",
  "terms": ["서울", "AI 아키텍트", "요건 미확인"], "due": "상시 · 12/10 게시",
  "note": "★★ ChatGPT Enterprise·API·Codex 기술 총괄 · 지원자 200+ · 영문 이력서 필요",
  "star": True, "link": "https://www.linkedin.com/jobs/view/4429651249"},
 {"company": "Akamai", "title": "Senior Enterprise Security Architect, API Security", "group": "vendor",
  "terms": ["서울·인천", "API 보안 SE", "지원자 25명 미만"], "due": "상시 · 12/10 게시",
  "note": "★★ 기술영업 수명주기 오너 · 디스커버리·솔루션 설계·데모 · 경쟁 가장 낮음",
  "star": True, "link": "https://www.linkedin.com/jobs/view/4484023952"},
 {"company": "Microsoft", "title": "Security Researcher", "group": "vendor",
  "terms": ["학사+4년", "서울 종로", "취약점 연구"], "due": "상시 · 12/10 확인",
  "note": "★★ MS 제품·클라우드·OSS 취약점 연구 + AI 자동화 · 학사+4년 요건 충족",
  "star": True, "link": "https://www.wanted.co.kr/wd/402624"},
 {"company": "무하유", "title": "DevOps 엔지니어 (전문연구요원 가능)", "group": "enterprise",
  "terms": ["3년+", "성동", "EKS·FinOps"], "due": "~2027-01-08",
  "note": "★★ 12/08 마감 후 새 ID로 재공고 · EKS·on-prem K8s·IaC·FinOps 경력 정면 일치",
  "star": True, "link": "https://career.rememberapp.co.kr/job/posting/360068"},
 {"company": "수퍼게이트", "title": "클라우드 플랫폼 엔지니어", "group": "enterprise",
  "terms": ["3년+", "강남", "CMP·K8s·GPU"], "due": "~12/21",
  "note": "★ 클라우드 관리 플랫폼 백엔드·배포 자동화·AI/GPU 인프라 최적화",
  "star": True, "link": "https://www.wanted.co.kr/wd/402515"},
 {"company": "피아스페이스", "title": "기술 보안 엔지니어", "group": "enterprise",
  "terms": ["3년+", "서초", "AI 인프라 보안"], "due": "상시 · 12/10 확인",
  "note": "★ 계정·네트워크·클라우드 보안 체계 설계 · VPN/FW/IAM·ISMS-P",
  "star": True, "link": "https://www.wanted.co.kr/wd/402522"},
 {"company": "Snowflake", "title": "Senior Solutions Engineer", "group": "vendor",
  "terms": ["서울", "엔터프라이즈 SE", "지원자 25명 미만"], "due": "상시 · 12/09 게시",
  "note": "★ 삼성전자·하이테크 고객 기술 리드 SE",
  "star": True, "link": "https://www.linkedin.com/jobs/view/4500236329"},
 {"company": "Snowflake", "title": "Solution Engineer, DNB and Commercial", "group": "vendor",
  "terms": ["서울", "커머스 SE"], "due": "상시 · 12/09 게시",
  "note": "커머스·디지털 네이티브 고객 SE",
  "link": "https://www.linkedin.com/jobs/view/4500229601"},
 {"company": "토스뱅크", "title": "Security Engineer (시스템 보안)", "group": "finance",
  "terms": ["서울", "단말·시스템 보안", "지원자 41명"], "due": "상시 · 12/10 게시",
  "note": "System Security Team · 단말·시스템 보안 운영 · 요건 본문 미확인",
  "link": "https://www.linkedin.com/jobs/view/4429363056"},
 {"company": "토스증권", "title": "Security Audit Manager", "group": "finance",
  "terms": ["서울", "ISMS·기술 감사"], "due": "상시 · 12/09 게시",
  "note": "보안 자체감사 — ISMS 인증·기술 점검 트랙",
  "link": "https://www.linkedin.com/jobs/view/4429359072"},
 {"company": "신성통상", "title": "굿웨어몰 클라우드 운영 엔지니어", "group": "enterprise",
  "terms": ["2~7년", "강동", "클라우드 운영"], "due": "~12/20",
  "note": "패션 커머스 클라우드 운영 · 연차 여유",
  "link": "https://career.rememberapp.co.kr/job/posting/360243"},
 {"company": "BCG X", "title": "(Senior) Forward Deployed AI Engineer", "group": "vendor",
  "terms": ["서울", "AI FDE"], "due": "상시 · 12/09 게시",
  "note": "컨설팅 AI FDE · 상세 미확인",
  "link": "https://www.linkedin.com/jobs/view/4500208256"},
 {"company": "카카오게임즈", "title": "게임보안 담당자", "group": "enterprise",
  "terms": ["1년+", "분당", "게임 보안"], "due": "~12/15",
  "note": "게임 보안 · 연차 하한 낮음",
  "link": "https://career.rememberapp.co.kr/job/posting/360263"},
 {"company": "뷰티셀렉션", "title": "[AX Dept] FDE - Data Engineer / FDPM", "group": "enterprise",
  "terms": ["3년+", "강남", "AI 전환 FDE"], "due": "상시 · 12/10 확인",
  "note": "데이터·제품 FDE 2건 · 프론트·백엔드 FDE는 개발 직무로 제외",
  "link": "https://career.rememberapp.co.kr/job/posting/360298"},
 {"company": "IBM", "title": "Security Specialist – Industrial OT Service", "group": "vendor",
  "terms": ["서울", "OT 보안"], "due": "상시 · 12/09 게시",
  "note": "산업제어 OT 보안 — 결은 다르지만 참고",
  "link": "https://www.linkedin.com/jobs/view/4500243100"},
]

js['urgent'] = [
 {"company": "준아이앤씨", "title": "K8s & Cloud-Native PaaS 컨설팅 리드", "terms": ["3년+", "송파", "K8s PaaS"],
  "due": "D-0 · 오늘 23:30", "dueDate": "2026-12-10",
  "link": "https://career.rememberapp.co.kr/job/posting/357570"},
 {"company": "시큐리티인사이드", "title": "정보보호 인증 컨설턴트 (해외PM/국내외PL)", "terms": ["인증 컨설팅", "서울"],
  "due": "D-0 · 오늘 23:59", "dueDate": "2026-12-10",
  "link": "https://career.rememberapp.co.kr/job/posting/340369"},
 {"company": "롯데이노베이트", "title": "취약점진단 PM (보안컨설팅팀)", "terms": ["7~10년", "금천"],
  "due": "D-0 · 오늘 마감", "dueDate": "2026-12-10",
  "link": "https://career.rememberapp.co.kr/job/posting/357561"},
 {"company": "롯데이노베이트", "title": "SOC 운영 인프라 운영", "terms": ["3~6년", "금천"],
  "due": "D-0 · 오늘 마감", "dueDate": "2026-12-10",
  "link": "https://career.rememberapp.co.kr/job/posting/357545"},
 {"company": "카카오뱅크", "title": "네트워크 아키텍트", "terms": ["5년+", "판교", "GSLB·L4/L7"],
  "due": "D-1 · 12/11", "dueDate": "2026-12-11",
  "link": "https://www.wanted.co.kr/wd/400723"},
 {"company": "피에프씨테크놀로지스", "title": "DevOps Engineer · DevOps Lead", "terms": ["경력", "서울"],
  "due": "D-1 · 12/11 23:59", "dueDate": "2026-12-11",
  "link": "https://career.rememberapp.co.kr/job/posting/319266"},
 {"company": "피에프씨테크놀로지스", "title": "Security Engineer – Incident Response", "terms": ["경력", "서울"],
  "due": "D-1 · 12/11 23:59", "dueDate": "2026-12-11",
  "link": "https://career.rememberapp.co.kr/job/posting/354312"},
 {"company": "케이뱅크", "title": "SRE 엔지니어", "terms": ["3~13년", "서울"],
  "due": "D-3 · 12/13 23:30", "dueDate": "2026-12-13",
  "link": "https://career.rememberapp.co.kr/job/posting/357218"},
 {"company": "오케이포스", "title": "사내 보안 및 IT 기획 담당자", "terms": ["3~8년", "강남"],
  "due": "D-3 · 12/13", "dueDate": "2026-12-13",
  "link": "https://www.wanted.co.kr/wd/400840"},
]

# --- events ---
drop = {'e09', 'e31', 'e10'}   # 12/09 지난 일정 · 12/10 중복(준아이앤씨)
d['events'] = [e for e in d['events'] if e['id'] not in drop]
ev = {e['id']: e for e in d['events']}

ev['e27'].update({"title": "준아이앤씨 · 시큐리티인사이드 마감 (오늘)",
                  "note": "D-0 · K8s PaaS 컨설팅 리드(송파·요건 3년 이상)·인증 컨설턴트 · 원문 접수 중"})
ev['e12'].update({"note": "D-1 · 5년+ · 판교 · 라우팅·L4/L7·GSLB · 원문 '관련 업무 경력 5년 이상'"})
ev['e32'].update({"note": "D-1 23:59 · DevOps·DevOps Lead·침해사고 대응 · 원문 접수 중"})
ev['e13'].update({"note": "제주항공 7C1202 11:55 나고야 T2 → 14:15 인천 T1 · 11:00 체크아웃 · 나고야 12/11 낮 18°"})
ev['e22'].update({"note": "SOC운영 인프라·CERT분석·Security(칠성IS) · 원티드 401809·401808·401803"})

d['events'] += [
 {"id": "e33", "date": "2026-12-10", "title": "시라카와고 당일치기 (오늘)",
  "note": "저녁 7시경 나고야 복귀 · 낮 10°·오후 비(강수 96%) · 우산·방수 신발", "tag": "여행"},
 {"id": "e34", "date": "2026-12-10", "title": "롯데이노베이트 보안 4건 마감 (오늘)",
  "note": "취약점진단 PM·SOC 인프라·취약점진단 수행·CERT분석 · 원문 접수 중", "tag": "마감"},
 {"id": "e35", "date": "2026-12-13", "title": "케이뱅크 SRE · 오케이포스 마감",
  "note": "케이뱅크 3~13년 23:30 · 오케이포스 3~8년 사내 보안·IT 기획", "tag": "마감"},
 {"id": "e36", "date": "2026-12-15", "title": "카카오게임즈 게임보안 마감",
  "note": "1년+ · 분당 · 연차 하한 낮음", "tag": "마감"},
 {"id": "e37", "date": "2026-12-21", "title": "수퍼게이트 클라우드 플랫폼 마감",
  "note": "3년+ · 강남 · CMP·K8s·GPU 인프라", "tag": "마감"},
]
d['events'].sort(key=lambda e: (e['date'], e['id']))

# --- news ---
d['news'] = [
 {"tag": "날씨", "icon": "🌧️",
  "title": "잠실 비 3~5°, 시라카와고 오후 비",
  "body": "잠실은 오전부터 비(강수확률 100%), 오후엔 이슬비로 약해져요. 최고 5°·최저 3°로 쌀쌀하고 바람은 동쪽 9km/h, 미세먼지 PM2.5는 '좋음'이에요. **시라카와고는 오전 흐림(8~10°) 뒤 12시부터 이슬비, 14~18시 비(강수 75~81%)**라 투어 오후 일정엔 우산이 꼭 필요해요. 나고야는 낮 12°·비(강수 98%)예요.",
  "foot": "Apple Weather · 잠실 / 시라카와고 / 나고야 12/10"},
 {"tag": "여행", "icon": "🚌",
  "title": "오늘 시라카와고 — 오후 비, 우산 필수",
  "body": "12/10은 시라카와고 당일치기, 저녁 7시쯤 나고야로 돌아와요. 오전엔 흐려서 사진 찍기 괜찮지만 **점심 지나 비가 시작**되니 우산·방수 신발·여분 양말을 챙기세요. 내일 귀국은 제주항공 7C1202, **11:55 나고야 T2 출발 → 14:15 인천 T1**이고 11:00 체크아웃이에요. 나고야 12/11은 낮 18°·오전 이슬비예요.",
  "foot": "Apple Weather · 시라카와고 12/10 · 나고야 12/11"},
 {"tag": "이직", "icon": "🏢",
  "title": "OpenAI FDE 서울 · Akamai API 보안 SA 신규",
  "body": "오늘 새로 뜬 공고 중엔 **OpenAI Deployment Lead(FDE, 서울 founding)**, **OpenAI Applied AI Architect**, **Akamai Senior Enterprise Security Architect(API 보안·지원자 25명 미만)**, **Microsoft Security Researcher(학사+4년)**가 눈에 띄어요. **무하유 DevOps가 12/08 마감 후 새 공고(3년+·~1/8)로 다시 열렸습니다.**",
  "foot": "12/10 09:55 스캔 · 리멤버 18 / 원티드 177 / 링크드인 34"},
 {"tag": "마감", "icon": "⏰",
  "title": "오늘 준아이앤씨·시큐리티인사이드·롯데이노베이트 4건",
  "body": "**준아이앤씨 K8s PaaS(23:30)**, **시큐리티인사이드 인증 컨설턴트**, **롯데이노베이트 보안 4건**이 오늘 마감이고 넷 다 원문에서 접수 중이에요. **유니코써치 2건은 '마감된 공고'로 닫혔어요.** 내일은 카카오뱅크 네트워크·피에프씨 3건, 12/13은 케이뱅크 SRE·오케이포스예요.",
  "foot": "12/10 09:52 원문 마감일 확인"},
]

json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('OK', d['updatedLabel'], js['newCount'], js['urgentCount'], len(js['jobs']), len(js['urgent']), len(d['events']))
