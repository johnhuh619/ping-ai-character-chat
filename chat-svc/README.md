# chat-svc: 핑 PING 대화 서버

AI 캐릭터와 영상통화로 관계를 쌓는 앱 핑(PING)의 대화 서버입니다. 사용자 인증을 마친 API 서버가 내부에서 호출하는 서비스이며, 캐릭터 대사 생성, 발화마다의 관계 평가, 챕터가 끝날 때의 정산을 맡습니다.

이 폴더는 팀 비공개 저장소의 2026-12-02 시점 코드(커밋 `ab4916c0`)를 이력 없이 한 번에 옮긴 스냅샷입니다. 팀의 동의를 받아 공개했습니다. 열람을 위한 공개이며 코드의 재사용은 허락하지 않습니다.

## 들어 있는 것과 빠진 것

| 경로 | 내용 |
|---|---|
| [src/relationship_quest_chat](src/relationship_quest_chat) | 서버 소스입니다. Python 파일 217개, 약 61,000줄입니다. |
| [tests](tests) | 테스트 파일 350개입니다. |
| [migrations](migrations) | Alembic 마이그레이션 0001 ~ 0030입니다. |
| [scripts](scripts) | 게이트 스크립트, DB 운영 도구, 부하 측정 하네스입니다. |
| [AGENTS.md](AGENTS.md) | 코딩 에이전트와 작업할 때 쓰는 저장소 규칙입니다. |

이 폴더에는 캐릭터 설정, 프롬프트, 챕터 콘텐츠(`data/`)와 설계 문서(`docs/`), 실험 산출물, 배포 설정을 싣지 않았습니다. 그래서 코드 주석과 AGENTS.md가 가리키는 `docs/` 경로는 이 폴더에서 열리지 않습니다. 콘텐츠와 문서, 커밋 이력까지 포함한 전체는 [doki-chat-svc](https://github.com/johnhuh619/doki-chat-svc) 저장소에 있습니다. 원본과 달라진 곳은 [SNAPSHOT.md](SNAPSHOT.md)에 적었습니다.

## 테스트 실행

```bash
uv sync --frozen
uv run pytest -q -m 'not pg and not capacity_probe'
```

콘텐츠 없이 2,205개가 통과하고 1,192개를 건너뜁니다. 건너뛰는 테스트는 공개하지 않은 콘텐츠와 문서를 읽는 테스트이며, 목록은 `public_snapshot/`에 있습니다. PostgreSQL이 필요한 테스트 614개는 마커로 제외됩니다. 원본 저장소에서는 이 테스트들을 격리된 데이터베이스에서 따로 돌립니다.

## 이 서비스가 푸는 문제

LLM에게 대사도 쓰고 관계도 판정하게 한 번에 맡기면 응답이 느려지고, 같은 대화를 다시 돌렸을 때 판정이 달라지며, 장애 뒤에 점수가 두 번 반영됩니다. chat-svc는 이 문제를 구조로 나눠서 풉니다.

- **대사와 평가의 분리.** 일반 턴에서는 대사 생성 모델이 캐릭터 대사만 스트리밍하고, 평가는 별도 워커가 비동기로 처리합니다. 사용자는 평가를 기다리지 않습니다.
- **결정론적 정산.** 평가 모델은 이유 코드만 남기고, 공략도(0 ~ 100)와 통과 여부는 코드가 규칙표로 다시 계산합니다. 같은 원장이면 항상 같은 점수가 나옵니다.
- **순서를 지키는 반영.** 평가 결과는 도착 순서와 상관없이 불변 행으로 저장하고, 턴 순서대로만 관계 상태에 반영합니다. 워커가 다시 시작해도 모델을 다시 호출하지 않습니다.
- **콘텐츠 버전 고정.** 페르소나, 챕터, 프롬프트는 한 번 발행하면 고치지 않고 새 버전을 만들며, 진행 중인 대화는 시작할 때의 버전을 끝까지 씁니다.

## 구조

소스는 `src/relationship_quest_chat/` 아래에 계층별로 나뉘어 있습니다.

| 폴더 | 역할 |
|---|---|
| `domain` | 관계 규칙, 공략도 계산, 챕터 정산처럼 외부에 의존하지 않는 판정 로직입니다. |
| `application` | 턴 접수, 대사 생성, 챕터 종료 같은 유스케이스입니다. |
| `ports` | 저장소와 모델 호출의 인터페이스입니다. |
| `adapters` | HTTP와 SSE, PostgreSQL, LLM 공급자, 음성 서버 연동입니다. |
| `assessment_worker` | 평가 잡을 가져와 실행하고 결과를 반영하는 워커입니다. |
| `operations`, `content_cli` | 운영 이벤트와 카나리아, 콘텐츠 발행 도구입니다. |

## 먼저 읽을 곳

| 주제 | 코드 | 테스트 |
|---|---|---|
| 모델은 이유 코드만 제안하고 점수와 통과 여부는 코드가 계산합니다. | [affinity.py](src/relationship_quest_chat/domain/relationship/affinity.py), [engine.py](src/relationship_quest_chat/domain/relationship/engine.py), [settlement.py](src/relationship_quest_chat/domain/chapter/settlement.py) | [tests/domain/relationship](tests/domain/relationship) |
| 평가 공급자의 400 응답 한 번이 정산을 끝없이 막던 문제를 고쳤습니다. | [failure_policy.py](src/relationship_quest_chat/assessment_worker/failure_policy.py), [assessment_block.py](src/relationship_quest_chat/application/assessment_block.py), [0030 마이그레이션](migrations/versions/0030_projection_gap_backoff.py) | [test_assessment_failure_policy.py](tests/workers/test_assessment_failure_policy.py), [test_assessment_projection_gap.py](tests/workers/test_assessment_projection_gap.py) |
| 공급자가 과부하일 때만 예비 모델로 넘어가고, 스트리밍은 첫 글자가 나가기 전까지만 넘어갑니다. | [fallback.py](src/relationship_quest_chat/adapters/llm/fallback.py), [model_routes.py](src/relationship_quest_chat/adapters/llm/model_routes.py) | [test_model_fallback.py](tests/adapters/llm/test_model_fallback.py) |
| 대사 생성은 요청 안에서 끝내고, 평가는 워커가 임대한 잡으로 처리해 턴 순서대로 반영합니다. | [inline_generation.py](src/relationship_quest_chat/application/inline_generation.py), [scheduler.py](src/relationship_quest_chat/assessment_worker/scheduler.py), [projector.py](src/relationship_quest_chat/assessment_worker/projector.py) | [tests/integration/assessment](tests/integration/assessment) |
| 상태 변경 하나를 트랜잭션 하나로 묶고, 경합은 UPDATE의 행 수로 판정합니다. | [repository.py](src/relationship_quest_chat/adapters/storage/postgres/repository.py) | [test_chapter_run_repository_contract.py](tests/adapters/storage/test_chapter_run_repository_contract.py) |
| 계층 사이의 금지된 import를 테스트로 막습니다. | | [tests/architecture](tests/architecture) |
| 동시 통화 100건까지의 프로필로 지연과 복구를 재는 로컬 부하 측정 도구입니다. | [scripts/capacity](scripts/capacity/README.md) | [tests/capacity](tests/capacity) |

## 기여 구분

3인 팀 프로젝트이고 저는 이 대화 서버를 맡았습니다. 기준 커밋의 git blame으로 세면 이 폴더의 코드 약 193,500줄 가운데 약 92%를 제가 작성했고, 나머지는 팀원 두 명이 작성했습니다. 팀원이 주로 작성한 파일은 [SNAPSHOT.md](SNAPSHOT.md)에 적었습니다. 구현은 코딩 에이전트와 함께 했으며, 그때 지키는 규칙이 [AGENTS.md](AGENTS.md)입니다.

