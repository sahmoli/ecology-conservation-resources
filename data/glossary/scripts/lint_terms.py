#!/usr/bin/env python3
"""Canonical terminology linter and lookup utility."""
from __future__ import annotations
import argparse,json,re,sys
from pathlib import Path
from typing import Any
try:
 sys.stdout.reconfigure(encoding="utf-8")
except Exception:
 pass
try:
 import yaml
except ImportError:
 yaml=None
ROOT=Path(__file__).resolve().parents[1]
GLOSSARY=ROOT/'core/ecology-glossary.yaml'; REF=ROOT/'lexicon/reference-lexicon.jsonl'
SNAKE=re.compile(r'(?<![A-Za-z0-9_])[A-Za-z]+_[A-Za-z0-9_]+(?![A-Za-z0-9_])')

def load_glossary(path=GLOSSARY):
 return (yaml.safe_load(path.read_text(encoding='utf-8')) or {}).get('entries',[])
def visible_lines(text):
 lines=text.splitlines(); out=[]; front=False; code=False
 for i,line in enumerate(lines,1):
  s=line.strip()
  if i==1 and s=='---': front=True; continue
  if front:
   if s=='---': front=False
   continue
  if s.startswith('```'): code=not code; continue
  if code: continue
  clean=re.sub(r'`[^`]*`','',line); clean=re.sub(r'https?://\S+','',clean); clean=re.sub(r'(?<!\S)[\w./-]+\.(?:md|py|csv|json|jsonl|yaml|yml|pdf|docx|xlsx|html|txt|png|svg)(?!\S)','',clean,flags=re.I)
  out.append((i,clean))
 return out

def check(path, glossary_path=GLOSSARY):
 text=path.read_text(encoding='utf-8'); entries=load_glossary(glossary_path); hits=[]
 lines=visible_lines(text)
 # longest first avoids duplicate nested reports
 bad=[]
 for e in entries:
  for term in e.get('forbidden_zh',[]) or []:
   if term: bad.append((term,e))
 for term,e in sorted(bad,key=lambda x:len(x[0]),reverse=True):
  found=[i for i,line in lines if term in line]
  if found: hits.append({'kind':'forbidden_zh','sense_id':e.get('sense_id'),'severity':e.get('severity','warn'),'forbidden':term,'preferred':e.get('zh_pref'),'lines':found,'authority':e.get('authority','')})
 for i,line in lines:
  if not re.search(r'[\u4e00-\u9fff]',line): continue
  for m in SNAKE.finditer(line): hits.append({'kind':'code_leak_snake_case','sense_id':None,'severity':'error','forbidden':m.group(0),'preferred':'\u4f7f\u7528\u89c4\u8303\u4e2d\u6587\u672f\u8bed','lines':[i],'authority':'style-guard'})
 errs=[h for h in hits if h['severity']=='error']; warns=[h for h in hits if h['severity']!='error']
 return {'file':str(path),'glossary_entries':len(entries),'error_count':len(errs),'warn_count':len(warns),'hits':hits}
def lookup(q):
 q=q.casefold(); out=[]
 for e in load_glossary():
  blob=' '.join(str(e.get(k,'')) if not isinstance(e.get(k),list) else ' '.join(map(str,e[k])) for k in ['en_us','en_uk','en_alt','zh_pref','zh_alt','forbidden_zh','domain']).casefold()
  if q in blob: out.append({'source':'canonical','en':e.get('en_us'),'zh':e.get('zh_pref'),'forbidden_zh':e.get('forbidden_zh',[]),'authority':e.get('authority',''),'sense_id':e.get('sense_id')})
 if REF.exists():
  for line in REF.read_text(encoding='utf-8').splitlines():
   try:r=json.loads(line)
   except:continue
   if q in f"{r.get('en','')} {r.get('zh','')} {r.get('domain','')}".casefold(): out.append(r)
   if len(out)>=50: break
 return {'query':q,'count':len(out),'matches':out}
def prompt_pack(source_path=None, exemplar_path=None, glossary_path=GLOSSARY):
 entries=load_glossary(glossary_path)
 if source_path and source_path.exists():
  src=source_path.read_text(encoding='utf-8')
  src_low=src.casefold()
  matched=[]
  for e in entries:
   en_terms=[e.get('en_us',''),e.get('en_uk',''),*(e.get('en_alt') or [])]
   zh_terms=[e.get('zh_pref',''),*(e.get('zh_alt') or [])]
   hit=any(t and re.search(r'(?<![A-Za-z0-9])'+re.escape(t.casefold())+r'(?![A-Za-z0-9])',src_low) for t in en_terms)
   if not hit:
    hit=any(t and t in src for t in zh_terms)
   if hit:
    matched.append(e)
  entries=matched
 lines=['# Ecology terminology prompt pack (positive canonical terms only)']
 for e in entries:
  lines.append(f"- {e.get('zh_pref')} ({e.get('en_us')})")
 if exemplar_path and exemplar_path.exists():
  lines.extend(['',exemplar_path.read_text(encoding='utf-8')])
 return '\n'.join(lines)
def main():
 ap=argparse.ArgumentParser(); g=ap.add_mutually_exclusive_group(required=True); g.add_argument('--check',type=Path);g.add_argument('--lookup');g.add_argument('--prompt-pack',action='store_true');g.add_argument('--blind-review',type=Path); ap.add_argument('--source',type=Path,help='Optional source/outline file for dynamic active terminology recognition'); ap.add_argument('--exemplar',type=Path);ap.add_argument('--json',action='store_true'); args=ap.parse_args()
 if args.check:
  r=check(args.check); print(json.dumps(r,ensure_ascii=False,indent=2)); return 1 if r['error_count'] else 0
 if args.lookup:
  print(json.dumps(lookup(args.lookup),ensure_ascii=False,indent=2)); return 0
 if args.prompt_pack:
  print(prompt_pack(source_path=args.source,exemplar_path=args.exemplar)); return 0
 print('\u8bf7\u4ece\u672f\u8bed\u89c4\u8303\u3001\u79d1\u5b66\u542b\u4e49\u4e0e\u4e2d\u6587\u8868\u8fbe\u5ba1\u9605\u4ee5\u4e0b\u6587\u672c\uff1a\n\n'+args.blind_review.read_text(encoding='utf-8')); return 0
if __name__=='__main__': sys.exit(main())
