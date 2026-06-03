# SRS (Software Requirements Specification)

RVC Controller 요구사항·설계 산출물을 유형별로 모아 둔 폴더입니다.  
원본은 `docs/inception/`, `docs/elaboration/` 에 있으며, 여기는 **복사본**입니다.

| 폴더 | 내용 | 원본 경로 |
| --- | --- | --- |
| **Use Case Diagram** | Use Case Diagram (PlantUML) | `docs/inception/diagrams/use-case-diagram.puml` |
| **Use Case** | Inception UC + Elaboration 상세 UC | `docs/inception/requirements.md`, `docs/elaboration/use-case-details.md` |
| **FR** | Functional Requirements | `docs/inception/requirements.md` |
| **NFR** | Non-Functional Requirements | `docs/inception/requirements.md` |
| **SSD** | System Sequence Diagrams | `docs/inception/diagrams/ssd-*.puml` |
| **System Operation(Interface)** | 시스템 오퍼레이션 계약 (PlantUML + 상세 문서) | `docs/elaboration/diagrams/system-operation-contracts.puml`, `use-case-details.md` |
| **Domain Model** | Domain Model (PlantUML) | `docs/inception/diagrams/domain-model.puml` |
| **SD** | OOD Sequence Diagrams | `docs/elaboration/diagrams/ood-sequence-*.puml` |
| **Class Diagram** | OOD Class Diagram | `docs/elaboration/diagrams/ood-class-diagram.puml` |

원본을 수정할 때는 `docs/` 쪽을 기준으로 하고, 필요 시 이 폴더를 다시 동기화하세요.

## PNG보내기

각 `.puml`과 **같은 폴더**에 `.png`가 있습니다 (PlantUML 로컬 렌더).

다시 생성:

```powershell
.\scripts\render_puml_to_png.ps1
```

한글은 `Malgun Gothic`(맑은 고딕) + UTF-8로 렌더합니다 (`scripts/plantuml.config`, 각 폴더의 `korean-font.puml` include).

또는 (최초 1회 `.tools` JDK·plantuml.jar 필요):

```powershell
.\scripts\render_puml_to_png.ps1
```
