---
name: minstar-data-visualization
description: Create or review charts for numeric comparisons, trends and distributions. Use project-report for workflow or structure diagrams.
license: MIT
---

# 차트 작성·검토

질문에 맞춰 비교는 막대·점, 시간 변화는 선, 분포는 히스토그램·상자그림 등을 선택한다. 검산한 집계표는 재사용하고 불확실한 수치는 먼저 대조한다.

- 축·단위·그룹을 표시한다. 길이로 크기를 비교하는 막대는 0에서 시작한다. 미산출을 0으로 그리거나 누락 구간을 관측값처럼 이어 그리지 않는다.
- 한국어 글꼴은 출력 환경에 맞춘다. Matplotlib의 한글 글꼴·축 스타일이 필요하면 [figure_style.py](scripts/figure_style.py)의 `style_axis(ax, labels)`를 사용한다.
- SVG 텍스트 선택이 필요하면 `svg.fonttype="none"`으로 저장하고 글자가 텍스트로 남는지 확인한다.
- 저장한 그림을 실제 사용 크기로 열어 한글·잘림·범례를 확인한다. 표식 위치를 눈금과 대조하고 0과 미산출이 구분되는지 확인한다.

문서·영상 전체의 아트 디렉션이 함께 필요할 때만 minstar-visual-design을 선택한다. 차트의 색은 범주·순서·불확실성의 의미를 유지하고, 장식 때문에 축·단위·범례·색 인코딩을 바꾸지 않는다.
