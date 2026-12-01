"""Compare public assets and the complete CCI text library against the release build."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import json
import re
from urllib.request import urlopen, Request

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
deployment = json.loads((ROOT / "deployment.json").read_text(encoding="utf-8"))
source = json.loads((ROOT / "content/fulltexts.json").read_text(encoding="utf-8"))
hosts = [deployment[key] for key in ("githubPagesUrl", "surgeUrl", "vercelUrl")]
files = [p.name for p in sorted((ROOT / "dist").glob("*.html"))] + [
    "gt7.js", "gt7.css", "v6.js", "study.js", "assets/creed-story-apostles.svg",
    "assets/creed-story-nicene.svg", "assets/creed-story-athanasian.svg",
    "media/creeds-24s.mp4", "media/creeds-poster.webp",
]


def check(pair):
    host, path = pair
    url = host + path
    with urlopen(Request(url, headers={"User-Agent":"GTstudy-public-check/7.0"}), timeout=30) as response:
        status, remote = response.status, response.read()
    local = (ROOT / "dist" / path).read_bytes()
    if path.endswith((".html", ".js", ".css", ".svg")):
        remote, local = (item.replace(b"\r\n", b"\n") for item in (remote,local))
    result = {"url":url, "status":status, "matchesBuild":remote == local,
              "sha256":hashlib.sha256(remote).hexdigest()}
    if path == "library.html":
        soup = BeautifulSoup(remote.decode("utf-8"), "html.parser")
        units = 0
        for doc in source["documents"]:
            for number, section in enumerate(doc["sections"], 1):
                block = soup.select_one(f'#{doc["key"]}-{number} .original-body')
                if block and re.sub(r"\s+", "", block.get_text()) == re.sub(r"\s+", "", section["text"]):
                    units += 1
        result["matchedCciUnits"] = units
    return result


with ThreadPoolExecutor(max_workers=6) as pool:
    results = list(pool.map(check, ((host,path) for host in hosts for path in files)))
assert all(row["status"] == 200 and row["matchesBuild"] and row.get("matchedCciUnits",232) == 232 for row in results), results
(ROOT / "qa/v7-public-report.json").write_text(json.dumps(results, indent=2)+"\n",encoding="utf-8")
print(f"Verified {len(hosts)} public hosts, {len(files)} files and 232 CCI units per host")
