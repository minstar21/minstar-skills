# 목적에서 첫 작업까지 / From goal to first task

실제 자료가 없는 첫 사용자를 위한 합성 프로젝트 세 개다. 검토자는 이 원본으로 스킬 선택·설치·첫 작업을 점검했다. 아래 원본에는 정답이나 권장 스킬 이름을 넣지 않았다. 시간·토큰·성능을 비교하는 벤치마크가 아니다.

| 폴더 | 목적 |
|---|---|
| research | 센서 비교 메모에서 관측 수치와 설계 한계 정리 |
| administration | 워크숍 계획의 확정·제안·확인 대기와 후속 작업 정리 |
| code | 취소 주문을 배송비 합계에서 제외하는 작은 수정·회귀 검사 |

1. 폴더 하나를 새 작업 폴더에 복사한다. 라이브러리 원본과 원자료는 보존한다.
2. 복사본 GOAL.md를 읽고 루트 README/START에서 필요한 업무를 고른다. 선택·설치 명령은 라이브러리 루트에서, 첫 작업의 명령은 복사한 프로젝트에서 실행한다.
3. 설치 미리보기와 대상 경로를 확인하고 --apply 성공 뒤 install 결과의 read_after_install 본문을 AI에 읽게 한다. 현재 대화에서 목적의 산출물까지 계속한다. 새 대화로 시작하면 프로젝트 경로·목표도 함께 준다.
4. 각 GOAL.md의 산출물을 열어 원자료와 대조한다. 문서 인쇄 매수·특정 서식까지 필요하면 해당 최종 형식에서 확인한다. 코드 과제는 프로젝트에서 `python -B -m unittest discover -s tests -v`로 확인한다.

설치는 실제 AI 모델을 실행하지 않는다. AI 작업은 사용하는 호스트의 계정·권한·사용량을 따른다. 실제 Gemini·Claude 모델·자동 선택과 사람의 편익은 미측정이다. 첫 독립 AI 사용자의 산출물·선택·막힌 안내와 경계 이탈은 검수 기록 ([공개본 미포함 / not included](https://github.com/minstar21/minstar-skills/blob/main/PUBLICATION.md#historical-private-records))에 따로 보관한다.

## English

These three synthetic projects let you try goal-driven selection, project-only installation and a first real task. They contain original inputs, no answer keys or prescribed skill names. Copy one folder into a new project, read GOAL.md and select the smallest missing procedure. Run selection/install commands from the library root; run project work/tests in the copied project. After install exits 0, explicitly read its read_after_install entries and continue the task. A new session is optional; include the project path and goal when starting one. Preserve originals and inspect the actual output, including page layout if required. No model/API is invoked by the installer; AI execution follows your host account. These are examples, not performance benchmarks or human/native automatic-selection evidence.

[새 합성 과제와 한 페이지 출력 예 / Fresh tasks and one-page output](scoped-first-use/README.md)에서 별도의 연구·행정·코드 입력과 관찰한 제출본을 확인할 수 있습니다. 재시험에는 outputs/를 전달하지 않습니다.
