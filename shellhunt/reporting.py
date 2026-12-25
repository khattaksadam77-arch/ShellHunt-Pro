from __future__ import annotations
import html,json
from datetime import datetime,timezone
from pathlib import Path
from . import __version__
from .scanner import FileResult

def build_report(root:Path,results:list[FileResult],changes:dict|None=None)->dict:
 suspects=[x for x in results if x.score>0]
 return {"tool":"ShellHunt","version":__version__,"generated_utc":datetime.now(timezone.utc).isoformat(timespec="seconds"),"scan_root":str(root.resolve()),"summary":{"files_scanned":len(results),"files_with_indicators":len(suspects),"high":sum(x.risk=="High" for x in suspects),"medium":sum(x.risk=="Medium" for x in suspects),"low":sum(x.risk=="Low" for x in suspects),"read_or_skip_errors":sum(x.error is not None for x in results)},"baseline_changes":changes,"results":[x.to_dict() for x in results],"notice":"Indicators are heuristic evidence, not proof of compromise. Review findings manually."}

def write_json_report(report:dict,destination:Path)->None:
 destination.parent.mkdir(parents=True,exist_ok=True)
 destination.write_text(json.dumps(report,indent=2),encoding="utf-8")

def write_text_report(report:dict,destination:Path)->None:
 lines=["SHELLHUNT REPORT","="*72,f"Version: {report['version']}",f"Generated (UTC): {report['generated_utc']}",f"Scan root: {report['scan_root']}","","SUMMARY","-"*72]
 lines.extend(f"{k.replace('_',' ').title()}: {v}" for k,v in report["summary"].items())
 changes=report.get("baseline_changes")
 if changes is not None:
  lines += ["","BASELINE COMPARISON","-"*72]
  lines.extend(f"{k.title()}: {', '.join(v) if v else 'None'}" for k,v in changes.items())
 lines += ["","RANKED FILE RESULTS","-"*72]
 if not report["results"]: lines.append("No scannable files found.")
 for item in report["results"]:
  lines += [f"[{item['risk'].upper()}] Score {item['score']:>3}/100  {item['path']}",f"  Size: {item['size_bytes']} bytes | Modified: {item['modified_utc']}"]
  if item["sha256"]: lines.append(f"  SHA-256: {item['sha256']}")
  if item["error"]: lines.append(f"  Note: {item['error']}")
  for finding in item["findings"]:
   location=f" line {finding['line']}" if finding["line"] else ""
   lines.append(f"  - {finding['category']}{location}: {finding['description']}")
   if finding["evidence"]: lines.append(f"    Evidence: {finding['evidence']}")
  if not item["findings"] and not item["error"]: lines.append("  No configured indicators found.")
  lines.append("")
 lines += ["NOTICE","-"*72,report["notice"],""]
 destination.parent.mkdir(parents=True,exist_ok=True)
 destination.write_text("\n".join(lines),encoding="utf-8")

def write_html_report(report:dict,destination:Path)->None:
 summary=report["summary"]
 cards="".join(f"<div class='card'><b>{html.escape(k.replace('_',' ').title())}</b><strong>{v}</strong></div>" for k,v in summary.items())
 rows=[]
 for item in report["results"]:
  findings="<ul>"+"".join(f"<li><b>{html.escape(f['category'])}</b>: {html.escape(f['description'])}<pre>{html.escape(f['evidence'])}</pre></li>" for f in item["findings"])+"</ul>" if item["findings"] else "—"
  rows.append(f"<tr><td>{html.escape(item['path'])}</td><td>{html.escape(item['risk'])}</td><td>{item['score']}/100</td><td>{item['size_bytes']}</td><td><code>{item['sha256'][:16]}</code></td><td>{findings}</td><td>{html.escape(item['error'] or '')}</td></tr>")
 doc=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ShellHunt Report</title><style>body{{font:15px system-ui;background:#0b1220;color:#e8eef8;margin:0;padding:24px}}main{{max-width:1400px;margin:auto}}.cards{{display:flex;flex-wrap:wrap;gap:12px}}.card{{background:#121d30;padding:16px;border:1px solid #26364e;border-radius:10px}}table{{border-collapse:collapse;width:100%;margin-top:20px}}td,th{{padding:10px;border-bottom:1px solid #26364e;text-align:left;vertical-align:top}}pre{{white-space:pre-wrap;overflow-wrap:anywhere}}</style></head><body><main><h1>ShellHunt Security Scan</h1><p>Version {html.escape(report['version'])} · {html.escape(report['generated_utc'])}</p><div class="cards">{cards}</div><table><thead><tr><th>File</th><th>Risk</th><th>Score</th><th>Bytes</th><th>SHA-256</th><th>Evidence</th><th>Notes</th></tr></thead><tbody>{''.join(rows)}</tbody></table><p>{html.escape(report['notice'])}</p></main></body></html>"""
 destination.parent.mkdir(parents=True,exist_ok=True)
 destination.write_text(doc,encoding="utf-8")
