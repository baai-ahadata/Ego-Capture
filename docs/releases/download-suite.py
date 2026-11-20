#!/usr/bin/env python3
"""Download and verify the public suite release; never installs or executes it."""
import argparse,hashlib,json,shutil,time,urllib.request
from pathlib import Path
REPO='EgoOneLabs/Ego-Capture'
TAG='headband-suite-20261115'
MANIFEST='SUITE_MANIFEST.json'
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while b:=f.read(1024*1024):h.update(b)
 return h.hexdigest()
def valid(p,item):
 return p.is_file() and p.stat().st_size==item['bytes'] and digest(p)==item['sha256']
def download(url,p,item):
 if valid(p,item):print('已完成，跳过：'+p.name,flush=True);return
 for attempt in range(1,5):
  try:
   have=p.stat().st_size if p.is_file() else 0
   if have>=item['bytes']:p.unlink();have=0
   req=urllib.request.Request(url,headers={'Range':f'bytes={have}-'} if have else {})
   with urllib.request.urlopen(req,timeout=60) as response:
    if have and response.status!=206:have=0
    with p.open('ab' if have else 'wb') as f:
     while b:=response.read(1024*1024):f.write(b)
   if not valid(p,item):
    if p.stat().st_size>=item['bytes']:p.unlink()
    raise ValueError('大小或 SHA-256 校验未通过')
   print('已校验：'+p.name,flush=True);return
  except Exception as e:
   print(f'{p.name} 第 {attempt} 次未完成：{e}',flush=True)
   if attempt==4:raise RuntimeError('重新执行本命令可续传；已完成分卷会跳过。') from e
   time.sleep(3)
def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output-dir',type=Path,default=Path.cwd()/'headband-suite-download');a=parser.parse_args()
 root=a.output_dir.expanduser().resolve();root.mkdir(parents=True,exist_ok=True)
 try:
  with urllib.request.urlopen(f'https://api.github.com/repos/{REPO}/releases/tags/{TAG}',timeout=40) as r:release=json.load(r)
 except Exception as e:raise SystemExit('无法读取完整包发布。它可能仍是草稿或尚未发布，也可能连接失败。请查看仓库 Release 状态后重试：'+str(e))
 assets={x['name']:x for x in release['assets']}
 if MANIFEST not in assets:raise SystemExit('发布缺少完整包清单，请等待维护者补齐。')
 with urllib.request.urlopen(assets[MANIFEST]['browser_download_url'],timeout=40) as r:manifest=json.load(r)
 whole=manifest['archive'];parts=manifest['parts'];name=whole['name']
 names=[name]+[x['name'] for x in parts]
 if any(Path(n).name!=n or not n.startswith(TAG+'.zip') for n in names):raise SystemExit('清单文件名不符合本版本约定')
 if len({x['name'] for x in parts})!=len(parts) or not parts:raise SystemExit('清单分卷异常')
 if sum(x['bytes'] for x in parts)!=whole['bytes']:raise SystemExit('分卷总大小与完整包不一致')
 out=root/name
 if valid(out,whole):print('完整包已校验：'+str(out));return
 required=whole['bytes']+sum(x['bytes'] for x in parts if not valid(root/x['name'],x))+512*1024**2
 if shutil.disk_usage(root).free<required:raise SystemExit(f'空间不足：下载及合并建议另有 {required/1024**3:.1f} GiB 可用空间')
 for item in parts:
  if item['name'] not in assets:raise SystemExit('发布缺少分卷：'+item['name'])
  download(assets[item['name']]['browser_download_url'],root/item['name'],item)
 pending=root/(name+'.merging')
 with pending.open('wb') as f:
  for item in parts:
   with (root/item['name']).open('rb') as src:shutil.copyfileobj(src,f,1024*1024)
 if not valid(pending,whole):pending.unlink();raise SystemExit('完整包校验失败，保留分卷，请反馈清单和错误。')
 pending.replace(out);print('完整包已下载、合并并校验：'+str(out));print('请解压后阅读 START_HERE.zh-CN.md，再运行 install-linux.sh。')
if __name__=='__main__':main()
