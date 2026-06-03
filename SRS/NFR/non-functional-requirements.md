# Non-Functional Requirements (NFR)

> Source: `docs/inception/requirements.md` (Non-Functional Requirements section)

| ID | Requirement |
| --- | --- |
| NFR-001 | 장애물 감지 후 cleaner를 끄고 회피 명령을 내리는 반응은 사용자가 체감할 수 없을 정도로 즉시 수행되어야 한다. |
| NFR-002 | 먼지 감지 후 흡입력 증가 시간은 3초를 기준으로 하며, 타이머 오차는 구현 단계에서 명시적으로 관리되어야 한다. |
| NFR-003 | 전원 종료 명령은 청소, 회피, 흡입력 증가 상태보다 우선해야 한다. |
| NFR-004 | 컨트롤러 로직은 하드웨어 상세 제어와 분리되어 단위 테스트가 가능해야 한다. |
| NFR-005 | 모든 핵심 상태 전이는 GTest 기반 단위 테스트로 검증 가능해야 한다. |
| NFR-006 | CI에서는 CMake build, GTest, Cppcheck, clang-tidy, SonarCloud 분석, coverage 수집이 자동으로 수행되어야 한다. |
| NFR-007 | 회피 정책은 좌측 우선 정책을 기본으로 하되, 향후 정책 변경이 가능하도록 controller 내부 의사결정과 actuator 출력이 분리되어야 한다. (CHG-001/Option C: 측면 장애물 입력은 좌측 센서 하나만 사용한다. 좌측 차단 시 우회전 → 전방 재확인 순서로 회피하며, 후진은 우회전 후에도 전방이 막힌 dead-end에서만 사용하되 좌회전으로 원래 방향을 복원한 뒤 열린 뒤쪽으로 후진한다.) |
| NFR-008 | 전원 상태, 청소 상태, 회피 상태, 흡입력 증가 상태는 명확한 상태 모델로 표현되어야 한다. |
| NFR-009 | 잘못된 센서 조합이나 반복 입력에도 controller는 정의되지 않은 motor/cleaner 명령을 출력하지 않아야 한다. |
| NFR-010 | 본 Inception 범위에서는 모터 각도, 속도, 흡입력 세기 등 하드웨어 상세 파라미터를 결정하지 않는다. |
| NFR-011 | Motor 출력(`Forward`, `Backward`, `TurnLeft`, `TurnRight`, `Stop`)과 Cleaner 출력(`Off`, `On`, `PowerUp`)은 서로 독립적으로 결정되어야 한다. Motor 상태 변화는 Cleaner 상태에 영향을 줄 수 있으나(예: 전방 장애물 → cleaner off, 전진 시작 → cleaner on), 반대로 Cleaner 상태 변화는 Motor 상태나 진행을 변경하지 않아야 한다(예: 먼지 감지로 cleaner가 `PowerUp`이 되어도 motor의 전진은 멈추거나 느려지지 않는다). |
