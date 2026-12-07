"""Shared pieces for the physician loan pages (physician.py = Hawaii, physician_us.py = national)."""
ICO = {
 'phone': '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'steth': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3v6a5 5 0 0 0 10 0V3"/><path d="M10 14v2a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="12" r="2"/></svg>',
 'cap': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/></svg>',
 'doc': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/><path d="M8 14l2.5 2.5L16 11"/></svg>',
 'up': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5"/><path d="m5 12 7-7 7 7"/></svg>',
}

EXTRA_CSS = r"""
.mx-crumb{font-size:14px;color:var(--muted);padding-top:20px}
.mx-crumb ol{display:flex;flex-wrap:wrap;gap:6px}
.mx-crumb li+li::before{content:"›" !important;display:inline !important;margin-right:6px;color:#8A97A3}
.mx-crumb a{color:var(--muted);text-decoration:underline;text-underline-offset:2px}
.mx-note{font-size:14px;color:var(--muted);margin-top:14px !important}
.mx-confirm{background:#FFF1A8;color:#5C4400;font-weight:700;font-size:.85em;padding:1px 6px;border-radius:5px;letter-spacing:0}
.mx-two{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:48px;align-items:start}
.mx-two-faq{grid-template-columns:minmax(0,.8fr) minmax(0,1.6fr)}
@media (max-width:860px){.mx-two,.mx-two-faq{grid-template-columns:minmax(0,1fr);gap:28px}}
.mx-prose{display:flex;flex-direction:column;gap:16px;color:#344455}
.mx-prose p{font-size:18px}
.mx-box{background:var(--soft);border:1px solid var(--line);border-radius:20px;padding:28px}
.mx-box h3{font-size:22px;font-weight:700;margin-bottom:14px !important}
.mxp.mxp .mx-dlist li{display:flex;gap:12px;align-items:flex-start;padding:10px 0 !important;border-top:1px solid var(--line)}
.mx-dlist li:first-child{border-top:0}
.mx-dlist .mx-ck{margin-top:1px}
.mx-feat{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px}
.mx-feat .mx-card:hover{transform:none}
.mx-tbl-box{overflow-x:auto;border:1px solid var(--line);border-radius:18px;background:#fff;-webkit-overflow-scrolling:touch}
.mxp table{width:100%;border-collapse:collapse;min-width:720px;font-size:16px;margin:0}
.mxp th,.mxp td{padding:14px 16px;text-align:left;border:0;border-bottom:1px solid var(--line);vertical-align:top;background:none;color:var(--navy)}
.mxp thead th{font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:13px;color:var(--muted);background:var(--soft)}
.mxp tbody tr:last-child th,.mxp tbody tr:last-child td{border-bottom:0}
.mxp tbody th{font-weight:700}
.mxp tr.mx-hl th,.mxp tr.mx-hl td{background:#EAF7FA}
.mx-src{font-size:13px;color:var(--muted);margin-top:12px !important}
.mx-points{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:20px;margin-top:32px}
.mx-points h3{font-size:20px;font-weight:700;margin-bottom:6px !important}
.mx-points p{color:var(--muted);font-size:16px}
.mx-steps{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:20px;margin-top:28px !important}
.mxp.mxp .mx-steps li{background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px !important;position:relative}
.mx-steps li::before{counter-increment:s;content:counter(s) !important;display:inline-flex !important;width:36px;height:36px;border-radius:50%;background:var(--navy);color:#fff;font-weight:800;align-items:center;justify-content:center;margin-bottom:12px}
.mx-steps h3{font-size:19px;font-weight:700;margin-bottom:6px !important}
.mx-steps p{color:var(--muted);font-size:16px}
.mx-tenure{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px}
.mx-tenure .mx-card:hover{transform:none}
.mx-tag{align-self:flex-start;background:#E3F5F9;color:#0F5F6E;font-weight:700;font-size:13px;padding:4px 10px;border-radius:999px}
.mx-callout{margin-top:20px;border-left:4px solid var(--orange);background:#FFF6F3;border-radius:0 16px 16px 0;padding:20px 24px}
.mx-callout p{color:#3A2A24}
.mx-story{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center}
@media (max-width:860px){.mx-story{grid-template-columns:minmax(0,1fr);gap:28px}}
.mxp .mx-quote{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:24px;padding:32px}
.mx-quote blockquote p{color:#fff !important;font-size:21px;line-height:1.45;font-weight:500}
.mx-quote figcaption{margin-top:16px;color:#BFE6EE;font-size:15px;font-weight:600}
.mx-stars{color:#FFC94D;letter-spacing:2px;font-size:18px;margin-bottom:12px}
.mxp .mx-dark a.mx-lnk{color:#7FDCEC;font-weight:700}
.mx-mainland{font-size:15px;margin-top:16px !important;color:#C9D6DF}
.mx-fineprint{display:flex;flex-direction:column;gap:10px;margin-top:40px}
.mxp .mx-nowrap{white-space:nowrap}
@media (max-width:420px){.mxp .mx-btns .mx-btn{width:100%}}
"""

