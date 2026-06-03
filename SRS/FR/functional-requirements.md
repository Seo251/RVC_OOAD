# Functional Requirements (FR)

> Source: `docs/inception/requirements.md` (Functional Requirements section)  
> CHG-001: Right Sensor removed; obstacle avoidance uses Front + Left sensors only.

| ID | Requirement |
| --- | --- |
| FR-001 | `rvc_controller`는 초기 상태에서 전원이 꺼져 있어야 한다. |
| FR-002 | 전원이 꺼진 상태에서 사용자가 버튼을 누르면 `rvc_controller`는 전원을 켜고 청소 시작 절차를 수행해야 한다. |
| FR-003 | 전원이 켜진 상태에서 사용자가 버튼을 누르면 `rvc_controller`는 motor를 정지시키고 cleaner를 끈 뒤 청소를 종료해야 한다. |
| FR-004 | 전원이 켜지거나 청소 중일 때 `rvc_controller`는 전방 장애물 여부를 확인해야 한다. |
| FR-005 | 전방 장애물이 없으면 `rvc_controller`는 motor를 전진시키고 cleaner를 켜야 한다. |
| FR-006 | 전방 장애물이 감지되면 `rvc_controller`는 장애물 회피 프로세스를 시작해야 한다. |
| FR-007 | 장애물 회피 중에는 cleaner를 꺼야 한다. |
| FR-008 | 장애물 회피 프로세스는 좌측 센서로 좌측 장애물 여부를 확인해야 한다. (CHG-001: 우측 센서가 없으므로 측면 센서는 좌측 하나뿐이다.) |
| FR-009 | 좌측 장애물이 없으면 `rvc_controller`는 motor에 좌회전 명령을 내려야 한다. |
| FR-010 | 좌측 장애물이 있으면 `rvc_controller`는 motor에 우회전 명령을 내려야 한다(우측 센서가 없으므로, 좌측이 막혔을 때 반대쪽인 우측으로 회피를 시도한다). (CHG-001) |
| FR-011 | 우회전이 완료되면 `rvc_controller`는 전방 장애물 여부를 다시 확인해야 한다(이때의 전방은 회전 전의 우측 방향이며, 전방 센서로 우측 가용 여부를 간접 판단한다). (CHG-001) |
| FR-012 | 우회전 후 전방 장애물이 없으면(= 우측이 비어 있었던 경우) `rvc_controller`는 후진 없이 전진 청소로 복귀해야 한다. (CHG-001) |
| FR-013 | 우회전 후에도 전방 장애물이 있으면(= 전방·좌측·우측이 모두 막힌 dead-end) `rvc_controller`는 우회전으로 이미 방향을 틀어 등진 좌측 장애물로 후진하지 않도록, 먼저 좌회전 명령으로 원래 진행 방향을 복원한 뒤 열린 뒤쪽으로 후진 명령을 내리고 회피 프로세스를 다시 시작해야 한다. (CHG-001, Option C) |
| FR-014 | 장애물 회피 프로세스가 종료되면 `rvc_controller`는 다시 motor를 전진시키고 cleaner를 켜야 한다. |
| FR-015 | 전진 중 전방 먼지가 감지되면 `rvc_controller`는 motor의 전진 동작을 멈추거나 지연시키지 않은 채 cleaner의 흡입력만 3초 동안 증가시켜야 한다. |
| FR-016 | 흡입력 증가 후 3초가 지나면 `rvc_controller`는 cleaner의 흡입력을 정상화해야 하며, 이 변경은 motor의 전진 동작에 영향을 주지 않아야 한다. |
| FR-017 | 흡입력 증가 중 전방 장애물이 감지되면 `rvc_controller`는 증가된 시간을 저장하지 않고 즉시 cleaner를 끄고 장애물 회피 프로세스를 시작해야 한다. |
| FR-021 | 흡입력 증가 중 다시 먼지가 감지되면 `rvc_controller`는 이전 타이머를 폐기하고 그 시점부터 다시 3초 타이머를 시작해야 한다. 이 재시작은 motor 동작에 영향을 주지 않는다. |
| FR-018 | `rvc_controller`는 motor 명령을 `Forward`, `Backward`, `TurnLeft`, `TurnRight`, `Stop` 중 하나로 출력해야 한다. |
| FR-019 | `rvc_controller`는 cleaner 명령을 `Off`, `On`, `PowerUp` 중 하나로 출력해야 한다. |
| FR-020 | `rvc_controller`는 전방 센서, 좌측 센서, 먼지 센서, 사용자 버튼 입력을 처리해야 한다. (CHG-001: 우측 센서 입력 제거) |
