"""공개 스냅샷 전용 conftest. 원본 저장소에는 없는 파일이다.

이 스냅샷은 캐릭터 콘텐츠(data/), 설계 문서(docs/), 배포 설정을 싣지 않는다. 그 자산을
읽는 테스트는 실패가 아니라 "공개하지 않은 자산이 필요함"으로 건너뛰게 한다. 대상 목록은
기준 커밋에서 자산 없이 테스트를 한 번 돌려 기계적으로 뽑았다(SNAPSHOT.md).

data/ 디렉터리가 있으면 이 파일은 아무 일도 하지 않는다.
"""

from __future__ import annotations

from pathlib import Path

import pytest

_ROOT = Path(__file__).parent
_LISTS = _ROOT / "public_snapshot"
_ASSETS_PRESENT = (_ROOT / "data").is_dir()
_SKIP_REASON = "공개 스냅샷에 없는 자산(data/, docs/, 배포 설정)을 읽는 테스트"


def _read(name: str) -> list[str]:
    path = _LISTS / name
    if _ASSETS_PRESENT or not path.is_file():
        return []
    return [line for line in path.read_text(encoding="utf-8").splitlines() if line]


# import 시점에 자산을 읽어 수집 자체가 실패하는 테스트 파일.
collect_ignore = _read("files_needing_unpublished_assets.txt")
_SKIPPED_TESTS = frozenset(_read("tests_needing_unpublished_assets.txt"))


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    if not _SKIPPED_TESTS:
        return
    marker = pytest.mark.skip(reason=_SKIP_REASON)
    for item in items:
        if item.nodeid in _SKIPPED_TESTS:
            item.add_marker(marker)


def pytest_report_header(config: pytest.Config) -> str | None:
    if _ASSETS_PRESENT:
        return None
    return (
        f"public snapshot: {len(collect_ignore)} test files ignored, "
        f"{len(_SKIPPED_TESTS)} tests skipped (unpublished assets)"
    )
