from __future__ import annotations
import argparse,json
from pathlib import Path
from . import __version__
from .scanner import compare_baseline,create_baseline,load_rules,scan_directory
from .reporting import build_report,write_html_report,write_json_report,write_text_report

def make_parser()->argparse.ArgumentParser:
 p=argparse.ArgumentParser(prog="shellhunt",description="Defensive static-analysis scanner. Scanned files are never executed or modified.")
 p.add_argument("--root",required=True,help="Directory to scan")
 p.add_argument("--out",default="reports/shellhunt-report",help="Output report path prefix")
 p.add_argument("--rules",help="Optional custom JSON rules file")
 p.add_argument("--recent-days",type=int,default=7,help="Recent-modification signal window")
 p.add_argument("--max-file-size",type=int,default=2_000_000,help="Maximum file size in bytes")
 p.add_argument("--exclude-dir",action="append",default=[],help="Directory name to exclude; may be repeated")
 p.add_argument("--save-baseline",help="Write a SHA-256 baseline JSON file")
 p.add_argument("--compare-baseline",help="Compare this scan with an existing baseline JSON file")
 p.add_argument("--no-html",action="store_true",help="Do not write the HTML report")
 p.add_argument("--version",action="version",version=f"%(prog)s {__version__}")
 return p
def main(argv:list[str]|None=None)->int:
 parser=make_parser();args=parser.parse_args(argv)
 if args.recent_days<0 or args.max_file_size<=0:parser.error("--recent-days must be >= 0 and --max-file-size must be > 0")
 root=Path(args.root)
 try:
  rules=load_rules(Path(args.rules)) if args.rules else load_rules()
  results=scan_directory(root,args.recent_days,args.max_file_size,rules,set(args.exclude_dir));changes=None
  if args.compare_baseline:
   baseline=json.loads(Path(args.compare_baseline).read_text(encoding="utf-8"))
   if baseline.get("tool")!="ShellHunt" or not isinstance(baseline.get("files"),dict):raise ValueError("Invalid ShellHunt baseline file")
   changes=compare_baseline(results,baseline)
  if args.save_baseline:
   target=Path(args.save_baseline);target.parent.mkdir(parents=True,exist_ok=True)
   target.write_text(json.dumps(create_baseline(results,root),indent=2),encoding="utf-8")
 except (ValueError,OSError,json.JSONDecodeError) as exc:parser.error(str(exc))
 prefix=Path(args.out);report=build_report(root,results,changes)
 jp,tp,hp=prefix.with_suffix(".json"),prefix.with_suffix(".txt"),prefix.with_suffix(".html")
 write_json_report(report,jp);write_text_report(report,tp)
 if not args.no_html:write_html_report(report,hp)
 s=report["summary"]
 print("\nSHELLHUNT SCAN COMPLETE\n"+"="*48)
 print(f"Files scanned:          {s['files_scanned']}\nFiles with indicators:  {s['files_with_indicators']}\nHigh / Medium / Low:    {s['high']} / {s['medium']} / {s['low']}")
 print(f"JSON report:            {jp}\nText report:            {tp}")
 if not args.no_html:print(f"HTML report:            {hp}")
 if changes is not None:print(f"Baseline: +{len(changes['added'])} added, ~{len(changes['modified'])} modified, -{len(changes['removed'])} removed")
 print("\nReminder: findings are heuristic indicators, not proof of compromise.");return 0
if __name__=="__main__":raise SystemExit(main())
