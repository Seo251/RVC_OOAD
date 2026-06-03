# Use Cases (Inception)

> Source: `docs/inception/requirements.md` (Use Cases section)

## UC-001 Start Cleaning

| Field | Description |
| --- | --- |
| Primary Actor | User |
| Supporting Actors | Front Sensor, Motor, Cleaner |
| Trigger | 전원이 꺼진 상태에서 사용자가 버튼을 누른다. |
| Preconditions | `rvc_controller` 전원이 꺼져 있다. |
| Postconditions | 전원이 켜지고, 전방 장애물이 없으면 전진 청소가 시작된다. |
| Main Success Scenario | 1. User가 power button을 누른다.<br>2. `rvc_controller`가 전원 상태를 `On`으로 변경한다.<br>3. `rvc_controller`가 전방 장애물 여부를 확인한다.<br>4. 전방 장애물이 없다.<br>5. `rvc_controller`가 Motor에 `Forward` 명령을 보낸다.<br>6. `rvc_controller`가 Cleaner에 `On` 명령을 보낸다. |
| Extensions | 3a. 전방 장애물이 있으면 UC-003을 수행한다. |

## UC-002 Stop Cleaning

| Field | Description |
| --- | --- |
| Primary Actor | User |
| Supporting Actors | Motor, Cleaner |
| Trigger | 전원이 켜진 상태에서 사용자가 버튼을 누른다. |
| Preconditions | `rvc_controller` 전원이 켜져 있다. |
| Postconditions | Motor가 정지하고 Cleaner가 꺼지며 전원이 꺼진 상태가 된다. |
| Main Success Scenario | 1. User가 power button을 누른다.<br>2. `rvc_controller`가 진행 중인 청소, 회피, 흡입력 증가 동작을 종료한다.<br>3. `rvc_controller`가 Motor에 `Stop` 명령을 보낸다.<br>4. `rvc_controller`가 Cleaner에 `Off` 명령을 보낸다.<br>5. `rvc_controller`가 전원 상태를 `Off`로 변경한다. |

## UC-003 Avoid Obstacle

| Field | Description |
| --- | --- |
| Primary Actor | Front Sensor |
| Supporting Actors | Left Sensor, Motor, Cleaner (CHG-001: Right Sensor 제거) |
| Trigger | 전원이 켜져 있거나 청소 중일 때 전방 장애물이 감지된다. |
| Preconditions | `rvc_controller` 전원이 켜져 있다. |
| Postconditions | 장애물 회피 후 전진 청소 상태로 복귀한다. |
| Main Success Scenario | 1. Front Sensor가 전방 장애물을 감지한다.<br>2. `rvc_controller`가 Cleaner에 `Off` 명령을 보낸다.<br>3. `rvc_controller`가 Left Sensor를 확인한다.<br>4. 좌측 장애물이 없다.<br>5. `rvc_controller`가 Motor에 `TurnLeft` 명령을 보낸다.<br>6. 회피가 종료된다.<br>7. `rvc_controller`가 Motor에 `Forward` 명령을 보낸다.<br>8. `rvc_controller`가 Cleaner에 `On` 명령을 보낸다. |
| Extensions | 4a. 좌측 장애물이 있으면 `TurnRight` (우측으로 회피 시도).<br>4a1. 우회전 완료 후 Front Sensor로 전방 재확인.<br>4a2. 전방 clear → 후진 없이 Forward + On 복귀.<br>4a3. dead-end → TurnLeft(방향 복원) → Backward → 회피 재시작. |

## UC-004 Power Up Cleaning On Dust

| Field | Description |
| --- | --- |
| Primary Actor | Dust Sensor |
| Supporting Actors | Cleaner, Timer, Motor |
| Trigger | 전진 중 전방 먼지가 감지된다. |
| Preconditions | `rvc_controller` 전원이 켜져 있고 Motor가 전진 중이며 Cleaner가 켜져 있다. |
| Postconditions | 3초 동안 motor 전진 유지, cleaner 흡입력 증가 후 정상화. |
| Main Success Scenario | 1. Dust Sensor가 먼지를 감지한다.<br>2. Cleaner `PowerUp` (motor 명령 없음).<br>3. 3초 타이머 시작.<br>4. Motor `Forward` 유지.<br>5. 3초 경과.<br>6. Cleaner `On` 복귀 (motor 전진 계속). |
| Extensions | 3a. 전방 장애물 → cleaner Off, UC-003.<br>4a. 중복 먼지 → 타이머 3초 리셋 (FR-021). |
