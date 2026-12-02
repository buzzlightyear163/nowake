import subprocess, os
from playwright.sync_api import sync_playwright
FPS = 30
CHUNKS = [(0, 5), (5, 9), (9, 13.6), (13.6, 20), (20, 26)]
ENC = ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart"]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    pg.goto("file:///home/claude/nowake/video/film.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    files = []
    import sys
    ONLY = [int(v) for v in sys.argv[1:]] or list(range(len(CHUNKS)))
    for i, (a, z) in enumerate(CHUNKS):
        if i not in ONLY: files.append(f's{i}.mp4'); continue
        tmp, fin = f"s{i}.tmp.mp4", f"s{i}.mp4"
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-"] + ENC + [tmp], stdin=subprocess.PIPE)
        n0, n1 = round(a * FPS), round(z * FPS)
        for n in range(n0, n1):
            pg.evaluate(f"render({n / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close()
        if ff.wait() == 0: os.replace(tmp, fin); files.append(fin); print("scene", i, "ok", n1 - n0, "frames", flush=True)
        else: raise SystemExit(f"scene {i} failed")
    b.close()
open("list.txt", "w").write("".join(f"file '{f}'\n" for f in files))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c", "copy", "-movflags", "+faststart", "nowake-launch.tmp.mp4"], check=True)
os.replace("nowake-launch.tmp.mp4", "nowake-launch.mp4")
print("done")
