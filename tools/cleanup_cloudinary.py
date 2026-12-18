#!/usr/bin/env python3
"""Cloudinary에서 'photobooth' 태그가 붙은 사진 중 오래된 것을 지운다.

환경 변수
  CLOUDINARY_CLOUD_NAME   클라우드 이름 (예: jhjioj0j)
  CLOUDINARY_API_KEY      API Key    (GitHub 저장소 Secrets에 넣기)
  CLOUDINARY_API_SECRET   API Secret (GitHub 저장소 Secrets에 넣기)
  MAX_AGE_MINUTES         이보다 오래된 사진을 지움 (기본 60)
  TAG                     지울 사진의 태그 (기본 photobooth)
"""
import base64, json, os, sys, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

cloud = os.environ["CLOUDINARY_CLOUD_NAME"]
missing = [k for k in ("CLOUDINARY_API_KEY", "CLOUDINARY_API_SECRET") if not os.environ.get(k)]
if missing:
    sys.exit("열쇠가 비어 있어요: " + ", ".join(missing)
             + "\nGitHub 저장소 Settings → Secrets and variables → Actions → Repository secrets 에 API_KEY, API_SECRET 이름으로 넣어주세요.")
auth = base64.b64encode(f'{os.environ["CLOUDINARY_API_KEY"]}:{os.environ["CLOUDINARY_API_SECRET"]}'.encode()).decode()
max_age = int(os.environ.get("MAX_AGE_MINUTES", "60"))
tag = os.environ.get("TAG", "photobooth")
base = f"https://api.cloudinary.com/v1_1/{cloud}"


def call(method, path, params):
    url = f"{base}{path}?{urllib.parse.urlencode(params, doseq=True)}"
    req = urllib.request.Request(url, method=method, headers={"Authorization": f"Basic {auth}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


cutoff = datetime.now(timezone.utc) - timedelta(minutes=max_age)
grand_total = grand_old = grand_deleted = 0
for kind in ("image", "video"):  # 사진과 '움직이는 네컷' 영상 모두
    old, cursor, total = [], None, 0
    while True:
        params = {"max_results": 500}
        if cursor:
            params["next_cursor"] = cursor
        page = call("GET", f"/resources/{kind}/tags/{urllib.parse.quote(tag)}", params)
        for r in page.get("resources", []):
            total += 1
            made = datetime.strptime(r["created_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            if made < cutoff:
                old.append(r["public_id"])
        cursor = page.get("next_cursor")
        if not cursor:
            break
    deleted = 0
    for i in range(0, len(old), 100):
        res = call("DELETE", f"/resources/{kind}/upload", {"public_ids[]": old[i:i + 100]})
        deleted += sum(1 for v in res.get("deleted", {}).values() if v == "deleted")
    print(f"[{kind}] '{tag}' {total}개 중 {max_age}분 지난 {len(old)}개 → {deleted}개 삭제")
    grand_total += total; grand_old += len(old); grand_deleted += deleted

if grand_deleted < grand_old:
    sys.exit(1)
