"""TinySearch Lab — giao diện học & chấm bài chạy trên máy bạn.

Chạy (trong thư mục gốc dự án, đã `conda activate tinysearch`):
    python lab/server.py            # mở http://127.0.0.1:8765
    python lab/server.py --port 9000 --no-browser

- Code bạn viết trên giao diện được LƯU THẲNG vào nen_tang/<module>/bai_tap.py
- Chấm bài bằng pytest thật (cùng test với lệnh `python -m pytest`)
- Chỉ dùng thư viện chuẩn của Python, chỉ mở trên 127.0.0.1 (máy bạn)
"""
import argparse
import ast
import json
import re
import subprocess
import sys
import tempfile
import threading
import webbrowser
import xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEN_TANG = ROOT / "nen_tang"
STATIC = Path(__file__).resolve().parent / "static"
STATE = Path(__file__).resolve().parent / ".progress.json"
LOCK = threading.Lock()
LOCKED = [("04", "Hàm"), ("05", "List & tuple"), ("06", "Dict & set"), ("07", "Thuật toán cơ bản"),
          ("08", "File & dữ liệu"), ("09", "Lỗi & debug"), ("10", "OOP"), ("11", "Iterator & generator"),
          ("12", "Module & testing"), ("13", "Regex"), ("14", "NumPy"), ("15", "Pandas & Matplotlib"),
          ("16", "API & async")]
TEST_TIMEOUT = 12
REPL_TIMEOUT = 6


# ----------------------------------------------------------------- đọc module
def module_dirs():
    return sorted(d for d in NEN_TANG.glob("m[0-9][0-9]_*") if (d / "bai_tap.py").exists())


def mid_of(d):
    return d.name[:3]


def find_dir(mid):
    for d in module_dirs():
        if mid_of(d) == mid:
            return d
    raise KeyError(mid)


TOP = re.compile(r"^\S")  # dòng không thụt lề = hết thân hàm


def func_spans(src):
    """Vị trí (dòng đầu, dòng cuối) của mỗi hàm top-level — dựa trên dòng, chạy được cả khi file lỗi cú pháp."""
    lines = src.split("\n")
    spans, i = {}, 0
    while i < len(lines):
        m = re.match(r"^def (\w+)\s*\(", lines[i])
        if not m:
            i += 1
            continue
        start, j = i, i + 1
        while j < len(lines) and not TOP.match(lines[j]):
            j += 1
        end = j - 1
        while end > start and lines[end].strip() == "":
            end -= 1
        spans[m.group(1)] = (start, end)
        i = j
    return spans


def levels(src):
    lines, lv, out = src.split("\n"), 1, {}
    for i, line in enumerate(lines):
        m = re.search(r"CẤP (\d)", line)
        if line.lstrip().startswith("#") and m:
            lv = int(m.group(1))
        f = re.match(r"^def (\w+)\s*\(", line)
        if f:
            out[f.group(1)] = lv
    return out


def docstring_of(code):
    try:
        node = ast.parse(code).body[0]
        return ast.get_docstring(node) or ""
    except Exception:
        m = re.search(r'"""(.*?)"""', code, re.S)
        return m.group(1).strip() if m else ""


def git_original(path):
    """Nội dung file lúc mới được thêm vào git (để 'Khôi phục đề')."""
    rel = path.relative_to(ROOT).as_posix()
    try:
        h = subprocess.run(["git", "log", "--diff-filter=A", "--format=%H", "--", rel], cwd=ROOT,
                           capture_output=True, text=True, timeout=5).stdout.split()
        if h:
            return subprocess.run(["git", "show", f"{h[-1]}:{rel}"], cwd=ROOT, capture_output=True,
                                  text=True, timeout=5).stdout
    except Exception:
        pass
    return None


def load_module(d):
    src = (d / "bai_tap.py").read_text(encoding="utf-8")
    spans, lv = func_spans(src), levels(src)
    orig = git_original(d / "bai_tap.py")
    ospans = func_spans(orig) if orig else {}
    lines, olines = src.split("\n"), (orig or "").split("\n")
    readme = (d / "README.md").read_text(encoding="utf-8") if (d / "README.md").exists() else ""
    title = re.search(r"^# Module \d+ — (.+)$", readme, re.M)
    exs = []
    for n, (fn, (a, b)) in enumerate(spans.items(), 1):
        code = "\n".join(lines[a:b + 1])
        o = ospans.get(fn)
        exs.append({"n": n, "fn": fn, "lvl": lv.get(fn, 1), "code": code,
                    "doc": docstring_of(o and "\n".join(olines[o[0]:o[1] + 1]) or code),
                    "orig": "\n".join(olines[o[0]:o[1] + 1]) if o else None})
    return {"id": mid_of(d), "num": mid_of(d)[1:], "dir": d.name,
            "path": (d / "bai_tap.py").relative_to(ROOT).as_posix(),
            "title": title.group(1) if title else d.name, "readme": readme, "ex": exs}


def save_func(mid, fn, code):
    d = find_dir(mid)
    p = d / "bai_tap.py"
    with LOCK:
        src = p.read_text(encoding="utf-8")
        spans = func_spans(src)
        if fn not in spans:
            raise KeyError(f"Không thấy hàm {fn} trong {p.name}")
        if not re.match(rf"^def {re.escape(fn)}\s*\(", code):
            raise ValueError(f"Code phải bắt đầu bằng 'def {fn}(' ở đầu dòng")
        a, b = spans[fn]
        lines = src.split("\n")
        lines[a:b + 1] = code.rstrip().split("\n")
        p.write_text("\n".join(lines), encoding="utf-8")


# ----------------------------------------------------------------- chấm bài
def test_name_map(d):
    tsrc = (d / "test_bai_tap.py").read_text(encoding="utf-8")
    names = re.findall(r"^def (test_b(\d+)_\w+)", tsrc, re.M)
    return {int(n): t for t, n in names}


def tidy_failure(text):
    keep = []
    for line in text.split("\n"):
        s = line.rstrip()
        if s.startswith(">"):
            keep.append(s)
        elif s.startswith("E "):
            keep.append("  " + s[1:].strip())
        elif re.search(r"bai_tap\.py:\d+", s):
            keep.append("→ " + s.strip())
    return "\n".join(keep[-25:]) or text[-1500:]


def run_tests(mid, fns):
    d = find_dir(mid)
    mod = load_module(d)
    tmap = test_name_map(d)
    order = {e["fn"]: e["n"] for e in mod["ex"]}
    want = {tmap[order[f]]: f for f in fns if order.get(f) in tmap}
    if not want:
        return []
    src = (d / "bai_tap.py").read_text(encoding="utf-8")
    try:
        compile(src, "bai_tap.py", "exec")
    except SyntaxError as e:
        where = next((fn for fn, (a, b) in func_spans(src).items() if a <= (e.lineno or 0) - 1 <= b), None)
        msg = (f"{type(e).__name__}: {e.msg}\n→ " + (f"ở hàm {where}(), " if where else "") +
               f"dòng {e.lineno} của bai_tap.py:\n    {(e.text or '').rstrip()}\n\n"
               "Cả file không chạy được cho tới khi sửa lỗi này — mọi bài trong module đều bị ảnh hưởng.")
        res = [{"fn": f, "status": "error", "msg": msg, "out": ""} for f in want.values()]
        return res
    with tempfile.TemporaryDirectory() as tmp:
        xml = Path(tmp) / "r.xml"
        expr = " or ".join(want)
        cmd = [sys.executable, "-m", "pytest", str((d / "test_bai_tap.py").relative_to(ROOT)), "-k", expr,
               "-q", "-p", "no:cacheprovider", f"--junitxml={xml}", "-o", "junit_logging=system-out"]
        try:
            proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=TEST_TIMEOUT)
        except subprocess.TimeoutExpired:
            return [{"fn": f, "status": "timeout",
                     "msg": "Chạy quá lâu — có thể bị lặp vô hạn. Kiểm tra điều kiện while có thay đổi sau mỗi vòng không."}
                    for f in want.values()]
        if not xml.exists():
            return [{"fn": f, "status": "error", "msg": (proc.stdout + proc.stderr)[-2000:]} for f in want.values()]
        res, seen = [], set()
        for tc in ET.parse(xml).getroot().iter("testcase"):
            fn = want.get(tc.get("name"))
            if not fn:
                continue
            seen.add(fn)
            r = {"fn": fn, "status": "pass", "msg": "", "out": ""}
            bad = tc.find("failure")
            if bad is None:
                bad = tc.find("error")
            if bad is not None:
                body = (bad.get("message") or "") + "\n" + (bad.text or "")
                if "NotImplementedError" in body:
                    r.update(status="todo", msg="Chưa làm — hãy thay dòng `raise NotImplementedError` bằng code của bạn.")
                elif "SyntaxError" in body or "IndentationError" in body:
                    r.update(status="error", msg="Lỗi cú pháp trong bai_tap.py:\n" + tidy_failure(body))
                else:
                    r.update(status="fail" if bad.tag == "failure" and "AssertionError" in body else "error",
                             msg=tidy_failure(body))
            out = tc.find("system-out")
            if out is not None and out.text:
                txt = "\n".join(l for l in out.text.split("\n") if not re.match(r"^-+ Captured .* -+$", l)).strip()
                r["out"] = txt[-1500:]
            res.append(r)
        for fn in want.values():
            if fn not in seen:
                res.append({"fn": fn, "status": "error", "msg": (proc.stdout + proc.stderr)[-2000:]})
    record_progress(mid, res)
    return res


def record_progress(mid, res):
    with LOCK:
        try:
            st = json.loads(STATE.read_text(encoding="utf-8"))
        except Exception:
            st = {}
        for r in res:
            k = f"{mid}__{r['fn']}"
            if r["status"] == "pass":
                st[k] = True
            elif r["status"] == "todo":
                st.pop(k, None)
            else:
                st[k] = False
        STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")


def progress():
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except Exception:
        return {}


# ----------------------------------------------------------------- REPL
REPL_HIST = {}  # mid -> các đoạn code đã chạy thành công (chạy lại để giữ biến)
REPL_DRIVER = r"""
import ast, contextlib, io, json, sys, traceback
p = json.loads(sys.stdin.read())
sys.path.insert(0, p["root"])
ns = {"__name__": "__repl__"}
try:
    exec("from nen_tang.%s.bai_tap import *" % p["dir"], ns)
except Exception as e:
    print("(không import được bai_tap.py: %s: %s)" % (type(e).__name__, e))
with contextlib.redirect_stdout(io.StringIO()):
    for old in p["hist"]:
        try: exec(old, ns)
        except Exception: pass
src = p["src"]
try:
    tree = ast.parse(src, "<repl>", "exec")
    last = tree.body[-1] if tree.body and isinstance(tree.body[-1], ast.Expr) else None
    if last: tree.body = tree.body[:-1]
    exec(compile(tree, "<repl>", "exec"), ns)
    if last:
        v = eval(compile(ast.Expression(last.value), "<repl>", "eval"), ns)
        if v is not None: print(repr(v))
except SyntaxError as e:
    print("SyntaxError: %s (dòng %s)" % (e.msg, e.lineno)); sys.exit(3)
except Exception as e:
    print("%s: %s" % (type(e).__name__, e)); sys.exit(3)
"""


def run_repl(mid, src, reset):
    d = find_dir(mid)
    if reset:
        REPL_HIST[mid] = []
        return {"ok": True, "out": ""}
    hist = REPL_HIST.setdefault(mid, [])
    payload = json.dumps({"root": str(ROOT), "dir": d.name, "hist": hist, "src": src})
    try:
        proc = subprocess.run([sys.executable, "-I", "-c", REPL_DRIVER], input=payload, capture_output=True,
                              text=True, timeout=REPL_TIMEOUT, cwd=ROOT)
    except subprocess.TimeoutExpired:
        return {"ok": False, "out": "Quá thời gian — có thể lặp vô hạn (hoặc đang chờ input())."}
    ok = proc.returncode == 0
    if ok:
        hist.append(src)
    return {"ok": ok, "out": (proc.stdout + proc.stderr)[-5000:]}


# ----------------------------------------------------------------- git
def git(*args):
    p = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=30)
    return p.returncode, (p.stdout + p.stderr).strip()


def git_status():
    try:
        p = subprocess.run(["git", "status", "--porcelain", "--", "nen_tang"], cwd=ROOT, capture_output=True,
                           text=True, timeout=15)
    except Exception as e:
        return {"ok": False, "changed": [], "msg": str(e)}
    if p.returncode:
        return {"ok": False, "changed": [], "msg": p.stderr.strip()}
    return {"ok": True, "changed": [l[3:] for l in p.stdout.splitlines() if l.strip()], "msg": ""}


def git_commit(message):
    message = (message or "").strip() or "Cập nhật bài tập"
    git("add", "--", "nen_tang")
    code, out = git("commit", "-m", message)
    return {"ok": code == 0, "msg": out[-800:]}


# ----------------------------------------------------------------- HTTP
class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    def guard(self):
        host = (self.headers.get("Host") or "").split(":")[0]
        if host not in ("127.0.0.1", "localhost"):
            self.send(403, {"error": "chỉ mở trên máy này"})
            return False
        return True

    def do_GET(self):
        if not self.guard():
            return
        path = self.path.split("?")[0]
        try:
            if path in ("/", "/index.html"):
                return self.send(200, (STATIC / "index.html").read_bytes(), "text/html; charset=utf-8")
            if path == "/api/modules":
                return self.send(200, {"modules": [load_module(d) for d in module_dirs()],
                                       "locked": [{"num": n, "title": t} for n, t in LOCKED
                                                  if not any(mid_of(d) == "m" + n for d in module_dirs())],
                                       "progress": progress(), "root": ROOT.name})
            if path.startswith("/api/module/"):
                return self.send(200, load_module(find_dir(path.rsplit("/", 1)[1])))
            if path == "/api/git":
                return self.send(200, git_status())
            self.send(404, {"error": "không có"})
        except Exception as e:
            self.send(500, {"error": f"{type(e).__name__}: {e}"})

    def do_POST(self):
        if not self.guard():
            return
        try:
            b = self.body()
            if self.path == "/api/save":
                save_func(b["m"], b["fn"], b["code"])
                return self.send(200, {"ok": True})
            if self.path == "/api/test":
                return self.send(200, {"results": run_tests(b["m"], b["fns"]), "progress": progress()})
            if self.path == "/api/repl":
                return self.send(200, run_repl(b["m"], b.get("src", ""), b.get("reset")))
            if self.path == "/api/commit":
                return self.send(200, git_commit(b.get("message")))
            self.send(404, {"error": "không có"})
        except (KeyError, ValueError) as e:
            self.send(400, {"error": str(e)})
        except Exception as e:
            self.send(500, {"error": f"{type(e).__name__}: {e}"})


def main():
    ap = argparse.ArgumentParser(description="TinySearch Lab")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    a = ap.parse_args()
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), H)
    url = f"http://127.0.0.1:{a.port}"
    print(f"TinySearch Lab đang chạy: {url}   (Ctrl+C để dừng)")
    print(f"Dự án: {ROOT}   Python: {sys.executable}")
    if not a.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng.")


if __name__ == "__main__":
    main()
