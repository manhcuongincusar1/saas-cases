"""Build youtube-other/<handle>/<date>_<slug>/ folders from Chrome-panel raw JSON + yt-dlp meta.

python3 -I build.py <scratch_dir> <out_root> <id> [<id> ...]
  scratch_dir has raw/<id>.json (from grab.js), meta/<id>.json (yt-dlp -j), covers/<id>.jpg
Writes meta.json, transcript-raw.json, transcript.md, imgs/cover.jpg; self-checks text; prints README rows.
"""
import json
import os
import re
import shutil
import sys
import unicodedata

SCR, OUT = sys.argv[1], sys.argv[2]
IDS = sys.argv[3:]
SRC = "YouTube transcript panel via Chrome (segments ~8s), SHA-256 verified"


def slugify(title, cap=80):
    t = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9\s-]", "", t)
    t = re.sub(r"[\s-]+", "-", t).strip("-")
    if len(t) > cap:
        t = t[:cap].rsplit("-", 1)[0]
    return t


def hms(s):
    s = int(s)
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def dur(s):
    s = int(s)
    h, m, sec = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"


def first_para(desc):
    p = desc.strip().split("\n\n")[0]
    return re.sub(r"\s+", " ", p).strip()


def build(vid):
    raw = json.load(open(os.path.join(SCR, "raw", vid + ".json"), encoding="utf-8"))
    y = json.load(open(os.path.join(SCR, "meta", vid + ".json"), encoding="utf-8"))
    segs = [s for s in raw["segments"] if s["text"]]
    total = int(y.get("duration") or 0)
    rows = []
    for i, s in enumerate(segs):
        nxt = segs[i + 1]["start"] if i + 1 < len(segs) else max(total, s["start"] + 1)
        rows.append({"text": s["text"], "start": s["start"], "duration": max(nxt - s["start"], 0)})

    chapters = [{"title": c["title"], "start": int(c["start_time"]), "end": int(c["end_time"])}
                for c in (y.get("chapters") or [])]
    subs = y.get("subtitles") or {}
    lang = (y.get("language") or "en").split("-")[0]
    manual = any(k.split("-")[0] == lang for k in subs)
    handle = y.get("uploader_id") or y.get("channel_handle") or "@unknown"
    date = y["upload_date"]
    date = f"{date[:4]}-{date[4:6]}-{date[6:]}"
    folder = os.path.join(OUT, handle.lstrip("@"), f"{date}_{slugify(y['title'])}")
    os.makedirs(os.path.join(folder, "imgs"), exist_ok=True)
    shutil.copyfile(os.path.join(SCR, "covers", vid + ".jpg"), os.path.join(folder, "imgs", "cover.jpg"))

    meta = {
        "videoId": vid, "title": y["title"], "channel": y.get("channel"), "channelHandle": handle,
        "channelId": y.get("channel_id"), "description": y.get("description", ""), "duration": total,
        "publishDate": date, "viewCount": y.get("view_count"), "url": f"https://www.youtube.com/watch?v={vid}",
        "coverImage": "imgs/cover.jpg", "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg",
        "language": {"code": lang, "name": "English" if lang == "en" else lang, "isGenerated": not manual},
        "transcriptSource": SRC, "chapters": chapters,
    }
    json.dump(meta, open(os.path.join(folder, "meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump(rows, open(os.path.join(folder, "transcript-raw.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    # sections: chapters, else one block
    secs = chapters or [{"title": "Transcript", "start": 0, "end": total or 10 ** 9}]
    lines = ["---", f"title: {json.dumps(y['title'], ensure_ascii=False)}", f"channel: {y.get('channel')}",
             f"date: {date}", f'url: "{meta["url"]}"', "cover: imgs/cover.jpg",
             f"description: {json.dumps(first_para(y.get('description', '')), ensure_ascii=False)}",
             f"language: {lang}", "---", "", f"# {y['title']}", "", first_para(y.get("description", "")), ""]
    if chapters:
        lines += ["## Table of Contents", ""] + [f"* [{hms(c['start'])}] {c['title']}" for c in chapters] + ["", ""]
    lines += ["![cover](imgs/cover.jpg)", ""]
    used = 0
    for si, sec in enumerate(secs):
        last = si == len(secs) - 1
        chunk = [r for r in rows if r["start"] >= sec["start"] and (last or r["start"] < secs[si + 1]["start"])]
        if si == 0:
            chunk = [r for r in rows if last or r["start"] < secs[1]["start"]]
        lines += [f"## [{hms(sec['start'])}] {sec['title']}", ""]
        para, p0 = [], None
        for j, r in enumerate(chunk):
            if not para:
                p0 = r["start"]
            para.append(r)
            end = r["start"] + r["duration"]
            if (end - p0 >= 20 and re.search(r"[.?!]['\"”]?$", r["text"])) or end - p0 >= 45 or j == len(chunk) - 1:
                lines += [" ".join(x["text"] for x in para) + f" [{hms(p0)} → {hms(end)}]", ""]
                used += len(para)
                para = []
    assert used == len(rows), (vid, used, len(rows))
    md = "\n".join(lines) + "\n"
    open(os.path.join(folder, "transcript.md"), "w", encoding="utf-8").write(md)

    # self-check: transcript text in md == segment texts joined
    body = md.split("![cover](imgs/cover.jpg)", 1)[1]
    paras = [re.sub(r" \[\d\d:\d\d:\d\d → \d\d:\d\d:\d\d\]$", "", ln) for ln in body.split("\n")
             if ln and not ln.startswith("## ")]
    assert " ".join(paras) == " ".join(r["text"] for r in rows), vid + ": text mismatch"
    rel = os.path.relpath(folder, OUT)
    print(f"| {date} | {y.get('channel')} ({handle}) | [{y['title']}]({rel}/transcript.md) · "
          f"[▶](https://www.youtube.com/watch?v={vid}) | {dur(total)} | |")


for v in IDS:
    build(v)
