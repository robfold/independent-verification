"""Compare a fixed plan to one result. Evidence references are never dereferenced."""
import argparse
import json
from collections import Counter
from pathlib import Path

CONTEXT = {"plan", "build", "environment"}
FIELDS = {"id", "expected"}
VERDICTS = ("pass", "fail", "hold")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("중복 JSON 키")
        result[key] = value
    return result


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def valid(obj, required, optional=frozenset()):
    return (isinstance(obj, dict) and required <= obj.keys() <= required | optional
            and all(text(value) for value in obj.values()))


def header(doc, fields):
    return (isinstance(doc, dict) and isinstance(doc.get("cases"), list)
            and valid({k: v for k, v in doc.items() if k != "cases"}, fields))


def check(plan, result):
    if not header(plan, CONTEXT) or not plan["cases"]:
        return "hold", ["계획 형식 또는 필수 사례 누락"]
    expected = {}
    for row in plan["cases"]:
        if not valid(row, FIELDS) or row["id"] in expected:
            return "hold", ["계획 사례 형식 오류 또는 ID 중복"]
        expected[row["id"]] = row["expected"]
    if (not header(result, CONTEXT | {"version", "run_id", "verdict"})
            or result["version"] != "1.0" or result["verdict"] not in VERDICTS):
        return "hold", ["결과 형식 또는 버전 오류"]
    issues = [key + " 불일치" for key in sorted(CONTEXT) if plan[key] != result[key]]
    if issues:
        return "hold", issues

    rows = result["cases"]
    counts = Counter(r["id"] for r in rows if isinstance(r, dict) and text(r.get("id")))
    for key in sorted(expected.keys() - counts.keys()):
        issues.append("필수 사례 누락 " + key)
    for key in sorted(counts):
        if counts[key] > 1:
            issues.append("중복 ID " + key)
        if key not in expected:
            issues.append("계획 밖 ID " + key)

    states = set()
    for i, row in enumerate(rows, 1):
        if (not valid(row, FIELDS | {"observed", "evidence", "verdict"}, {"reason"})
                or row["verdict"] not in VERDICTS
                or (row["verdict"] == "hold" and "reason" not in row)):
            issues.append(f"결과 {i}행 형식 오류")
            continue
        key = row["id"]
        if counts[key] != 1 or key not in expected:
            continue
        if expected[key] != row["expected"]:
            issues.append("기대값 변경 " + key)
            continue
        states.add(row["verdict"])

    verdict = "fail" if "fail" in states else "hold" if issues or "hold" in states else "pass"
    if result["verdict"] != verdict:
        issues.append("전체 판정 불일치")
        if verdict == "pass":
            verdict = "hold"
    return verdict, issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("result", type=Path)
    args = parser.parse_args()
    try:
        verdict, issues = check(load(args.plan), load(args.result))
    except (OSError, ValueError, RecursionError):
        verdict, issues = "hold", ["입력 파일 또는 JSON 오류"]
    print(json.dumps({"verdict": verdict, "issues": issues, "evidence_verified": False}))
    return VERDICTS.index(verdict)


if __name__ == "__main__":
    raise SystemExit(main())
