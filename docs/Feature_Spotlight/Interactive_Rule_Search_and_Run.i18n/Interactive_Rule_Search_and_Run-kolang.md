> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# 대화형 규칙 검색 및 실행

이 스포트라이트는 음성 명령, 실시간 내비게이션 및 즉각적인 실행을 연결하는 인터랙티브 규칙 검색 및 실행 시스템을 강조합니다.

## 핵심 기능
[1] **이중 창 실시간 검색(`fzf`):** 왼쪽 창은 규칙 파일을 필터링합니다. 오른쪽 창에는 `preview_rule.py`를 통한 라인 컨텍스트 미리보기가 표시됩니다.
[2] **즉시 실행(`Enter` / `Ctrl+R`):** 백그라운드에서 `run_palette_command.py`를 통해 추출된 대상 명령을 즉시 실행합니다.
[3] **직접 편집(`Ctrl+E`):** 대상 라인에서 편집기(`@line`가 포함된 CudaText, `--line`가 포함된 Kate/VS Code)를 직접 시작합니다.
[4] **플로팅 창 단축키:** 빠른 데스크톱 통합 작업 흐름을 위해 `Super+S`에 바인딩됩니다.
[5] **음성 명령 구동:** 빠르고 정확한 조회를 위해 `search_rules.sh`에서 다양한 음성 명령이 검색 패턴을 사전 구성합니다.
[6] **청사진 규칙 생성(`Ctrl+N`):** `config/maps/_privat/quick_rules/<app>/<lang>/` 아래의 현재 프롬프트에서 창 범위 `FUZZY_MAP_pre.py` 청사진 규칙(`__init__.py`, `_common_meta`, `only_in_windows` 및 `# EXAMPLE:` 포함)을 생성하거나 추가하고 편집기에서 엽니다.
[7] **컨텍스트 고정 규칙(`⭐[APP]`):** `run_rule.sh`에서는 최대 3개의 활성 창 `only_in_windows` 규칙(최근 실행 기록에 따라 우선 순위 지정)이 `⭐[APP]`로 표시되고 쿼리가 비어 있으면 상단에 고정됩니다.

## 크로스 플랫폼 지원
- **리눅스 Bash (`run_rule.sh` / `search_rules.sh`):** 히스토리 추적 및 클립보드 작업(`Ctrl+X` / `Ctrl+A`)을 갖춘 완전한 기능 구현.
- **Windows PowerShell (`search_rules.ps1`):** 경량 터미널 검색 기능을 제공하는 보조 도구.

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




