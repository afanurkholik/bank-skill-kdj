import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import vedit as V

def build_base(plan, base):
    """Potong per segmen (hemat memori), gabung, lalu grade + rantai suara."""
    d = os.path.join(os.path.dirname(base), "_segs"); os.makedirs(d, exist_ok=True)
    lst = []
    for i, (a, b) in enumerate(plan["segments"]):
        o = os.path.join(d, f"s{i:03d}.mkv"); lst.append(o)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-i", plan["source"], "-t", f"{b - a:.3f}",
                        "-vf", "fps=30", "-af", f"afade=t=in:d=0.02,afade=t=out:st={max(0, b - a - 0.03):.3f}:d=0.03",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-c:a", "pcm_s16le", o], check=True)
    open(os.path.join(d, "list.txt"), "w").write("".join(f"file '{x}'\n" for x in lst))
    cat = os.path.join(d, "cat.mkv")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(d, "list.txt"), "-c", "copy", cat], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cat, "-vf", V.GRADES[plan.get("grade", "joe")] + ",fps=30", "-af", V.VOICE,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", "-b:a", "192k", base], check=True)

