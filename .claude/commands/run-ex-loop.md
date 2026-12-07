---
description: 의견정리팀 흐름. 한 회차 원자료를 코딩하고 집계/대조한 뒤 공지팀 작업 폴더를 만들어 /work로 넘긴다. 사용법 /run-ex-loop <회차ID>
---

회차ID: $ARGUMENTS

1. `data/$ARGUMENTS/raw.csv`, `data/$ARGUMENTS/response.csv`가 있는지 확인. 없으면 멈춘다.
2. voice-coder를 불러 `outputs/$ARGUMENTS/coded.csv`를 만든다. 읽을 파일: raw.csv, rules/codebook.md, rules/guardrails.md, rules/schema.md.
3. `python scripts/check_privacy.py outputs/$ARGUMENTS/coded.csv`. 탐지가 있으면 해당 행만 voice-coder에게 다시 익명화시킨다 (최대 2회).
4. `python scripts/build_issues.py $ARGUMENTS` 로 `outputs/$ARGUMENTS/issues.csv`.
5. `python scripts/sample_for_review.py $ARGUMENTS` 로 사람 재코딩 표본.
6. `작업/공지_$ARGUMENTS/`를 만들고 `요청서.md`(팀: 공지팀)와 `자료/`(issues.csv, coded.csv의 익명화문장 열만)를 넣은 뒤 `/work 작업/공지_$ARGUMENTS` 흐름을 따른다.
7. 각 단계를 `logs/audit_log.csv`에 남기고, 표본 재코딩과 공지 승인을 사람에게 요청한 뒤 멈춘다.
