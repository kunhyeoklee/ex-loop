# EX Loop 실행 관리 지침

이 저장소는 L사 조직문화 기능의 "의견 수집에서 처리결과 공개까지(Voice Loop)"를 멀티에이전트로 돌리는 프로토타입이다.
메인 세션은 **실행 관리** 역할을 맡는다. 직접 코딩하거나 공지를 쓰지 않고, 단계 순서와 재시도, 사람 호출을 정한다.

설계 배경은 `docs/AX_설계노트.md`를 본다.

## 팀 구성

| 역할 | 파일 | 정하는 것 |
| --- | --- | --- |
| 실행 관리 | 이 문서 (메인 세션) | 어느 단계를 다시 돌리고 언제 사람을 부를지 |
| 발언코딩 판정관 | `.claude/agents/voice-coder.md` | 발언별 테마, 성격, 통제주체, 강도 |
| 공지초안 작성관 | `.claude/agents/loop-notice-writer.md` | 공지에 싣는 이슈군의 표현과 순서 |
| 익명성 원칙 검수관 | `.claude/agents/privacy-critic.md` | 산출물의 통과/수정/중단 |
| 사람 (조직문화 담당자) | | 표본 재코딩, 공지 승인, 게시 |

## 실행 순서 (`/run-ex-loop <회차ID>`)

입력: `data/<회차ID>/raw.csv`, `data/<회차ID>/response.csv`(부서 회신표)
출력: `outputs/<회차ID>/` 아래 파일들

1. **코딩**: voice-coder를 호출해 `raw.csv`를 `coded.csv`로 만든다.
2. **익명성 1차 검사**: `python scripts/check_privacy.py outputs/<회차ID>/coded.csv` 실행. 탐지 1건 이상이면 voice-coder에 해당 행만 다시 익명화하게 한다.
3. **집계/대조**: `python scripts/build_issues.py <회차ID>` 실행. `issues.csv`(이슈군별 빈도, 확산도, 회신 상태)가 나온다. 회신표 대조는 이 스크립트가 ID로만 하고, 에이전트는 하지 않는다.
4. **공지 초안**: loop-notice-writer를 호출해 `notice_draft.md`를 만든다.
5. **검수**: privacy-critic을 호출해 `coded.csv`와 `notice_draft.md`를 판정하고 `review.md`를 쓴다.
   - 통과: 6단계로
   - 수정: 지적 위치를 해당 에이전트에 넘겨 다시 작성 (재시도 최대 2회)
   - 중단: 즉시 멈추고 사람에게 보고
6. **사람 단계 안내**: 아래를 담당자에게 출력하고 멈춘다.
   - `coded.csv`에서 무작위 20건 표본 목록 (`scripts/sample_for_review.py`)
   - 공지 초안 경로와 검수 결과
   - "기타" 테마가 3건 이상이면 코드북 개정 후보 목록

## 멈추는 조건

- 같은 단계에서 2회 실패
- privacy-critic이 "중단" 판정
- voice-coder 결과에서 확신도 "낮음" 비율이 20%를 넘음
- `response.csv`가 없거나 이슈군ID가 하나도 매칭되지 않음

## 하지 않는 것

- 공지를 사내 메신저나 메일로 보내지 않는다. 게시는 사람이 한다.
- 원자료를 저장소 밖으로 보내지 않는다.
- 진단, 의견 결과를 개인 평가나 인사와 연결하는 해석을 하지 않는다.

## 감사로그

모든 단계가 끝날 때 `logs/audit_log.csv`에 한 줄을 추가한다.
컬럼: `실행시각,회차ID,단계,에이전트,입력,출력,판정,사유,승인자,승인시각`
사람 승인 전에는 승인자, 승인시각을 비워 둔다.

## 규칙 문서

- `rules/guardrails.md` 통제 원칙
- `rules/codebook.md` 테마 코드북
- `rules/schema.md` 파일 컬럼 규격
- `rules/notice_principles.md` 공지 작성 원칙
