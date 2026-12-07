"""사람 재코딩용 표본 20건을 뽑는다. 정답 코드는 숨긴 시트를 만든다.
사용법: python scripts/sample_for_review.py <회차ID> [표본수]
"""
import csv
import random
import sys

rid = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 20
rows = list(csv.DictReader(open(f"outputs/{rid}/coded.csv", encoding="utf-8")))
random.seed(rid)
pick = random.sample(rows, min(n, len(rows)))
with open(f"outputs/{rid}/review_sample.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["발언ID", "익명화문장", "사람_테마코드", "사람_이슈성격", "일치여부"])
    for r in pick:
        w.writerow([r["발언ID"], r["익명화문장"], "", "", ""])
print(f"표본 {len(pick)}건 -> outputs/{rid}/review_sample.csv")
