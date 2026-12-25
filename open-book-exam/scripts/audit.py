"""Optional, offline structural checks for the open-book-exam workflow (Python 3.9+)."""
import argparse
import json
import re
from pathlib import Path


def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError("JSON 顶层须为对象")
    return data


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def nonempty(s):
    return isinstance(s, str) and bool(s.strip())


def positive(n):
    return type(n) is int and n > 0


def pages(spec):
    if positive(spec):
        return set(range(1, spec + 1))
    require(nonempty(spec), "页码范围不能为空")
    result = set()
    for part in spec.split(","):
        match = re.fullmatch(r"([1-9]\d*)(?:-([1-9]\d*))?", part.strip())
        require(match, "无效页码范围 " + part)
        a, b = int(match[1]), int(match[2] or match[1])
        require(a <= b, "页码范围倒置 " + part)
        result.update(range(a, b + 1))
    return result


def refs(spec, scope):
    require(nonempty(spec), "缺少原页依据")
    out = set()
    for part in spec.split():
        k, sep, rest = part.partition(":")
        require(sep and k in scope, "未知来源 " + part)
        pp = pages(rest)
        require(pp <= scope[k], "超出本次检查范围 " + part)
        out.update((k, n) for n in pp)
    return out


def bank(data):
    scope = data.get("scope")
    require(isinstance(scope, dict) and scope, "缺少 scope")
    require(all(re.fullmatch(r"[^:\s]+", k) for k in scope), "来源简称不能有冒号或空白")
    scope = {k: pages(v) for k, v in scope.items()}
    qs = data.get("questions")
    require(isinstance(qs, list) and qs, "缺少试题")
    seen = set()
    for i, q in enumerate(qs, 1):
        require(isinstance(q, dict) and nonempty(q.get("ask")), f"第 {i} 题缺题干")
        require(nonempty(q.get("kind")), f"第 {i} 题缺题型")
        norm = "".join(q["ask"].split())
        require(norm not in seen, f"第 {i} 题题干完全重复")
        seen.add(norm)
        require(isinstance(q.get("key"), list) and q["key"] and all(map(nonempty, q["key"])),
                f"第 {i} 题缺评分要点")
        refs(q.get("src"), scope)
    return scope, qs


def check(scope, qs, result):
    total = result.get("pages")
    require(positive(total), "pages 须为成品实际 PDF 页数")
    def target(p):
        return positive(p) and p <= total
    all_pages = {(k, n) for k in scope for n in scope[k]}
    mapped, exceptions, trials = set(), set(), set()
    issues = []
    for entry in result.get("map", []):
        require(isinstance(entry, dict), "map 每项须为对象")
        items = refs(entry.get("src"), scope)
        require(("to" in entry) != ("why" in entry), "每条映射填写 to 或 why，二选一")
        if "to" in entry:
            dest = entry["to"]
            require(isinstance(dest, list) and dest and all(map(target, dest)), "对应成品页为空或越界")
            mapped |= items
        else:
            require(nonempty(entry["why"]), "须写明例外原因")
            exceptions |= items
            print("例外，须人工复核", entry["src"], entry["why"])
    missing = all_pages - mapped - exceptions
    if missing:
        issues.append("无去向的原页 " + " ".join(f"{k}:{p}" for k, p in sorted(missing)))
    if mapped & exceptions:
        issues.append("同一原页同时列入映射和例外，请按部分覆盖说明并复核")
    for r in result.get("trials", []):
        require(isinstance(r, dict), "trials 每项须为对象")
        i, route = r.get("q"), r.get("path")
        require(positive(i) and i <= len(qs) and i not in trials, "试题编号重复或越界")
        trials.add(i)
        require(isinstance(route, list) and route and all(map(target, route)), f"第 {i} 题试翻页码为空或越界")
        require(nonempty(r.get("note")), f"第 {i} 题缺实答证据或卡点")
        dims = {"find": "定位", "answer": "完整作答", "faithful": "课件一致"}
        for field in dims:
            require(type(r.get(field)) is bool, f"第 {i} 题未判定 {field}")
        fail = [name for k, name in dims.items() if not r[k]]
        if fail:
            issues.append(f"第 {i} 题需复核（{'、'.join(fail)}） {r['note']}")
    untested = set(range(1, len(qs)+1)) - trials
    if untested:
        issues.append("未试翻题号 " + str(sorted(untested)))
    print(f"范围 {len(all_pages)} 原页，登记去向 {len(mapped)} 页，例外 {len(exceptions)} 页。"
          f"试翻记录 {len(trials)}/{len(qs)}。")
    for s in issues:
        print(s)
    print("只检查记录结构与已登记的失败项。页内知识点、授权、试翻真实性及答案质量须人工核对。")
    return 1 if issues else 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["blind", "check"])
    p.add_argument("bank", help="仅由出题和复核人员保管的 JSON")
    p.add_argument("other", help="blind 的新题干文件，或 check 的结果 JSON")
    a = p.parse_args()
    try:
        scope, qs = bank(load(a.bank))
        if a.mode == "blind":
            # Deliberately export a whitelist; never reveal rubrics, sources or destinations.
            text = "\n\n".join(f"{i}. {q['ask'].strip()}" for i, q in enumerate(qs, 1))
            with Path(a.other).open("x", encoding="utf-8") as out:
                out.write(text + "\n")
            print(f"已导出 {len(qs)} 道题。移交前检查题干本身没有泄露答案或查阅位置。")
            return 0
        return check(scope, qs, load(a.other))
    except (ValueError, OSError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
