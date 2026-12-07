---
description: 한 회차의 의견 원자료로 코딩부터 공지 초안, 검수까지 돌린다. 사용법 /run-ex-loop <회차ID>
---

회차ID: $ARGUMENTS

CLAUDE.md의 "실행 순서" 1~6단계를 그대로 수행한다.

- 입력 파일 `data/$ARGUMENTS/raw.csv`, `data/$ARGUMENTS/response.csv`가 있는지 먼저 확인하고, 없으면 멈춘다.
- 출력 폴더 `outputs/$ARGUMENTS/`를 만든다.
- 각 단계가 끝날 때 logs/audit_log.csv에 한 줄씩 남긴다.
- 6단계에서 담당자에게 넘길 내용을 출력하고 멈춘다. 게시하지 않는다.
