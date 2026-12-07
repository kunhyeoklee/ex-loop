"""coded.csv를 이슈군으로 집계하고 response.csv와 ID로 대조한다.
사용법: python scripts/build_issues.py <회차ID>
에이전트가 아니라 스크립트가 하는 이유: ID 매칭은 판단이 필요 없는 일이다 (설계 노트 9장).
"""
import csv
import sys
from collections import defaultdict

THEMES = {}


def load_themes():
    with open("rules/codebook.md", encoding="utf-8") as f:
        for line in f:
            if line.startswith("| T"):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                THEMES[cells[0]] = cells[1]


def main(rid):
    load_themes()
    coded = list(csv.DictReader(open(f"outputs/{rid}/coded.csv", encoding="utf-8")))
    resp = {r["이슈군ID"]: r for r in csv.DictReader(open(f"data/{rid}/response.csv", encoding="utf-8"))}

    groups = defaultdict(list)
    for r in coded:
        if r["강도"] == "긴급":
            continue  # 별도 절차, 공지 대상 아님
        groups[r["테마코드"]].append(r)

    rows = []
    for code, items in groups.items():
        iid = f"{code}-{rid}"
        rr = resp.get(iid, {})
        status = rr.get("회신상태", "미회신") or "미회신"
        basis = rr.get("회신근거", "")
        note = ""
        if status == "반영완료" and not basis:
            status, note = "진행 중", "근거 확인 필요"
        intens = [int(i["강도"]) for i in items if i["강도"].isdigit()]
        rows.append({
            "이슈군ID": iid,
            "테마코드": code,
            "테마명": THEMES.get(code, ""),
            "발언수": len(items),
            "확산부문수": len({i["부문코드"] for i in items}),
            "문제제기수": sum(i["이슈성격"] == "문제제기" for i in items),
            "개선제안수": sum(i["이슈성격"] == "개선제안" for i in items),
            "최대강도": max(intens) if intens else "",
            "회신상태": status,
            "회신근거": basis,
            "회신요지": rr.get("회신요지", ""),
            "비고": note,
        })
    rows.sort(key=lambda r: (-r["발언수"], -r["확산부문수"]))

    with open(f"outputs/{rid}/issues.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    unmatched = [r["이슈군ID"] for r in rows if r["회신상태"] == "미회신"]
    print(f"이슈군 {len(rows)}개, 미회신 {len(unmatched)}개 {unmatched}")
    if len(unmatched) == len(rows):
        print("매칭 0건: 실행 관리 멈춤 조건")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
