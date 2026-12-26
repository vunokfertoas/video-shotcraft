import sys, pathlib, json
def main():
    a=sys.argv[1:]; d=pathlib.Path(a[-1] if a else ".")
    files=sorted([p.name for p in d.glob("*") if p.suffix.lower() in (".png",".jpg",".jpeg",".webp")]) if d.is_dir() else []
    shots=[{"shot":i+1,"source":f,"duration":3,"vo":f"Show {f}"} for i,f in enumerate(files) or [("screen1.png",)]]
    if not files: shots=[{"shot":1,"source":"placeholder","duration":3,"vo":"intro"}]
    print(json.dumps({"shots":shots,"total_seconds":sum(s["duration"] for s in shots)}, ensure_ascii=False, indent=1))
if __name__=="__main__": main()
