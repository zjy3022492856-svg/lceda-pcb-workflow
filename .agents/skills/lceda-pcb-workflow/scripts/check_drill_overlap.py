"""只读筛查单板导出 ZIP 中的重复通孔。格式和边界见 references/review.md。"""
import argparse
import re
import sys
from decimal import Decimal
from zipfile import BadZipFile, ZipFile
from zlib import error as DeflateError

POINT = r"X([+-]?\d+\.\d+)Y([+-]?\d+\.\d+)"
HIT = re.compile(POINT + "(?:G85" + POINT + ")?")
LAYERS = {"PTH_Through": "PLATED", "PTH_Through_Via": "PLATED",
          "NPTH_Through": "NON_PLATED"}


def parse(stream):
    """只接受已识别的公制、绝对坐标、直通钻孔格式。"""
    state = "M48"
    plating = layer = diameter = None
    tools = {}
    hits = []
    for number, raw in enumerate(stream, 1):
        line = raw.decode("utf-8-sig").strip()
        if not line:
            continue
        if line.startswith(";TYPE="):
            if plating is not None:
                raise ValueError("重复的孔型声明")
            plating = line[6:].strip()
            continue
        if line.startswith(";Layer:"):
            if layer is not None:
                raise ValueError("重复的钻孔层声明")
            layer = line[7:].strip()
            continue
        if line.startswith(";"):
            continue

        if state == "M48" and line == "M48":
            state = "units"
        elif state == "units" and line == "METRIC,LZ,0000.000000":
            state = "tools"
        elif state == "tools" and line == "%":
            state = "mode"
        elif state == "tools" and (m := re.fullmatch(r"T(\d+)C(\d+\.\d+)", line)):
            tool, size = int(m[1]), Decimal(m[2])
            if not tool or tool in tools or size <= 0:
                raise ValueError(f"第 {number} 行刀表异常")
            tools[tool] = size
        elif state == "mode" and line == "G05":
            state = "absolute"
        elif state == "absolute" and line == "G90":
            state = "body"
        elif state == "body" and (m := re.fullmatch(r"T(\d+)", line)):
            diameter = tools.get(int(m[1]))
            if diameter is None:
                raise ValueError(f"第 {number} 行刀号未定义")
        elif state == "body" and diameter is not None and (m := HIT.fullmatch(line)):
            start = Decimal(m[1]), Decimal(m[2])
            if m[3] is None:
                points = (start,)
            else:
                end = Decimal(m[3]), Decimal(m[4])
                if start == end:
                    raise ValueError(f"第 {number} 行槽长为零")
                points = tuple(sorted((start, end)))
            hits.append((number, points, diameter))
        elif state == "body" and line == "M30":
            state = "end"
        else:
            raise ValueError(f"第 {number} 行格式或指令不支持，当前阶段 {state}")

    if state != "end" or not hits:
        raise ValueError("钻孔内容为空或不完整")
    if layer not in LAYERS or plating != LAYERS[layer]:
        raise ValueError("通孔层或镀性未知、缺失或不一致")
    return plating, hits


def check(archive):
    seen = {}
    duplicates = conflicts = 0
    files = [f for f in archive.infolist() if f.filename.lower().endswith(".drl")]
    if not files:
        raise ValueError("未找到 .DRL 文件")
    for info in files:
        try:
            with archive.open(info) as stream:
                plating, hits = parse(stream)
        except ValueError as error:
            raise ValueError(f"{info.filename}  {error}") from error
        slots = sum(len(points) == 2 for _, points, _ in hits)
        print(f"{info.filename}  {plating}  圆孔 {len(hits) - slots}  直槽 {slots}")
        for number, points, diameter in hits:
            where = f"{info.filename} L{number} {plating} 直径 {diameter} mm"
            variants = seen.setdefault(points, {})
            spec = (plating, diameter)
            if not variants:
                variants[spec] = where
                continue
            same = spec in variants
            if same:
                old_where = variants[spec]
                duplicates += 1
            else:
                old_where = next(iter(variants.values()))
                variants[spec] = where
                conflicts += 1
            if duplicates + conflicts <= 5 or (not same and conflicts == 1):
                location = " → ".join(f"({x}, {y})" for x, y in points)
                print(f"{'重复' if same else '冲突'} {location} mm  {old_where}  /  {where}")
    print(f"不同位置或槽路径 {len(seen)}  重复 {duplicates}  冲突 {conflicts}")
    print("仅比较 .DRL 的圆心或直槽端点，仍需核对设计孔表并在 CAM 中叠层。")
    return int(bool(duplicates or conflicts))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip", help="同一块板、同一版次的原始或候选制造 ZIP")
    args = parser.parse_args()
    try:
        with ZipFile(args.zip) as archive:
            return check(archive)
    except (BadZipFile, DeflateError, OSError, RuntimeError, ValueError, EOFError) as error:
        print(f"无法完整检查，需人工核对。{error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    # Windows 重定向时，文件名可能含本机代码页无法表示的字符。
    sys.stdout.reconfigure(errors="backslashreplace")
    sys.exit(main())
