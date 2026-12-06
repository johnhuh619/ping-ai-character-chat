# 핑 PING — AI 캐릭터챗 · 영상통화

> AI 캐릭터와 대화하며 관계를 발전시키는 캐릭터챗 서비스. 제한된 대화 안에서 캐릭터의 성격과 취향을 파악해 관계를 공략합니다.

🔗 **서비스 바로가기:** [dokilabs.com](https://dokilabs.com)

> 서비스 코드는 팀이 비밀값과 내부 식별자를 지운 공개용 판으로 정리했고, 아래 [코드](#코드) 절의 네 저장소에서 커밋 이력과 함께 볼 수 있습니다. 제가 맡은 대화 서버는 읽는 순서를 붙여 [chat-svc/](chat-svc/)에도 두었습니다.

[![chat-svc tests](https://github.com/johnhuh619/ping-ai-character-chat/actions/workflows/chat-svc-tests.yml/badge.svg)](https://github.com/johnhuh619/ping-ai-character-chat/actions/workflows/chat-svc-tests.yml)

## 시연 영상

<p align="center">
  <img src="docs/demo.gif" width="280" alt="핑 PING에서 이서연 캐릭터와 영상통화로 대화하는 장면">
</p>

홈에서 캐릭터를 고르고, 첫 번째 챕터 "알아가는 중"의 도입 이야기를 거쳐 영상통화로 대화하는 장면입니다. 사용자가 말을 걸 때마다 캐릭터가 성격에 맞게 답하고, 화면 위쪽의 호감도가 대화 내용에 따라 오릅니다. 세 번째 메시지는 AI가 제안한 추천 답장을 골라 보낸 것입니다.

화질이 더 좋은 전체 영상은 [demo.mp4](docs/demo.mp4)(1분 18초)에서 볼 수 있습니다. 게스트로 접속해 글로 대화하는 모습을 녹화했으며 소리는 없습니다.

## 어떤 서비스인가요

흔한 AI 캐릭터챗은 대화가 자유로운 대신 목표나 진척감이 약하고, 전통적인 연애 시뮬레이션은 목표가 분명한 대신 정해진 선택지만 고를 수 있습니다. 이 서비스는 두 가지를 합쳤습니다.

- 사용자는 선택지 없이 **자유롭게 말합니다.**
- 캐릭터는 자기 성격과 현재 관계에 맞게 반응합니다.
- 게임은 사용자 말의 의미를 해석해 관계를 변화시킵니다.
- 챕터마다 장소와 관계 목표가 있고, 정해진 턴 안에 목표를 달성하면 다음 단계로 넘어갑니다.

플레이는 **친해지기 → 썸타기 → 고백하기** 세 챕터로 이어지고, 이전 챕터에서 나눈 대화를 캐릭터가 기억한 채로 다음 챕터가 시작됩니다. 모든 챕터를 통과하면 캐릭터와 자유롭게 대화하는 영상통화 모드가 열립니다. 한국어, 영어, 일본어를 지원합니다.

## 담당 역할

- 캐릭터 대화 생성과 관계 판정을 맡는 대화 서버(chat service) 설계 및 개발
- 캐릭터·챕터 콘텐츠를 버전 단위로 관리하고 배포하는 체계 구축
- 한국어·영어·일본어 다국어 콘텐츠 운영

## 코드

서비스는 저장소 네 개로 나뉘어 있습니다. 팀이 정리한 공개용 판을 그대로 옮겼고, 커밋 이력에서 작성자를 확인할 수 있습니다. 커밋 수는 병합 커밋을 뺀 값입니다.

| 저장소 | 역할 | 제 커밋 / 전체 |
|---|---|---:|
| [doki-chat-svc](https://github.com/johnhuh619/doki-chat-svc) | 대화 서버. 캐릭터 대사 생성, 관계 평가, 챕터 정산을 맡습니다. 제가 담당했습니다. | 1,339 / 1,441 |
| [doki-api-svc](https://github.com/johnhuh619/doki-api-svc) | 앱이 호출하는 API 서버. 인증, 결제, 통화 수명 주기를 맡습니다. 저는 대화 서버 연동, 대화 스트림 중계, 통화 수명 주기 부분을 주로 작성했습니다. | 251 / 728 |
| [doki-backoffice](https://github.com/johnhuh619/doki-backoffice) | 운영 도구. 콘텐츠 발행과 평가 도구가 있습니다. | 99 / 193 |
| [doki-frontend](https://github.com/johnhuh619/doki-frontend) | Android, iOS, 웹 클라이언트. 팀원이 담당했습니다. | 33 / 582 |

### 대화 서버를 읽는 순서

대화 서버의 소스와 테스트는 이 저장소의 [chat-svc/](chat-svc/)에도 있습니다. 2026-12-02 시점의 서버 소스 약 61,000줄과 테스트 파일 350개를 옮긴 것이며, 콘텐츠 없이 실행되는 테스트 2,205개가 이 저장소의 CI에서 돕니다.

| 보고 싶은 것 | 위치 |
|---|---|
| 읽는 순서와 주제별 파일 안내 | [chat-svc/README.md](chat-svc/README.md#먼저-읽을-곳) |
| 공략도 계산과 챕터 정산 | [domain/relationship](chat-svc/src/relationship_quest_chat/domain/relationship), [settlement.py](chat-svc/src/relationship_quest_chat/domain/chapter/settlement.py) |
| 평가 워커와 재시도 정책 | [assessment_worker](chat-svc/src/relationship_quest_chat/assessment_worker) |
| PostgreSQL 저장소 계층 | [adapters/storage/postgres](chat-svc/src/relationship_quest_chat/adapters/storage/postgres) |
| 원본과 다른 점, 기여 구분 | [chat-svc/SNAPSHOT.md](chat-svc/SNAPSHOT.md) |

## 핵심 설계

**LLM은 표현하고, 엔진은 결정한다.**
AI가 점수나 성공 여부를 직접 정하면 결과가 매번 흔들리고 "정답 문장"으로 공략하기 쉬워집니다. 그래서 역할을 나눴습니다.

| 구성 요소 | 역할 |
|---|---|
| 대사 생성 모델 | 캐릭터 성격에 맞는 대사를 빠르게 만들어 사용자에게 먼저 보여 줌 |
| 평가 모델 | 출력된 대화를 비동기로 읽고 관계 변화 후보를 제안 |
| 관계 엔진 (규칙 기반) | 제안을 받아 캐릭터 설정, 반복 감쇠, 단계별 상한을 적용해 실제 결과를 결정 |

이 구조 덕분에 응답 속도를 유지하면서도, 같은 입력에는 항상 같은 판정이 나옵니다. 같은 칭찬을 반복하면 효과가 줄어들고, 급하게 들이대거나 압박하는 말은 호감 상승으로 오판되지 않습니다.

**콘텐츠 버전 관리.** 캐릭터 설정, 프롬프트, 챕터 정의를 한 번 발행하면 수정하지 않고 새 버전을 만듭니다. 덕분에 어떤 버전이 어떤 결과를 냈는지 추적하고 비교할 수 있습니다.

**정산의 정확성.** 챕터가 끝나면 아직 처리 중인 평가가 모두 반영될 때까지 기다린 뒤 결과를 정합니다. 기다리다 시간이 초과되면 결과를 추측하지 않고 오류로 처리합니다.

## 기술 스택

- Backend: Python, FastAPI, PostgreSQL, Alembic
- AI: OpenAI, Google Gemini, Langfuse(LLM 호출 추적), 스트리밍 응답
- Client(서비스 전체): iOS(SwiftUI), Android(Jetpack Compose), Web(React)

## 기간

2026.08 – 진행 중
