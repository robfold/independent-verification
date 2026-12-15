# 기록 대조

스킬 폴더를 기준으로 Python 3 표준 라이브러리만 쓴다. 아래 예시는 가상 작업이다. 실제 검수에는 입력과 증거 참조를 모두 바꾼다.

```sh
python3 scripts/check.py plan.json result.json
```

계획은 증거를 보기 전에 기준 문서에서 고정한다. 한 파일은 한 빌드와 환경을 다룬다. 필수 사례만 넣고 ID는 고유하게 쓴다.

```json
{"plan":"import-v1","build":"demo-1","environment":"가상 시험","cases":[
  {"id":"retry","expected":"작업 1건"},
  {"id":"repeat","expected":"작업 2건"}
]}
```

결과 형식 1.0에서 관찰 불능은 이유와 확인 시도 기록을 남긴다. 원자료가 없으면 그 사실을 표시하고 증거를 지어내지 않는다.

```json
{"version":"1.0","run_id":"sample-1","plan":"import-v1","build":"demo-1","environment":"가상 시험","cases":[
  {"id":"retry","expected":"작업 1건","observed":"작업 1건","evidence":"가상 기록 A","verdict":"pass"},
  {"id":"repeat","expected":"작업 2건","observed":"조회 불가","evidence":"가상 기록 B","verdict":"hold","reason":"조회 권한 미확인"}
],"verdict":"hold"}
```

- 종료 0은 기록상 통과, 1은 유효한 실패, 2는 보류 또는 입력 오류다. 출력 JSON의 `issues`를 함께 읽는다.
- 계획·빌드·환경이 다르면 전체 보류다. 중복 ID, 바뀐 기대값과 계획 밖 행은 판정 근거에서 제외한다. 다른 필수 행에서 유효한 실패가 확인되면 그 실패가 우선한다.
- 도구는 문자열을 그대로 비교하고 증거 참조를 열거나 실행하지 않는다. 기대와 관찰의 의미, 기준의 독립성, 증거의 진위와 원본의 재시도 이력은 직접 대조한다. 누락을 발견하면 원본은 보존하고, 수정하는 기록에 보류 사유를 남긴다.
