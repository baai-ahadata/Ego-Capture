#!/usr/bin/env python3
"""Verify public primary installers before marking README download links available."""
from pathlib import Path
import json,urllib.request,urllib.error
ROOT=Path(__file__).resolve().parents[2]
REPO='EgoOneLabs/Ego-Capture';TAG='headband-suite-20261115'
def main():
 expected=json.loads((ROOT/'docs/manifests/SUITE_MANIFEST.json').read_text())
 try:
  with urllib.request.urlopen(f'https://api.github.com/repos/{REPO}/releases/tags/{TAG}',timeout=40) as r:release=json.load(r)
 except urllib.error.HTTPError as e:
  if e.code==404:raise SystemExit('新完整包尚未公开，或公开接口无法访问该版本。不要启用下载直链。')
  raise
 if release.get('draft') or not release.get('published_at'):raise SystemExit('版本尚未公开发布，不启用下载链接。')
 assets={a['name']:a for a in release['assets']}
 for item in [expected['archive'],*expected['standalone_assets']]:
  a=assets.get(item['name'],{})
  if a.get('state')!='uploaded' or a.get('size')!=item['bytes'] or a.get('digest')!='sha256:'+item['sha256']:raise SystemExit('公开附件缺失或校验不一致：'+item['name'])
 if assets.get('SHA256SUMS',{}).get('state')!='uploaded':raise SystemExit('公开校验文件缺失：SHA256SUMS')
 print('公开下载入口检查通过。以下链接来自实际 Release；只更新下载 README 即可。')
 print(release['html_url'])
 for item in [expected['archive'],*expected['standalone_assets']]:print(f"[{item['name']}]({assets[item['name']]['browser_download_url']})")
if __name__=='__main__':main()
