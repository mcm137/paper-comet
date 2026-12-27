"""Builds index.html for hosting from the Claude dashboard page. Usage: python3 build.py page.html"""
import sys
p=open(sys.argv[1]).read().replace('/_blob/1678c89320308d45449598ff9acc90a0','zoomaroo.png')
i=p.index('<script>'); body,js=p[:i],p[i:]
css=''':root{color-scheme:light;--color-fg:#1b1f2a;--color-fg-muted:#5f6675;--color-bg:#f7f7f4;--color-panel:#fff;--color-border-line:#e0e1e6;--color-ok:#1e6b3a;--color-warn:#a15c00;--color-bad:#b3261e;--cds-radius:8px;--cds-font-size-body:14px;--cds-font-size-caption:12.5px;--font-anthropic-sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif;--cds-chart-muted:#c4c6cc;--cds-chart-grid:#ececf0;--cds-text-secondary:#5f6675;--cds-surface-popover:#fff;--cds-border:#cfd1d8;--cds-shadow-popover:0 4px 14px rgb(0 0 0/.14)}
*{box-sizing:border-box}body{margin:0;background:var(--color-bg);font-family:var(--font-anthropic-sans);line-height:1.4}main{max-width:1240px;margin:0 auto;padding:20px}
.zf-per button{display:flex;flex-direction:column;align-items:stretch}
.dash-select{font:inherit;font-size:14px;padding:6px 10px;border:1px solid var(--color-border-line);border-radius:8px;background:#fff;color:inherit}@media(max-width:640px){main{padding:12px}}'''
open('index.html','w').write('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Zoomaroo Fleet Health</title><style>'+css+'</style></head><body><main>\n'+body+'</main>\n<script src="d3.min.js"></script><script src="runtime.js"></script>\n'+js+'\n</body></html>\n')
