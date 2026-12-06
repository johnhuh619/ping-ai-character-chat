# 스냅샷 정보

## 기준

- 원본: 팀 비공개 저장소의 main 브랜치, 커밋 `ab4916c0` (2026-12-02)
- 옮긴 방식: 커밋 이력 없이 해당 시점의 파일만 옮겼습니다.

## 옮긴 것과 옮기지 않은 것

옮긴 경로는 `src/`, `tests/`, `migrations/`, `scripts/`, `pyproject.toml`, `uv.lock`, `alembic.ini`, `AGENTS.md`, `CLAUDE.md`, `.gitmessage`, `.gitignore`입니다.

| 옮기지 않은 경로 | 이유 |
|---|---|
| `data/` | 캐릭터 설정, 프롬프트, 챕터 정의입니다. 서비스의 콘텐츠 자산입니다. |
| `docs/` | 설계 문서, 운영 절차, 캐릭터 저작 기록입니다. |
| `outputs/`, `_workspace/`, `.superpowers/` | 실험 산출물과 작업 기록입니다. |
| `deploy/`, `docker/`, Compose 파일, `.github/`, 환경 변수 예시 | 배포 설정입니다. |
| `apps/` | 초기 검증용 웹 화면입니다. |
| 원본 README | 내부 문서 경로와 운영 절차를 안내하는 문서여서 공개용 README를 새로 썼습니다. |

## 원본과 다른 점

- `README.md`와 이 문서는 공개용으로 새로 썼습니다.
- `conftest.py`와 `public_snapshot/`의 목록 두 개는 원본에 없는 파일입니다. 공개하지 않은 자산을 읽는 테스트를 건너뛰게 합니다.
- 운영 중 문제가 된 대화의 식별자 한 개를 두 곳에서 `run_xxxx`로 가렸습니다. 대상 파일은 `migrations/versions/0030_projection_gap_backoff.py`의 문서 주석과 `tests/support/run_scenarios.py`의 문서 주석입니다.

그 밖의 파일은 기준 커밋과 바이트 단위로 같습니다.

## 테스트 실행 범위

기준 커밋에서 `data/`, `docs/`, 배포 설정 없이 `pytest -m 'not pg and not capacity_probe'`를 한 번 돌리고, 실패하거나 수집되지 않은 테스트를 그대로 목록으로 만들었습니다. 실패 원인은 모두 없는 콘텐츠나 파일을 읽으려 한 것이었습니다.

| 구분 | 수 | 처리 |
|---|---:|---|
| 통과 | 2,205 | 그대로 실행합니다. |
| 공개하지 않은 자산이 필요한 테스트 | 1,186 | `public_snapshot/tests_needing_unpublished_assets.txt`의 목록에 따라 건너뜁니다. |
| import 시점에 자산을 읽는 테스트 파일 | 46개 파일 | `public_snapshot/files_needing_unpublished_assets.txt`의 목록에 따라 수집하지 않습니다. |
| 원본에서도 건너뛰는 테스트 | 6 | 그대로 둡니다. |
| PostgreSQL이 필요한 테스트 | 614 | `pg` 마커로 제외됩니다. 원본에서는 격리된 데이터베이스 게이트에서 실행합니다. |

`data/` 폴더가 있으면 `conftest.py`는 아무것도 건너뛰지 않습니다.

## 기여 구분

기준 커밋의 git blame으로 줄 수를 셌습니다. blame은 파일을 옮기거나 한꺼번에 정리한 줄을 마지막에 손댄 사람의 것으로 세므로, 아래 수치는 대략의 비율입니다.

| 범위 | 전체 줄 | 본인 | 팀원 두 명 |
|---|---:|---:|---:|
| `src/`와 `tests/`의 Python | 160,480 | 145,476 (90.6%) | 15,004 |
| `scripts/`와 `migrations/` | 33,055 | 32,122 (97.2%) | 933 |
| 합계 | 193,535 | 177,598 (91.8%) | 15,937 |

소스 가운데 팀원이 절반 이상을 작성한 파일은 다음과 같습니다.

- `src/relationship_quest_chat/domain/prompting/observation.py`
- `src/relationship_quest_chat/application/voice_dispatch.py`
- `src/relationship_quest_chat/application/run_locale.py`
- `src/relationship_quest_chat/assessment_worker/jev_affinity.py`
- `src/relationship_quest_chat/adapters/llm/langfuse_masking.py`
- `src/relationship_quest_chat/operations/logging_setup.py`
- `scripts/db_ops/replace_corrected_character_content.py`, `scripts/db_ops/database_env.py`
- `migrations/versions/`의 0004, 0005, 0006, 0008, 0029

이 밖에 저장소 어댑터, HTTP 앱, 대사 생성 경로에도 팀원이 작성한 줄이 일부 섞여 있습니다.

