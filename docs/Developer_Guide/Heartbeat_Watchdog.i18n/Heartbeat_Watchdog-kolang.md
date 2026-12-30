> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Heartbeat_Watchdog.md).*

# Heartbeat Watchdog & Incident 스냅샷

## 목적

Aura의 주요 프로세스가 응답 중지하고 자동으로 나중에 분석을위한 진단 정보를 저장 할 때 감지합니다.

## Heartbeat는 어떻게 작동합니까?

- `aura_engine.py`는 `/tmp/sl5_aura/aura_engine.heartbeat`에 현재 유닉스 타임스탬프를 각 5 초 (`scripts/py/func/main.py`의 주요 루프) 씁니다
- 시작 wrapper `scripts/activate-venv_and_run-server.sh`는 다시 시작이 필요한지 결정하기 위해이 파일을 읽습니다.

## Watchdog 스크립트

- 위치: `scripts/monitoring/heartbeat/watchdog_check.sh`
- cron을 통해 매 분 실행
- heartbeat timestamp에 현재 시간을 비교하십시오
- 이야기 임계값: 30 초 (6x 정상적인 쓰기 간격)
- 상태는 `scripts/monitoring/state/heartbeat_status` (`ok` 또는 `stale`)에서 추적하여 모든 stale 체크에 ok에 스냅 샷을 트리거합니다.

## 스냅샷 내용

`scripts/monitoring/snapshot/collect_snapshot.sh`로 전환하면 `incidents/`로 타임 스탬프 된 파일을 작성합니다.

- 프로세스 상태 (`pgrep -af`)
- `log/aura_engine.log`의 마지막 200 라인
- 메모리 (`free -h`) 및 디스크 (`df -h`)
- `dmesg` 꼬리 (시스템 구성에 따라 권한 오류로 실패)
- `uptime`

## 교체

`scripts/monitoring/snapshot/rotate_snapshots.sh`는 가장 최근의 스냅 샷을 유지하고, 이전의 것을 삭제합니다.

## Threshold 조정

`STALE_THRESHOLD_SECONDS`를 `scripts/monitoring/heartbeat/watchdog_check.sh`에서 편집합니다.

## 알려진 제한

`dmesg`는 일부 시스템에 높은 권한이 필요할 수 있습니다. 그래서 snapshot의 dmesg 섹션은 커널 로그 출력 대신 권한 오류를 보여줍니다.

## 관련

`docs/TROUBLESHOOTING.md`는 stale heartbeat의 사용자 인터페이스 단계를 가지고 있습니다.
