# Independent Verification

구현자가 “완료했다”고 할 때, 무엇을 직접 확인해야 그 말을 믿을 수 있을까?

예를 들어 파일을 가져오는 도중 응답이 끊겼다. 사용자가 재시도하자 화면에 성공이 떴다. 행이 두 번 저장됐을 수도 있다. **성공 화면은 응답을 보여 준다. 저장 건수는 대상 데이터에서 확인한다.** 이 두 증거를 구분하는 것이 독립 검증의 출발점이다.

## 에이전트 스킬로 사용하기

[독립 검증 스킬](skills/independent-verification/SKILL.md)은 한 폴더로 배포할 수 있다. `skills/independent-verification` 폴더를 에이전트의 스킬 디렉터리에 복사한다. Codex에서는 새 대화에서 다음처럼 호출한다.

> $independent-verification 이 변경이 인수 조건을 지키는지 검수해 줘. 재시도와 새 요청을 구분하고, 실제로 확인한 효과와 확인하지 못한 범위를 알려 줘.

> $independent-verification 내장 테스트 실행과 외부 분할 실행을 같은 워커 수로 비교해 줘. 빠진 사례가 있으면 속도 판정을 보류해 줘.

기록 대조에는 Python 3 표준 라이브러리만 필요하다. [계획과 결과 예시](skills/independent-verification/references/records.md)를 참고한다.

## 한 건에 적용하기

1. [검증 계획](templates/plan.md)을 복사한다. 사용자가 기대하는 효과와 반드시 구별할 두 상황을 먼저 적는다.
2. [검사 선택 기준](docs/method.md)으로 그 차이를 잡을 수 있는 가장 간단한 검사를 고른다.
3. [파일 가져오기 예시](examples/import.md)를 참고해 기대값과 관찰값을 대조한다. 보지 못한 사실은 보류로 남긴다.
4. [결과 양식](templates/report.md)에 근거와 남은 위험을 적는다. 자동화할 때는 [결과 형식](verification.schema.json)을 쓴다.

| 지금 판단할 일 | 읽을 곳 |
|---|---|
| 이미 통과한 검사가 실제 오류를 잡는가 | [반례와 결함 주입](docs/method.md#검사의-민감도) |
| 병렬화나 별도 실행기를 도입할 가치가 있는가 | [실행 비용 비교](docs/benchmark.md) |
| 에이전트가 무엇을 입력받고 반환해야 하는가 | [자동화 경계와 검증 예시](docs/automation.md) |

방법론 1.2 · 결과 형식 1.0. 스킬은 프로젝트의 기존 검사를 사용한다. 판정에는 배포 권한이 따르지 않는다.
