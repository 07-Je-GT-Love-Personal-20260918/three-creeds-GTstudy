"""Compare public files and all CCI original blocks with the workspace build."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import gzip
import hashlib
from http.client import IncompleteRead
import json
import re
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist"
metadata = json.loads((ROOT / "deployment.json").read_text(encoding="utf-8"))
source = json.loads((ROOT / "content/fulltexts.json").read_text(encoding="utf-8"))["documents"]
hosts = [metadata[name] for name in ("githubPagesUrl","surgeUrl","vercelUrl")]
release = metadata["version"].split(".")[0]
files = [""] + [path.name for path in sorted(OUTPUT.glob("*.html"))] + [
    "reading-v8.css","site-v8.css","reading-v8.js","bookmarks-v8.js","memorize-v8.js","study.js","v6.js","search-v8.json",
    "assets/creed-story-apostles.svg","assets/creed-story-nicene.svg","assets/creed-story-athanasian.svg",
    "media/creeds-24s.mp4","media/creeds-poster.webp","connections-v9.css","connections-v9.js",
    "reading-room-v10.css","reading-room-v10.js","original-reading-v11.css","original-reading-v11.js",
]


def compact(text):
    return re.sub(r"\s+", "", text)


def originals(path, data):
    if path != "library.html" and not (path.startswith("reader-") or path.endswith("-study.html")):
        return 0
    soup = BeautifulSoup(data,"html.parser",from_encoding="utf-8")
    if path == "library.html":
        checked = 0
        for doc in source:
            for index, record in enumerate(doc["sections"],1):
                element = soup.select_one(f'#{doc["key"]}-{index} .original-body')
                assert element and compact(element.get_text()) == compact(record["text"]), (path,doc["key"],index)
                checked += 1
        assert checked == 232
        return checked
    if path.startswith("reader-") or path.endswith("-study.html"):
        key = path.removeprefix("reader-").removesuffix(".html").removesuffix("-study")
        expected = next(doc["sections"] for doc in source if doc["key"] == key)
        bodies = soup.select("main .original-body")
        assert len(bodies) == len(expected), (path,len(bodies),len(expected))
        for i,(body,section) in enumerate(zip(bodies,expected,strict=True),1):
            assert compact(body.get_text()) == compact(section["text"]), (path,i)
        return len(expected)
    return 0


def verify(job):
    host, path = job
    file = path or "index.html"
    local = (OUTPUT / file).read_bytes()
    if host == "local":
        return {"url":file,"originalUnits":originals(file,local)}
    url = host+path
    request = Request(url,headers={"Accept-Encoding":"gzip"})
    for attempt in range(3):
        try:
            with urlopen(request,timeout=20) as response:
                remote = response.read()
                if response.headers.get("Content-Encoding") == "gzip":
                    remote = gzip.decompress(remote)
                status = response.status
        except (URLError, TimeoutError, IncompleteRead, EOFError, gzip.BadGzipFile) as error:
            if attempt == 2 or (isinstance(error,HTTPError) and error.code < 500):
                raise RuntimeError(f"Unable to verify {url}") from error
            sleep(attempt+1)
        else:
            break
    if not file.endswith((".mp4",".webp")):
        local,remote = (part.replace(b"\r\n",b"\n") for part in (local,remote))
    assert status == 200 and local == remote, (host,file,status,len(local),len(remote))
    return {"url":host+path,"status":status,"sameBuild":True,"sha256":hashlib.sha256(remote).hexdigest(),
            "originalUnits":originals(file,remote)}


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("--local",action="store_true")
    args=cli.parse_args()
    selected=["local"] if args.local else hosts
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows=list(pool.map(verify,((host,path) for host in selected for path in files)))
    if not args.local:
        (ROOT/f"qa/v{release}-public-report.json").write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8")
    print(f"Verified {len(files)} files on {len(selected)} source(s); all 232 CCI units in combined and individual readers")


if __name__ == "__main__":
    main()
