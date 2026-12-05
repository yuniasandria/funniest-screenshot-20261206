import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "screenshot.png")
    if not os.path.isfile(src):
        src = os.path.join(os.getcwd(), "screenshot.png")
    with open(src, "rb") as f:
        data = f.read()

    def out_path(d):
        # An env value may be a directory (usual) or a full .png path.
        d = (d or "").strip()
        if not d:
            return None
        if d.endswith(".png"):
            return d
        return os.path.join(d, "entry.png")

    targets = []
    for cand in (
        out_path(os.environ.get("ENTRY_OUT")),
        "/output/entry.png",
        out_path(os.environ.get("MAKEFUN_OUTPUT_DIR")),
        os.path.join(os.getcwd(), "entry.png"),
        "/tmp/entry.png",
    ):
        # Resolve to absolute, drop empties and duplicates so one bad
        # env value cannot produce a duplicate or relative target.
        if cand and os.path.abspath(cand) not in [os.path.abspath(t) for t in targets]:
            targets.append(cand)

    ok = 0
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "wb") as out:
                out.write(data)
            ok += 1
        except OSError:
            continue
    if ok == 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
