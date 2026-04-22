#!/usr/bin/env python3
"""
Fox Marketing / Muhammad Umair — Full Network Graph
Stage 5: 500+ customer domains, global hosting empire, new Slow-dom archives,
          Myanmar/CI/SA device pivots, pkniccard.pk identity services.
Updated: 2026-04-22
"""
import subprocess, sys, os, json

DOT = r"""
digraph FoxMarketingNetwork {
    graph [
        label="Fox Marketing / Muhammad Umair — Lead Theft Network\nUpdated: 2026-04-22  |  github.com/Sharon-Needles/fox-marketing-investigation",
        labelloc=t, fontsize=16, fontname="Helvetica-Bold",
        bgcolor="#0d1117", rankdir=LR, splines=polyline,
        pad=1.0, nodesep=0.5, ranksep=1.4
    ]
    node [fontname="Helvetica", fontsize=10, style=filled, shape=box, margin="0.2,0.1"]
    edge [fontname="Helvetica", fontsize=8, color="#444c56", fontcolor="#8b949e"]

    // ─── REAL PERSON ──────────────────────────────────────────────────────────
    node [fillcolor="#b91c1c", fontcolor="white", shape=octagon, fontsize=12]
    suspect [label="★ MUHAMMAD UMAIR ★\nUsername: myteka\nReal name from privatesever.com WHOIS\nConfirmed 2026-04-21"]

    // ─── PHYSICAL IDENTITY ────────────────────────────────────────────────────
    node [fillcolor="#166534", fontcolor="white", shape=box, fontsize=10]
    addr1 [label="Office #107, Sajjad Center\nH3 Block, Johar Town\nLahore, Punjab 54000, PK\n(WHOIS — privatesever.com)"]
    addr2 [label="PL-20 Siddiq Trade Center\nGulberg III, Lahore, PK\n(Business address)"]
    addr3 [label="Sector 15-A/5 Buffer Zone\nKarachi, Sindh 75950, PK\n(LinkedIn/Facebook)"]
    phone1 [label="+92 42 35781666\nLandline, Lahore"]
    phone2 [label="+92 312 4188424\nCell 1"]
    phone3 [label="+92 336 4475528\nCell 2 — SHARED with\nwinshosting.pk"]
    phone4 [label="+92 313 8884422\nCell 3 — from WHOIS\n(NEW 2026-04-21)"]

    // ─── FRAUD BUSINESS WEBSITES ──────────────────────────────────────────────
    node [fillcolor="#7f1d1d", fontcolor="white", shape=house, fontsize=11]
    foxmarketing   [label="foxmarketing.cc\nACTIVE — 2024–present\nLead theft / telemarketing\nRegistrar: GoDaddy"]
    bestusaleads   [label="bestusaleads.com\nLEGACY — 2013–present\nUS insurance lead sales"]

    // ─── OPERATOR COMPANIES ───────────────────────────────────────────────────
    node [fillcolor="#92400e", fontcolor="white", shape=box]
    pvtdomain      [label="pvtdomain.com\nPakistan Web Hosting\n& Domain Reseller\nSlug: 'pvt' (OrderBox)"]
    privatesever   [label="privatesever.com\nNameserver Infrastructure\nRegistered: 2014-08-28\nRegistrar: Spaceship.com"]
    infiniteetech  [label="infiniteetech.com\nIT Company / Developer\nFooter credit on foxmarketing.cc"]
    winshosting    [label="winshosting.pk\nwinshosting.com\nShared phone: +92 336 4475528\nCONFIRMED same operator"]
    fmservice      [label="FM Service\n(Parent Company)\nKarachi, Sindh — LinkedIn\nFounded pre-2018"]

    // ─── SERVERS ──────────────────────────────────────────────────────────────
    node [fillcolor="#1e3a5f", fontcolor="white", shape=cylinder]
    srv1 [label="51.79.230.235\nOVHcloud (France)\nfoxmarketing.cc / cPanel"]
    srv2 [label="51.161.209.19\nOVHcloud (Canada)\nbestusaleads.com\npvtdomain.com"]

    // ─── NAMESERVERS ──────────────────────────────────────────────────────────
    node [fillcolor="#1d3557", fontcolor="white", shape=ellipse, fontsize=9]
    ns1 [label="ns9.privatesever.com\nns10.privatesever.com\n(foxmarketing, pvtdomain,\nbestusaleads, infiniteetech)"]
    ns2 [label="ns19.privatesever.com\nns20.privatesever.com\n(winshosting.pk,\nmojaz.org)"]

    // ─── EMAIL ADDRESSES ──────────────────────────────────────────────────────
    node [fillcolor="#312e81", fontcolor="white", shape=note, fontsize=9]
    email1 [label="info@foxmarketing.cc\ncareers@foxmarketing.cc\nPrimary business contact"]
    email2 [label="info@bestusaleads.com\nhr@ / jobs@bestusaleads.com\nLegacy contacts"]
    email3 [label="sales@pvtdomain.com\nHosting sales contact"]
    email4 [label="sales@privatesever.com\n✓ archive.org account\nEpik 2021 breach hit"]
    email5 [label="verify@privatesever.com\nWHOIS technical contact\n(NEW 2026-04-21)"]
    email6 [label="hello@infiniteetech.com\nsupport@infiniteetech.com"]

    // ─── SOCIAL / USERNAME ────────────────────────────────────────────────────
    node [fillcolor="#4c1d95", fontcolor="white", shape=diamond, fontsize=9]
    myteka     [label="myteka\nWordPress / WP author\nFacebook / Instagram\nTelegram @myteka\nReddit (deleted)"]
    linkedin   [label="LinkedIn: foxxmarketing\n(double-x)\n11-50 employees\nFounded 2018"]
    gravatar   [label="Gravatar: winshost\nLinks winshosting.pk\nidentity to operator"]

    // ─── INFOSTEALER CLUSTER ──────────────────────────────────────────────────
    node [fillcolor="#134e4a", fontcolor="white", shape=box, fontsize=9]
    slowdom [label="April 2026 'Slow-dom'\nInforstealer Campaign\nSaudi device 5.244.65.199\nContains ALL three domains"]
    bigmoney [label="Pakistan IP 182.188.88.225\n'bigmoney' tag\nBrowsed infiniteetech.com\n(operator's IT company)"]

    // ─── MOROCCO CLUSTER ──────────────────────────────────────────────────────
    node [fillcolor="#365314", fontcolor="white", shape=box, fontsize=9]
    morocco1 [label="41.248.145.181 [n7]\nRabat, Morocco\nwinshosting.com creds\nin Email_Pass.txt"]
    morocco2 [label="41.248.133.202 [n5]\nTangier, Morocco\nleaddev29@gmail.com\nTelegram credential file"]
    morocco3 [label="105.159.229.221\nCasablanca, Morocco\namericoagent.com creds\n'hostate 2/mleon2.txt'"]

    // ─── TROY MI ACTOR ────────────────────────────────────────────────────────
    node [fillcolor="#7c2d12", fontcolor="white", shape=octagon, fontsize=10]
    troy [label="UNKNOWN ACTOR\n107.200.147.244\nAT&T Residential\nTroy, MI 48085 USA\nApril 20, 2026"]

    // ─── AMERICO EVENT ────────────────────────────────────────────────────────
    node [fillcolor="#431407", fontcolor="white", shape=box, fontsize=9]
    americo [label="Americo Life Insurance\naccount.americoagent.com\nUnauthorized login\nApril 20, 2026"]

    // ─── GLOBAL HOSTING EMPIRE (500+ customer domains) ───────────────────────
    node [fillcolor="#1c2e1c", fontcolor="#86efac", shape=box, fontsize=9]
    hosting_pk [label="Pakistan Hosting Brands\nwebhostinglahore.com\nislamabadwebhosting.com\npkniccard.pk (ID card services)"]
    hosting_intl [label="International VPS Brands\nksahosting.com (Saudi)\nhostinaustralia.com\nhostinturkey.com\nhostingbangla.com\nmalaysianhost.com"]
    hosting_vps [label="Country VPS Resellers\nargentinavpsserver.com\negyptvpsserver.com\nhongkongvpsserver.com\nvpsserveruae.com\nserverslot.com"]
    hosting_worldstream [label="WorldStream NL\n89.38.98.88 / 89.39.104.95\n89.39.104.97 / 185.177.125.110\n45.14.135.55 / 89.39.104.94\n51.68.204.165 (UK)\n500+ domains hosted"]

    // ─── NEW INFOSTEALER ARCHIVES ─────────────────────────────────────────────
    node [fillcolor="#1a2e1a", fontcolor="#6ee7b7", shape=box, fontsize=9]
    slowdom2 [label="Slow-dom Feb 2026 (NEW)\nUSWEOPSJPWGX.rar (7-Feb)\nd7PMGSPNFMGN.rar (6-Feb)\nTarget: islamabadwebhosting\nksahosting / hostinaustralia"]
    myanmar_device [label="Myanmar Device [MM]\n203.81.89.135\nBrowsed ns9.privatesever.com\nhosted domains (2023)"]
    ivory_coast_device [label="Côte d'Ivoire Device [CI]\n41.207.10.128\nBrowsed 89.38.98.88\n(WorldStream/privatesever server)"]
    sa_device_ksa [label="Saudi Device [SA]\nNC9MJ0SX03V8S22Y (Dec 2025)\nD8Q0LWIK (Apr 2025)\nBrowsed ksahosting.com"]

    // ─── THIRD PARTIES ────────────────────────────────────────────────────────
    node [fillcolor="#374151", fontcolor="#d1d5db", shape=box, fontsize=9]
    godaddy    [label="GoDaddy\nRegistrar: foxmarketing.cc"]
    ovh        [label="OVHcloud\nAS16276\nabuse: noc@ovh.net"]
    spaceship  [label="Spaceship.com\nRegistrar: privatesever.com\nabuse: abuse@spaceship.com"]
    orderbox   [label="OrderBox / ResellerClub\nHosting reseller platform\ndp.pvtdomain.com → cp.myorderbox.com"]
    hubsol     [label="hubsol.com / hubsol.ae\nDubai-based DNS provider\nNS for winshosting.com"]
    mojaz      [label="mojaz.org\nPakistan microfinance NGO\nUses mm1/mm2.privatesever.com\n(customer of operator)"]

    // ─── EDGES: IDENTITY ──────────────────────────────────────────────────────
    edge [color="#ef4444", fontcolor="#ef4444"]
    suspect -> addr1 [label="WHOIS registrant"]
    suspect -> addr2 [label="business address"]
    suspect -> addr3 [label="LinkedIn/FB"]
    suspect -> phone1
    suspect -> phone2
    suspect -> phone3
    suspect -> phone4 [label="NEW"]
    suspect -> email4
    suspect -> email5 [label="NEW"]
    suspect -> myteka [label="username"]
    suspect -> linkedin [label="company page"]
    suspect -> gravatar [label="winshost alias"]

    // ─── EDGES: BUSINESSES ────────────────────────────────────────────────────
    edge [color="#f97316", fontcolor="#f97316"]
    suspect -> foxmarketing [label="operates"]
    suspect -> bestusaleads [label="operates"]
    suspect -> pvtdomain [label="owns"]
    suspect -> privatesever [label="owns/admin"]
    suspect -> infiniteetech [label="runs"]
    suspect -> winshosting [label="confirmed owner\n(shared phone)"]
    fmservice -> foxmarketing [label="parent of\n(LinkedIn)"]
    suspect -> fmservice [label="founder"]

    // ─── EDGES: EMAIL ─────────────────────────────────────────────────────────
    edge [color="#a78bfa", fontcolor="#a78bfa"]
    foxmarketing -> email1
    bestusaleads -> email2
    pvtdomain -> email3
    privatesever -> email4
    privatesever -> email5
    infiniteetech -> email6

    // ─── EDGES: SERVERS ───────────────────────────────────────────────────────
    edge [color="#60a5fa", fontcolor="#60a5fa"]
    foxmarketing -> srv1 [label="hosted on"]
    bestusaleads -> srv2 [label="hosted on"]
    pvtdomain -> srv2 [label="hosted on"]
    srv1 -> ovh
    srv2 -> ovh
    foxmarketing -> godaddy [label="registered"]
    privatesever -> spaceship [label="registered"]
    pvtdomain -> orderbox [label="reseller\nslug:'pvt'"]

    // ─── EDGES: NAMESERVERS ───────────────────────────────────────────────────
    edge [color="#38bdf8", fontcolor="#38bdf8"]
    privatesever -> ns1 [label="provides NS"]
    privatesever -> ns2 [label="provides NS"]
    foxmarketing -> ns1 [label="uses NS"]
    bestusaleads -> ns1 [label="uses NS"]
    pvtdomain -> ns1 [label="uses NS"]
    infiniteetech -> ns1 [label="uses NS ⚠SAME"]
    winshosting -> ns2 [label="uses NS"]
    mojaz -> ns2 [label="uses NS"]
    winshosting -> hubsol [label="winshosting.com\nuses hubsol NS"]

    // ─── EDGES: PHONE SHARED ──────────────────────────────────────────────────
    edge [color="#fbbf24", fontcolor="#fbbf24", style=dashed]
    phone3 -> winshosting [label="SAME NUMBER\n+92 336 4475528\n★ KEY LINK ★"]

    // ─── EDGES: INFOSTEALER ───────────────────────────────────────────────────
    edge [color="#34d399", fontcolor="#34d399"]
    slowdom -> foxmarketing [label="domain tracked\nin Slow-dom 2026"]
    slowdom -> pvtdomain [label="domain tracked"]
    slowdom -> privatesever [label="domain tracked"]
    slowdom -> winshosting [label="domain tracked"]
    bigmoney -> infiniteetech [label="browsed\noperator's IT site"]

    // ─── EDGES: MOROCCO ───────────────────────────────────────────────────────
    edge [color="#86efac", fontcolor="#86efac"]
    morocco1 -> winshosting [label="has credentials"]
    morocco2 -> email2 [label="leaddev29@gmail\nTelegram bundle"]
    morocco3 -> americo [label="has credentials\nmleon2.txt"]

    // ─── EDGES: TROY MI / FRAUD EVENT ────────────────────────────────────────
    edge [color="#f87171", fontcolor="#f87171"]
    troy -> americo [label="unauthorized login\nApril 20 2026\nWindows 11 / Chrome"]
    foxmarketing -> troy [label="sold leads to\n(alleged)"]

    // ─── EDGES: GLOBAL HOSTING EMPIRE ────────────────────────────────────────
    edge [color="#86efac", fontcolor="#86efac"]
    suspect -> hosting_pk [label="operates\n500+ customer domains"]
    suspect -> hosting_intl [label="operates"]
    suspect -> hosting_vps [label="operates"]
    privatesever -> hosting_worldstream [label="ns9-22\nprivatesever.com\nmulti-server"]
    hosting_pk -> hosting_worldstream [label="hosted on"]
    hosting_intl -> hosting_worldstream [label="hosted on"]
    hosting_vps -> hosting_worldstream [label="hosted on"]

    // ─── EDGES: NEW INFOSTEALER ───────────────────────────────────────────────
    edge [color="#6ee7b7", fontcolor="#6ee7b7"]
    slowdom2 -> hosting_pk [label="domains tracked\nFeb 2026"]
    slowdom2 -> hosting_intl [label="domains tracked"]
    myanmar_device -> hosting_worldstream [label="browsed hosted\ndomains (2023)"]
    ivory_coast_device -> hosting_worldstream [label="browsed server\ndirectly"]
    sa_device_ksa -> hosting_intl [label="browsed ksahosting\n2024-2025"]
}
"""

OUTDIR = os.path.dirname(os.path.abspath(__file__))

def run_graphviz(dot_source, prefix):
    dot_file = os.path.join(OUTDIR, f"{prefix}.dot")
    with open(dot_file, "w") as f:
        f.write(dot_source)
    for fmt, ext in [("png", "png"), ("svg", "svg")]:
        out = os.path.join(OUTDIR, f"{prefix}.{ext}")
        r = subprocess.run(["dot", f"-T{fmt}", dot_file, f"-o{out}"], capture_output=True, text=True)
        if r.returncode == 0:
            print(f"  ✓ {out}")
        else:
            print(f"  ✗ {fmt}: {r.stderr[:200]}")

def build_interactive(dot_source, prefix):
    """Parse DOT and build vis.js HTML."""
    import re

    # Extract nodes
    node_re = re.compile(r'^\s+(\w+)\s+\[label="([^"]+)"', re.MULTILINE)
    # Color mapping based on context
    color_map = {
        "suspect": "#b91c1c", "addr": "#166534", "phone": "#15803d",
        "email": "#312e81", "foxmarketing": "#7f1d1d", "bestusaleads": "#7f1d1d",
        "pvtdomain": "#92400e", "privatesever": "#92400e", "infiniteetech": "#92400e",
        "winshosting": "#92400e", "fmservice": "#92400e",
        "srv": "#1e3a5f", "ns": "#1d3557",
        "myteka": "#4c1d95", "linkedin": "#4c1d95", "gravatar": "#4c1d95",
        "slowdom": "#134e4a", "bigmoney": "#134e4a",
        "morocco": "#365314",
        "troy": "#7c2d12", "americo": "#431407",
    }

    nodes = []
    for i, m in enumerate(node_re.finditer(dot_source)):
        nid, label = m.group(1), m.group(2)
        label_html = label.replace(r"\n", "<br>")
        color = "#374151"
        for key, c in color_map.items():
            if nid.startswith(key):
                color = c
                break
        nodes.append({"id": i, "key": nid, "label": label, "color": color})

    node_index = {n["key"]: n["id"] for n in nodes}

    # Extract edges
    edge_re = re.compile(r'^\s+(\w+)\s+->\s+(\w+)\s*(?:\[label="([^"]*)")?', re.MULTILINE)
    edges = []
    for m in edge_re.finditer(dot_source):
        src, dst, lbl = m.group(1), m.group(2), m.group(3) or ""
        if src in node_index and dst in node_index:
            edges.append({"from": node_index[src], "to": node_index[dst], "label": lbl.replace(r"\n", " ")})

    nodes_js = json.dumps([{
        "id": n["id"], "label": n["label"].replace(r"\n", "\n"),
        "color": {"background": n["color"], "border": "#666"},
        "font": {"color": "white", "size": 11},
        "shape": "box", "margin": 8
    } for n in nodes], indent=2)

    edges_js = json.dumps([{
        "from": e["from"], "to": e["to"],
        "label": e["label"],
        "arrows": "to",
        "color": {"color": "#555"},
        "font": {"color": "#aaa", "size": 9}
    } for e in edges], indent=2)

    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Fox Marketing / Muhammad Umair — Network Graph</title>
<script src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
<style>
  body {{ margin: 0; background: #0d1117; color: #c9d1d9; font-family: monospace; }}
  #header {{ padding: 12px 20px; background: #161b22; border-bottom: 1px solid #30363d; }}
  h1 {{ margin: 0; font-size: 16px; color: #f0883e; }}
  #subtitle {{ font-size: 11px; color: #8b949e; margin-top: 4px; }}
  #network {{ width: 100%; height: calc(100vh - 80px); }}
  #legend {{ position: fixed; bottom: 20px; right: 20px; background: #161b22;
             border: 1px solid #30363d; padding: 12px; font-size: 10px; z-index:99; }}
  .leg {{ display: flex; align-items: center; margin: 3px 0; }}
  .dot {{ width: 12px; height: 12px; border-radius: 2px; margin-right: 8px; flex-shrink:0; }}
</style>
</head>
<body>
<div id="header">
  <h1>Fox Marketing / Muhammad Umair — Lead Theft Network Map</h1>
  <div id="subtitle">Updated 2026-04-21 · {len(nodes)} nodes · {len(edges)} edges · Drag to explore · Scroll to zoom</div>
</div>
<div id="network"></div>
<div id="legend">
  <b style="color:#f0883e">Legend</b><br>
  <div class="leg"><div class="dot" style="background:#b91c1c"></div>Identified Suspect</div>
  <div class="leg"><div class="dot" style="background:#7f1d1d"></div>Fraud Websites</div>
  <div class="leg"><div class="dot" style="background:#92400e"></div>Operator Companies</div>
  <div class="leg"><div class="dot" style="background:#166534"></div>Physical Identity</div>
  <div class="leg"><div class="dot" style="background:#1e3a5f"></div>Servers / Infrastructure</div>
  <div class="leg"><div class="dot" style="background:#312e81"></div>Email Addresses</div>
  <div class="leg"><div class="dot" style="background:#4c1d95"></div>Social / Username</div>
  <div class="leg"><div class="dot" style="background:#134e4a"></div>Infostealer Activity</div>
  <div class="leg"><div class="dot" style="background:#365314"></div>Morocco Cluster</div>
  <div class="leg"><div class="dot" style="background:#7c2d12"></div>Troy MI Unknown Actor</div>
  <div class="leg"><div class="dot" style="background:#374151"></div>Third Parties</div>
</div>
<script>
var nodes = new vis.DataSet({nodes_js});
var edges = new vis.DataSet({edges_js});
var container = document.getElementById("network");
var network = new vis.Network(container, {{nodes, edges}}, {{
  physics: {{ stabilization: {{iterations: 200}}, barnesHut: {{ gravitationalConstant: -8000, springLength: 180 }} }},
  interaction: {{ hover: true, tooltipDelay: 200, zoomView: true, dragView: true }},
  layout: {{ improvedLayout: true }}
}});
</script>
</body>
</html>"""

    out = os.path.join(OUTDIR, f"{prefix}_interactive.html")
    with open(out, "w") as f:
        f.write(html)
    print(f"  ✓ {out}")

if __name__ == "__main__":
    print("Building static graphs (graphviz)...")
    run_graphviz(DOT, "network")
    print("Building interactive graph (vis.js)...")
    build_interactive(DOT, "network")
    print("Done.")
