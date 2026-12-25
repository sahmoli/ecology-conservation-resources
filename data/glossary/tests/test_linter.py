import json,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).parents[1]; L=ROOT/"scripts/lint_terms.py"
def run(tmp_path,text):
 p=tmp_path/"tmp-lint.md"; p.write_text(text,encoding="utf8"); return subprocess.run([sys.executable,str(L),"--check",str(p)],capture_output=True,text=True,encoding="utf8")
def test_linter_hits(tmp_path):
 p=run(tmp_path,"\u751f\u6001\u9f9b value_name"); assert p.returncode==1; assert "forbidden_zh" in p.stdout and "code_leak" in p.stdout
def test_exemptions(tmp_path):
 p=run(tmp_path,"```\n\u751f\u6001\u9f9b value_name\n```\nURL https://x.org/a_b.md\n"); assert p.returncode==0
def test_lookup_prompt(tmp_path):
 p=subprocess.run([sys.executable,str(L),"--lookup","occupancy model"],capture_output=True,text=True,encoding="utf8"); assert p.returncode==0 and "matches" in p.stdout
 p=subprocess.run([sys.executable,str(L),"--prompt-pack"],capture_output=True,text=True,encoding="utf8")
 assert p.returncode==0 and "\u751f\u6001\u4f4d" in p.stdout and "avoid:" not in p.stdout and "\u751f\u6001\u9f9b" not in p.stdout
 src=tmp_path/"outline.md"; src.write_text("We study keystone species and niche shift in alpine ecosystems.\n",encoding="utf8")
 p2=subprocess.run([sys.executable,str(L),"--prompt-pack","--source",str(src)],capture_output=True,text=True,encoding="utf8")
 assert p2.returncode==0 and "\u5173\u952e\u79cd (keystone species)" in p2.stdout and "\u751f\u6001\u4f4d\u504f\u79fb (niche shift)" in p2.stdout
 assert "\u683c\u6797\u5948\u5c14\u751f\u6001\u4f4d" not in p2.stdout
