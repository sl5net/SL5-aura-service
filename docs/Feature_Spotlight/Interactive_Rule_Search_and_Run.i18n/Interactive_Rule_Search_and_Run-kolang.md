> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# 대화형 규칙 검색 및 실행

이 스포트라이트는 음성 명령, 실시간 내비게이션 및 즉각적인 실행을 연결하는 인터랙티브 규칙 검색 및 실행 시스템을 강조합니다.

## 핵심 특징
[1]**Dual-Pane 라이브 검색 (`fzf`):** 왼쪽 팬 필터 규칙 파일; `preview_rule.py`를 통해 오른쪽 팬 디스플레이 라인 텍스트 미리보기.
[2] ** 즉시 실행 (`Enter` / `Ctrl+R`) : ** `run_palette_command.py`를 통해 즉시 추출 대상 명령을 실행합니다.
[3] ** 직접 편집 (`Ctrl+E`) : ** `@line`, Kate/VS Code 와 `--line` 의 편집기를 실행합니다.
[4] ** 창문 단축키 : ** 빠른 데스크톱 통합 작업 공간 워크플로우를 위한 `Super+S`에 대한 경계.
[5]**Voice-Command 전원:** 수많은 음성 명령은 `search_rules.sh`의 사전 구성 검색 패턴을 빠르고 타겟팅합니다.
[6] **블루 프린트 규칙 생성 (`Ctrl+N`) : ** `FUZZY_MAP_pre.py` 청사진 규칙 (`__init__.py`, `_common_meta`, `only_in_windows` 및 `# EXAMPLE:`)의 창경 `FUZZY_MAP_pre.py` 청사진 규칙을 작성하고 편집기에서 열립니다.

## 크로스 플랫폼 지원
- **리눅스 Bash (`run_rule.sh` / `search_rules.sh`):** 히스토리 추적 및 클립보드 작업(`Ctrl+X` / `Ctrl+A`)을 갖춘 완전한 기능 구현.
- **Windows PowerShell (`search_rules.ps1`):** 경량 터미널 검색 기능을 제공하는 보조 도구.

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




