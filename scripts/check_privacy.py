"""익명성 1차 정규식 검사. 탐지 결과를 표로 출력한다.
사용법: python scripts/check_privacy.py <파일> [<파일> ...]
정규식이 0건이어도 익명성을 보장하지 않는다. 우회 지칭은 사람이 본다.
"""
import re
import sys

PATTERNS = {
    "직급+성": re.compile(r"(?<![가-힣])[김이박최정강조윤장임한오서신권황안송류홍전고문손양배백허남심노하곽성차주우구민유진지엄채원천방공현함변염여추도소석선설마길연위표명기반왕금옥육인맹제모남궁]\s?(팀장|부장|차장|과장|대리|사원|매니저|책임|선임|수석)"),
    "사번": re.compile(r"\b\d{6,8}\b"),
    "부서명": re.compile(r"[가-힣A-Za-z]{2,}(팀|본부|센터|부문)(?![가-힣장원])"),
    "이메일": re.compile(r"[\w.]+@[\w.]+"),
    "평가연동": re.compile(r"(평가에\s?반영|인사에\s?반영|고과|승진에\s?불이익)"),
}
ALLOW = {"조직문화팀", "담당부서", "회의실"}


def scan(path):
    hits = []
    with open(path, encoding="utf-8") as f:
        for no, line in enumerate(f, 1):
            for label, pat in PATTERNS.items():
                for m in pat.finditer(line):
                    if m.group(0) in ALLOW:
                        continue
                    hits.append((path, no, label, m.group(0)))
    return hits


def main(paths):
    hits = [h for p in paths for h in scan(p)]
    print("| 파일 | 줄 | 항목 | 탐지 |")
    print("| --- | --- | --- | --- |")
    for h in hits:
        print(f"| {h[0]} | {h[1]} | {h[2]} | {h[3]} |")
    print(f"\n정규식 탐지 {len(hits)}건. 사람 전문 검토 필요.")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
