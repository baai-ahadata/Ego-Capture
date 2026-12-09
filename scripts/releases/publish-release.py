#!/usr/bin/env python3
"""Maintainer: verify assets locally, then optionally upload to a DRAFT release."""
import argparse,hashlib,json,os,subprocess,time
from pathlib import Path
REPO='EgoOneLabs/Ego-Capture';TAG='headband-suite-20261115'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while b:=f.read(1024*1024):h.update(b)
 return h.hexdigest()
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('asset_dir',type=Path);ap.add_argument('--upload',action='store_true');ap.add_argument('--include-single',action='store_true',help='Compatibility option; the single ZIP is already included by default');ap.add_argument('--parts-only',action='store_true',help='Fallback: upload split volumes instead of the single ZIP');ap.add_argument('--with-parts',action='store_true',help='Also upload split volumes as a backup');ap.add_argument('--direct',action='store_true',help='Only for these gh calls, ignore proxy environment variables');a=ap.parse_args();root=a.asset_dir.resolve()
 manifest=json.loads((root/'SUITE_MANIFEST.json').read_text());items=[manifest['archive'],*manifest['parts'],*manifest['standalone_assets']]
 for item in items:
  if Path(item['name']).name!=item['name']:raise SystemExit('清单包含非文件名路径')
  p=root/item['name']
  if not p.is_file() or p.stat().st_size!=item['bytes'] or sha(p)!=item['sha256']:raise SystemExit('文件缺失或校验失败：'+str(p))
 extra=['SUITE_MANIFEST.json','SHA256SUMS',TAG+'.zip.sha256','RELEASE_NOTES.zh-CN.md']
 if a.parts_only or a.with_parts:extra.append('download-suite.py')
 for n in extra:
  if not (root/n).is_file():raise SystemExit('缺少附件：'+n)
 if a.parts_only and a.include_single:raise SystemExit('--parts-only 与 --include-single 不能同时使用')
 upload_items=[*manifest['standalone_assets']]
 if not a.parts_only:upload_items.append(manifest['archive'])
 if a.parts_only or a.with_parts:upload_items.extend(manifest['parts'])
 files=[root/x['name'] for x in upload_items]+[root/n for n in extra]
 print(f'已核对 {len(files)} 个附件。目标：{REPO} / {TAG}。只创建或更新草稿，不发布，不合并 PR。')
 if not a.upload:
  print('当前仅本地检查。确认后加 --upload 才上传。');return
 env=os.environ.copy()
 if a.direct:
  for k in ['HTTPS_PROXY','HTTP_PROXY','ALL_PROXY','https_proxy','http_proxy','all_proxy']:env.pop(k,None)
 def gh(args,check=True):return subprocess.run(['gh',*args],env=env,capture_output=True,text=True,check=check)
 gh(['api','user'])
 view=gh(['api',f'repos/{REPO}/releases/tags/{TAG}'],False)
 if view.returncode:
  if '404' not in view.stderr:raise SystemExit(view.stderr)
  gh(['release','create',TAG,'--repo',REPO,'--title','头环采集与三项标定完整包 20261115','--draft','--prerelease','--notes-file',str(root/'RELEASE_NOTES.zh-CN.md')])
 else:
  if not json.loads(view.stdout)['draft']:raise SystemExit('同名版本已公开发布；停止修改，请维护者选择新版本号。')
 for p in files:
  local_sha=sha(p)
  for attempt in range(1,4):
   release=json.loads(gh(['api',f'repos/{REPO}/releases/tags/{TAG}']).stdout)
   if not release['draft']:raise SystemExit('版本不再是草稿，停止上传。')
   existing=[x for x in release['assets'] if x['name']==p.name]
   if len(existing)>1:raise SystemExit('同名附件不唯一：'+p.name)
   if existing:
    asset=existing[0]
    if asset['state']=='uploaded':
     if asset.get('digest')=='sha256:'+local_sha and asset['size']==p.stat().st_size:
      print('已上传且校验一致，跳过：'+p.name,flush=True);break
     raise SystemExit('同名已完成附件校验不一致或远端未提供 digest；不会覆盖：'+p.name)
    if asset['state']!='starter':raise SystemExit('未知附件状态：'+p.name)
    gh(['api','--method','DELETE',f"repos/{REPO}/releases/assets/{asset['id']}"])
   print(f'上传 {p.name}，第 {attempt} 次',flush=True)
   result=gh(['release','upload',TAG,'--repo',REPO,str(p)],False)
   if result.returncode==0:
    print('上传请求完成：'+p.name,flush=True)
    # Recheck remote state and digest on the next loop or final pass.
    break
   if attempt==3:raise SystemExit('本次未完成，可重新执行并跳过已完成文件：'+result.stderr)
   time.sleep(3)
 release=json.loads(gh(['api',f'repos/{REPO}/releases/tags/{TAG}']).stdout);remote={x['name']:x for x in release['assets']}
 for p in files:
  x=remote.get(p.name,{})
  if x.get('state')!='uploaded' or x.get('size')!=p.stat().st_size or x.get('digest')!='sha256:'+sha(p):raise SystemExit('远端最终校验未通过：'+p.name)
 print('全部附件已在草稿中校验。请维护者检查并手动发布 Release；本脚本没有发布或合并操作。')
 print(release['html_url'])
if __name__=='__main__':main()
