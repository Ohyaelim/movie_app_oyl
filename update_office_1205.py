import json, collections

p = 'work/movie_app_oyl/office/data.json'
d = json.load(open(p), object_pairs_hook=collections.OrderedDict)

d['updated'] = '2026-12-05T10:00:00+09:00'
d['updatedLabel'] = '12.05 10:00'

jobs = [
 {"company":"퓨리오사에이아이","title":"Site Reliability Engineer","group":"enterprise",
  "terms":["연차 표기 없음","강남","SRE·K8s"],"due":"상시 · 12/04 게시",
  "note":"★ AI 반도체 유니콘 · bare-metal K8s·SLI/SLO·관측성·자동화(Rust/Python/Go) · JD 영문",
  "star":True,"link":"https://career.rememberapp.co.kr/job/posting/359255"},
 {"company":"무하유","title":"DevOps 엔지니어 (3년 이상)","group":"enterprise",
  "terms":["3년+","성동","EKS·FinOps"],"due":"~12/08 (D-3)",
  "note":"★★ EKS/AWS·on-prem K8s, IaC, SLI/SLO 관제, FinOps 비용 최적화, GPU·IDC — 경력 정면 일치",
  "star":True,"link":"https://career.rememberapp.co.kr/job/posting/353319"},
 {"company":"비댁스(BDACS)","title":"Security Engineer (Cloud & Infrastructure)","group":"finance",
  "terms":["2~7년","강남","Terraform·Python"],"due":"~12/06 (D-1)",
  "note":"★ AWS IAM/VPC/KMS·ISMS 대응 · 2~7년이라 요건 충족 · 내일 마감",
  "star":True,"link":"https://www.wanted.co.kr/wd/400198"},
 {"company":"푸본현대생명","title":"정보보안팀 (보안 관리 운영)","group":"finance",
  "terms":["4~8년","영등포","보험권"],"due":"~12/08 (D-3)",
  "note":"★ 보험권 · 4년 이상 요건 충족 · 관리체계 운영·정책·권한 관리",
  "star":True,"link":"https://career.rememberapp.co.kr/job/posting/356715"},
 {"company":"푸본현대생명","title":"정보보안팀 (보안 기획)","group":"finance",
  "terms":["5~10년","영등포","전자금융 규제"],"due":"~12/08 (D-3)",
  "note":"전자금융 취약점 분석·규제 대응 · 5년 요건에 약 2.5개월 부족",
  "link":"https://career.rememberapp.co.kr/job/posting/356718"},
 {"company":"토스증권","title":"Site Reliability Engineer","group":"finance",
  "terms":["서울","SRE·K8s"],"due":"상시 · 12/05 게시",
  "note":"★ 7시간 전 게시 · 지원자 25명 미만 · SLO·가시성·eBPF 분석·운영 자동화",
  "star":True,"link":"https://www.linkedin.com/jobs/view/4497540790"},
 {"company":"AWS","title":"Delivery Consultant, Security, Professional Services","group":"vendor",
  "terms":["서울","보안 컨설턴트"],"due":"상시 · 12/05 게시",
  "note":"★ 6시간 전 게시 · 지원자 25명 미만 · 마이그레이션 보안·리스크·컴플라이언스",
  "star":True,"link":"https://www.linkedin.com/jobs/view/4498528887"},
 {"company":"Google","title":"Customer Engineer, Google Cloud (English, Korean)","group":"vendor",
  "terms":["1년+ (우대 3년)","서울","프리세일즈 CE"],"due":"상시 · 12/05 게시",
  "note":"★ 7시간 전 게시 · 연차 문턱 낮음 · 영어·한국어 고객대응",
  "star":True,"link":"https://www.linkedin.com/jobs/view/4497531983"},
 {"company":"Red Hat","title":"Specialist Solution Architect, OpenShift & App Services","group":"vendor",
  "terms":["서울","OpenShift SA"],"due":"상시 · 12/05 게시",
  "note":"★ 8시간 전 게시 · K8s 프리세일즈 SA · POC·워크숍 리드",
  "star":True,"link":"https://www.linkedin.com/jobs/view/4497551098"},
 {"company":"유니코써치(대기업 계열사)","title":"Security Engineer","group":"enterprise",
  "terms":["5~10년","분당","AWS 보안 운영"],"due":"~12/09 (D-4)",
  "note":"Network Firewall·WAF·IAM Identity Center·GuardDuty·Terraform 코드화 · 5년 요건 경계",
  "link":"https://career.rememberapp.co.kr/job/posting/352922"},
 {"company":"유니코써치(대기업 계열사)","title":"클라우드 설계/구축 엔지니어","group":"enterprise",
  "terms":["5~10년","중구","Landing Zone"],"due":"~12/09 (D-4)",
  "note":"Landing Zone·계정 체계·마이그레이션 설계·비용/권한 거버넌스 · 5년 요건 경계",
  "link":"https://career.rememberapp.co.kr/job/posting/320553"},
 {"company":"ByteDance","title":"Solutions Architect - BytePlus - South Korea","group":"vendor",
  "terms":["서울","GenAI 에이전트"],"due":"상시 · 12/05 게시",
  "note":"18시간 전 게시 · 에이전트 솔루션 설계·프로토타이핑·프로덕션 딜리버리",
  "link":"https://www.linkedin.com/jobs/view/4497392782"},
 {"company":"Notion","title":"Forward Deployed Architect","group":"vendor",
  "terms":["서울","FDA"],"due":"상시 · 12/05 게시",
  "note":"10시간 전 게시 · 지원자 80명 · AI 네이티브 워크플로 설계",
  "link":"https://www.linkedin.com/jobs/view/4474141542"},
 {"company":"Mistral","title":"Founding Tech Lead Applied AI Engineering, South Korea","group":"vendor",
  "terms":["서울","초기 테크리드"],"due":"상시 · 12/05 게시",
  "note":"20시간 전 게시 · 지원자 25명 미만 · 한국 초기 멤버",
  "link":"https://www.linkedin.com/jobs/view/4498288391"},
 {"company":"당근","title":"Network Engineer - 인프라(네트워크, Cloud)","group":"enterprise",
  "terms":["3~8년","신논현","주 5일 대면"],"due":"상시 · 12/05 게시",
  "note":"16시간 전 게시 · OSPF/BGP·AWS 네트워크·보안 아키텍처 중심(네트워크 특화)",
  "link":"https://www.linkedin.com/jobs/view/4495781693"},
 {"company":"NHN Cloud","title":"[NHN Cloud] SW 취약점 분석 및 CERT","group":"enterprise",
  "terms":["5년+","성남","취약점·침해대응"],"due":"상시 · 12/05 게시",
  "note":"각 직무 5년 이상 요건 — 연차 미달",
  "link":"https://www.linkedin.com/jobs/view/4497388794"},
 {"company":"한화비전","title":"Cloud Backend Engineer","group":"enterprise",
  "terms":["4~8년","분당","Java·Spring"],"due":"~2027-01-05",
  "note":"클라우드 서비스 백엔드 개발 직무 — 참고용(직무 결이 다름)",
  "link":"https://career.rememberapp.co.kr/job/posting/359199"},
 {"company":"대원씨티에스","title":"AI인프라 구축 엔지니어","group":"enterprise",
  "terms":["3~5년","영등포","GPU 클러스터"],"due":"상시",
  "note":"NVIDIA HGX 설치·검수·IDC 현장 중심 — 참고용",
  "link":"https://career.rememberapp.co.kr/job/posting/359003"},
 {"company":"리딩투자증권","title":"정보보호 담당 (계약직)","group":"finance",
  "terms":["5~10년","영등포","계약직"],"due":"~12/06 (D-1)",
  "note":"정보보호 관리체계·취약점·AI/클라우드 보안 · 계약직·5년 요건",
  "link":"https://career.rememberapp.co.kr/job/posting/356395"},
]

urgent = [
 {"company":"메가존클라우드","title":"Azure SA","terms":["경력","Azure"],"due":"D-0 · 오늘 23:59","dueDate":"2026-12-05",
  "link":"https://career.rememberapp.co.kr/job/posting/352708"},
 {"company":"비댁스","title":"Security Engineer (Cloud & Infrastructure)","terms":["2~7년","Terraform·Python"],"due":"D-1 · 내일","dueDate":"2026-12-06",
  "link":"https://www.wanted.co.kr/wd/400198"},
 {"company":"리딩투자증권","title":"정보보호 담당 (계약직)","terms":["5~10년","계약직"],"due":"D-1 · 내일","dueDate":"2026-12-06",
  "link":"https://career.rememberapp.co.kr/job/posting/356395"},
 {"company":"무하유","title":"DevOps 엔지니어","terms":["3년+","EKS·FinOps"],"due":"D-3","dueDate":"2026-12-08",
  "link":"https://career.rememberapp.co.kr/job/posting/353319"},
 {"company":"푸본현대생명","title":"정보보안팀 (보안 관리 운영)","terms":["4~8년","보험권"],"due":"D-3","dueDate":"2026-12-08",
  "link":"https://career.rememberapp.co.kr/job/posting/356715"},
 {"company":"푸본현대생명","title":"정보보안팀 (보안 기획)","terms":["5~10년","전자금융"],"due":"D-3","dueDate":"2026-12-08",
  "link":"https://career.rememberapp.co.kr/job/posting/356718"},
]

d['jobScan'] = {"scannedAt":"2026-12-05 10:00","newCount":len(jobs),"urgentCount":len(urgent),
                "jobs":jobs,"urgent":urgent}

events = d['events']
by_id = {e['id']: e for e in events}
by_id['e05'].update({"title":"메가존클라우드 Azure SA 마감","note":"D-0 · 오늘 23:59 · 접수 중","tag":"마감"})
by_id['e06'].update({"title":"비댁스 Security Engineer 마감","note":"D-1 · 클라우드·인프라 · 2~7년","tag":"마감"})
by_id['e08'].update({"title":"나고야 출발 (D-3)","note":"인천 T1 09:10 7C1201 → 10:55 센트레아 · 히다 13호 14:48 · 베셀 인 사카에 스테이션"})

add = [
 {"id":"e26","date":"2026-12-08","title":"무하유 DevOps·푸본현대생명 보안 2건 마감","note":"무하유 3년+·EKS/FinOps · 푸본현대생명 영등포","tag":"마감"},
 {"id":"e27","date":"2026-12-09","title":"유니코써치 보안·클라우드 설계 마감","note":"대기업 계열사 · 5~10년 · AWS 보안 운영/Landing Zone","tag":"마감"},
 {"id":"e28","date":"2026-12-17","title":"HD한국조선해양 4건 마감","note":"12/20 → 12/17로 단축 · AI 보안 거버넌스·보안관제·DevSecOps","tag":"마감"},
]
ids = {e['id'] for e in events}
for a in add:
    if a['id'] not in ids:
        events.append(a)
events.sort(key=lambda e: e['date'])

d['news'] = [
 {"tag":"날씨","icon":"🌧️","title":"잠실 오늘 비, 오후엔 강하게 · 최고 10°",
  "body":"지금은 이슬비(6°)이고 11시부터 비가 본격적으로 와요. 14~16시는 강한 비(강수확률 93%), 최고 10°. 미세먼지는 '보통'이에요. 내일 일요일도 비(13°)이고, 12/8 출발일도 비 확률 94%라 우산과 방수 가방을 챙기는 게 좋아요.",
  "foot":"AirKorea 송파구 · 최고 10° / 최저 4°"},
 {"tag":"이직","icon":"🏢","title":"퓨리오사 SRE·무하유 DevOps, 벤더 SA 3건",
  "body":"AI 반도체 유니콘 퓨리오사에이아이가 Site Reliability Engineer(강남·상시·연차 표기 없음)를 열었고, 무하유 DevOps(3년+·성동·~12/08)는 EKS·IaC·FinOps가 정면으로 맞아요. 링크드인에는 AWS Delivery Consultant(Security)·Google Cloud Customer Engineer·Red Hat OpenShift SA가 새로 올라왔어요. 보험권은 푸본현대생명 보안 관리 운영(4~8년·~12/08)이 요건에 맞아요.",
  "foot":"12/05 10:00 스캔 · 리멤버 494 / 원티드 167 / 링크드인 42"},
 {"tag":"여행","icon":"✈️","title":"나고야 D-3, 여권정보 마무리",
  "body":"출발까지 3일 남았어요. 12/8 인천 09:10 → 센트레아 10:55, 히다 13호 14:48, 베셀 인 사카에 스테이션 3박. 여권정보 입력이 아직 남아 있고, 히다 티켓 무료 취소는 12/6까지예요. 12/8은 비 예보라 공항 이동을 조금 여유 있게 잡아 주세요.",
  "foot":"나고야 앱 Day 1~4 카드 참고"},
 {"tag":"마감","icon":"⏰","title":"오늘 메가존 Azure SA 마감",
  "body":"메가존클라우드 Azure SA가 오늘 23:59 마감이고 접수 중이에요. 내일은 비댁스 Security Engineer(2~7년)와 리딩투자증권 정보보호(계약직)가 마감돼요. 12/8에는 무하유와 푸본현대생명 2건이 있어요.",
  "foot":"12/05 09:55 원문 마감일 확인"},
]

json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print('written', len(jobs), len(urgent), len(events))
