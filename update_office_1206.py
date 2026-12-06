import json, collections

p = 'work/movie_app_oyl/office/data.json'
d = json.load(open(p), object_pairs_hook=collections.OrderedDict)

d['updated'] = '2026-12-06T10:00:00+09:00'
d['updatedLabel'] = '12.06 10:00'

jobs = [
 {"company":"비댁스(BDACS)","title":"Security Engineer (Cloud & Infrastructure)","group":"finance",
  "terms":["2~7년","강남","Terraform·Python"],"due":"오늘 12/06 마감 (D-0)",
  "note":"★ 접수 중 · AWS IAM/VPC/KMS·ISMS 대응 · 2~7년이라 요건 충족 · 오늘이 마지막",
  "star":True,"link":"https://www.wanted.co.kr/wd/400198"},
 {"company":"무하유","title":"DevOps 엔지니어 (3년 이상)","group":"enterprise",
  "terms":["3년+","성동","EKS·FinOps"],"due":"~12/08 (D-2)",
  "note":"★★ EKS/AWS·on-prem K8s, IaC, SLI/SLO 관제, FinOps 비용 최적화, GPU·IDC — 경력 정면 일치",
  "star":True,"link":"https://career.rememberapp.co.kr/job/posting/353319"},
 {"company":"푸본현대생명","title":"정보보안팀 (보안 관리 운영)","group":"finance",
  "terms":["4~8년","영등포","보험권"],"due":"~12/08 (D-2)",
  "note":"★ 보험권 · 4년 이상 요건 충족 · 관리체계 운영·정책·권한 관리",
  "star":True,"link":"https://career.rememberapp.co.kr/job/posting/356715"},
 {"company":"푸본현대생명","title":"정보보안팀 (보안 기획)","group":"finance",
  "terms":["5~10년","영등포","전자금융 규제"],"due":"~12/08 (D-2)",
  "note":"전자금융 취약점 분석·규제 대응 · 5년 요건에 약 2.5개월 부족",
  "link":"https://career.rememberapp.co.kr/job/posting/356718"},
 {"company":"리딩투자증권","title":"정보보호 담당 (계약직)","group":"finance",
  "terms":["5~10년","영등포","계약직"],"due":"오늘 12/06 마감 (D-0)",
  "note":"정보보호 관리체계·취약점·AI/클라우드 보안 · 계약직·5년 요건",
  "link":"https://career.rememberapp.co.kr/job/posting/356395"},
 {"company":"유니코써치(대기업 계열사)","title":"Security Engineer","group":"enterprise",
  "terms":["5~10년","분당","AWS 보안 운영"],"due":"~12/09 (D-3)",
  "note":"Network Firewall·WAF·IAM Identity Center·GuardDuty·Terraform 코드화 · 5년 요건 경계",
  "link":"https://career.rememberapp.co.kr/job/posting/352922"},
 {"company":"유니코써치(대기업 계열사)","title":"클라우드 설계/구축 엔지니어","group":"enterprise",
  "terms":["5~10년","중구","Landing Zone"],"due":"~12/09 (D-3)",
  "note":"Landing Zone·계정 체계·마이그레이션 설계·비용/권한 거버넌스 · 5년 요건 경계",
  "link":"https://career.rememberapp.co.kr/job/posting/320553"},
 {"company":"퓨리오사에이아이","title":"Site Reliability Engineer","group":"enterprise",
  "terms":["연차 표기 없음","강남","SRE·K8s"],"due":"상시 · 12/04 게시",
  "note":"★ AI 반도체 유니콘 · bare-metal K8s·SLI/SLO·관측성·자동화(Rust/Python/Go) · JD 영문",
  "star":True,"link":"https://career.rememberapp.co.kr/job/posting/359255"},
 {"company":"토스증권","title":"Site Reliability Engineer","group":"finance",
  "terms":["서울","SRE·K8s"],"due":"상시 · 12/05 게시",
  "note":"★ 지원자 25명 미만 · SLO·가시성·eBPF 분석·운영 자동화",
  "star":True,"link":"https://www.linkedin.com/jobs/view/4497540790"},
 {"company":"AWS","title":"Delivery Consultant, Security, Professional Services","group":"vendor",
  "terms":["서울","보안 컨설턴트"],"due":"상시 · 12/05 게시",
  "note":"★ 지원자 25명 미만 · 마이그레이션 보안·리스크·컴플라이언스",
  "star":True,"link":"https://www.linkedin.com/jobs/view/4498528887"},
 {"company":"Google","title":"Customer Engineer, Google Cloud (English, Korean)","group":"vendor",
  "terms":["1년+ (우대 3년)","서울","프리세일즈 CE"],"due":"상시 · 12/05 게시",
  "note":"★ 연차 문턱 낮음 · 영어·한국어 고객대응",
  "star":True,"link":"https://www.linkedin.com/jobs/view/4497531983"},
 {"company":"Red Hat","title":"Specialist Solution Architect, OpenShift & App Services","group":"vendor",
  "terms":["서울","OpenShift SA"],"due":"상시 · 12/05 게시",
  "note":"★ K8s 프리세일즈 SA · POC·워크숍 리드",
  "star":True,"link":"https://www.linkedin.com/jobs/view/4497551098"},
 {"company":"ByteDance","title":"Solutions Architect - BytePlus - South Korea","group":"vendor",
  "terms":["서울","GenAI 에이전트"],"due":"상시 · 12/05 게시",
  "note":"에이전트 솔루션 설계·프로토타이핑·프로덕션 딜리버리",
  "link":"https://www.linkedin.com/jobs/view/4497392782"},
 {"company":"Notion","title":"Forward Deployed Architect","group":"vendor",
  "terms":["서울","FDA"],"due":"상시 · 12/05 게시",
  "note":"지원자 80명 · AI 네이티브 워크플로 설계",
  "link":"https://www.linkedin.com/jobs/view/4474141542"},
 {"company":"Mistral","title":"Founding Tech Lead Applied AI Engineering, South Korea","group":"vendor",
  "terms":["서울","초기 테크리드"],"due":"상시 · 12/05 게시",
  "note":"한국 초기 멤버 · 지원자 25명 미만",
  "link":"https://www.linkedin.com/jobs/view/4498288391"},
 {"company":"당근","title":"Network Engineer - 인프라(네트워크, Cloud)","group":"enterprise",
  "terms":["3~8년","신논현","주 5일 대면"],"due":"상시 · 12/05 게시",
  "note":"OSPF/BGP·AWS 네트워크·보안 아키텍처 중심(네트워크 특화)",
  "link":"https://www.linkedin.com/jobs/view/4495781693"},
 {"company":"NHN Cloud","title":"[NHN Cloud] SW 취약점 분석 및 CERT","group":"enterprise",
  "terms":["5년+","성남","취약점·침해대응"],"due":"상시 · 12/05 게시",
  "note":"각 직무 5년 이상 요건 — 연차 미달",
  "link":"https://www.linkedin.com/jobs/view/4497388794"},
]

urgent = [
 {"company":"비댁스","title":"Security Engineer (Cloud & Infrastructure)","terms":["2~7년","Terraform·Python"],"due":"D-0 · 오늘 마감","dueDate":"2026-12-06",
  "link":"https://www.wanted.co.kr/wd/400198"},
 {"company":"리딩투자증권","title":"정보보호 담당 (계약직)","terms":["5~10년","계약직"],"due":"D-0 · 오늘 마감","dueDate":"2026-12-06",
  "link":"https://career.rememberapp.co.kr/job/posting/356395"},
 {"company":"무하유","title":"DevOps 엔지니어","terms":["3년+","EKS·FinOps"],"due":"D-2","dueDate":"2026-12-08",
  "link":"https://career.rememberapp.co.kr/job/posting/353319"},
 {"company":"푸본현대생명","title":"정보보안팀 (보안 관리 운영)","terms":["4~8년","보험권"],"due":"D-2","dueDate":"2026-12-08",
  "link":"https://career.rememberapp.co.kr/job/posting/356715"},
 {"company":"푸본현대생명","title":"정보보안팀 (보안 기획)","terms":["5~10년","전자금융"],"due":"D-2","dueDate":"2026-12-08",
  "link":"https://career.rememberapp.co.kr/job/posting/356718"},
 {"company":"유니코써치(대기업 계열사)","title":"Security Engineer","terms":["5~10년","분당"],"due":"D-3","dueDate":"2026-12-09",
  "link":"https://career.rememberapp.co.kr/job/posting/352922"},
 {"company":"유니코써치(대기업 계열사)","title":"클라우드 설계/구축","terms":["5~10년","Landing Zone"],"due":"D-3","dueDate":"2026-12-09",
  "link":"https://career.rememberapp.co.kr/job/posting/320553"},
]

d['jobScan'] = {"scannedAt":"2026-12-06 10:00","newCount":len(jobs),"urgentCount":len(urgent),
                "jobs":jobs,"urgent":urgent}

# 여행 facts — 12/08 숙소 정정(게로 온천)
for f in d['trip']['facts']:
    if f['k'].startswith('12.08'):
        f['v'] = "인천 T1 09:10 → 센트레아 10:55 · 히다 13호 14:48 → 게로 온천 (카와카미야 카수이테이 1박)"

events = d['events']
by_id = {e['id']: e for e in events}
by_id['e05'].update({"title":"메가존클라우드 Azure SA 마감 (종료)","note":"원문 \"마감된 공고\" 확인","tag":"마감"})
by_id['e06'].update({"title":"비댁스 Security Engineer 마감","note":"D-0 · 오늘 마감 · 2~7년 클라우드·인프라 · 요건 충족","tag":"마감"})
by_id['e07'].update({"note":"D-0 · 티켓 수령 전 e5489 변경·취소 (2인 수수료 2,240엔)"})
by_id['e08'].update({"title":"나고야·게로 출발 (D-2)",
                     "note":"인천 T1 09:10 7C1201 → 10:55 센트레아 · 히다 13호 14:48 → 게로 온천 (카와카미야 카수이테이 1박)"})
by_id['e26'].update({"note":"D-2 · 무하유 3년+·EKS/FinOps · 푸본현대생명 영등포 2건"})
by_id['e27'].update({"note":"D-3 · 대기업 계열사 · 5~10년 · AWS 보안 운영/Landing Zone"})

add = [
 {"id":"e29","date":"2026-12-06","title":"리딩투자증권 정보보호 마감","note":"D-0 · 오늘 마감 · 계약직 · 5~10년","tag":"마감"},
]
ids = {e['id'] for e in events}
for a in add:
    if a['id'] not in ids:
        events.append(a)
events.sort(key=lambda e: e['date'])

d['news'] = [
 {"tag":"날씨","icon":"☁️","title":"잠실 흐림 10~12°, 밤에 이슬비",
  "body":"오늘 서울은 10~12°C로 어제보다 포근하지만 하루 종일 흐리고, 밤에 이슬비가 조금 내려요. 미세먼지는 '좋음' 단계예요. 내일(월)은 다시 추워지니 얇은 패딩 하나 챙기면 좋아요.",
  "foot":"AirKorea · 최고 12° / 최저 10°"},
 {"tag":"이직","icon":"🏢","title":"주말이라 신규 0건, 마감만 임박",
  "body":"오늘 세 플랫폼 모두 새로 올라온 타깃 공고가 없어요(리멤버 갱신 12건 전부 마케팅·MD, 원티드 신규 0, 링크드인 타깃급 없음). 대신 **비댁스 Security Engineer(2~7년)**와 리딩투자증권 정보보호(계약직)가 오늘 마감이고, 무하유 DevOps가 12/8(D-2)이에요. 메가존클라우드 Azure SA는 어제로 마감됐어요.",
  "foot":"12/06 10:00 스캔 · 리멤버 12 / 원티드 0 / 링크드인 15"},
 {"tag":"여행","icon":"✈️","title":"나고야·게로 D-2, 12/8은 게로 숙소",
  "body":"출발이 이틀 남았어요. 12/8 인천 09:10 → 센트레아 10:55, 히다 13호 14:48 탑승 후 그날은 **게로 온천(카와카미야 카수이테이)** 1박, 12/9 히다 8호로 나고야에 올라와 베셀 인 사카에 스테이션에 묵어요. JR 히다 무료취소 마감도 오늘이에요.",
  "foot":"나고야 앱 Day 1~4 카드 참고"},
 {"tag":"마감","icon":"⏰","title":"오늘 마감 2건 — 비댁스·리딩투자증권",
  "body":"비댁스는 원티드에서 접수 중(active)이고 2~7년이라 경력 요건에 맞아요. 리딩투자증권은 5~10년·계약직 조건이에요. 둘 다 오늘 자정 전 접수예요.",
  "foot":"12/06 09:52 원문 마감일 확인"},
]

d['career']['applications'][0]['note'] = "서류 발표 12/02 예정이었음 — 아직 결과 미게시, 채용 페이지 확인 필요"

json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print('written', len(jobs), len(urgent), len(events), len(d['news']))
