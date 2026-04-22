# Maltego Import Guide

## Option 1: CSV Import (Recommended)

1. Open Maltego → New Graph
2. Import → **Import Graph from CSV** → select `entities.csv`
3. Map columns:
   - `Type` → Entity Type
   - `Value` → Entity Value
   - `Notes` → Notes/Annotation

Entity type mappings for Maltego CE:
| CSV Type | Maltego Entity |
|---|---|
| Person | maltego.Person |
| Alias | maltego.Phrase |
| EmailAddress | maltego.EmailAddress |
| PhoneNumber | maltego.PhoneNumber |
| Location | maltego.Location |
| Website | maltego.Website |
| IPv4Address | maltego.IPv4Address |
| NameServer | maltego.NSRecord |
| Organization | maltego.Organization |
| SocialAccount | maltego.URL |

## Option 2: Manual Build from Outline

The full relationship map is in `network.dot` (Graphviz format). Open it in any text editor to read all entity-to-entity links.

## Option 3: Open the Interactive Graph

Open `../visualizations/network_interactive.html` in a browser for a drag-and-drop force-directed view of the complete network — no install required.

## Key Relationships to Add Manually

After import, draw these critical links:
- **Muhammad Umair → +92-336-4475528 → winshosting.pk** (KEY PIVOT — same phone = same operator)
- **Muhammad Umair → privatesever.com WHOIS → Office #107 Sajjad Center** (identity confirmed)
- **Saudi IP 5.244.65.199 → Slow-dom infostealer → pvtdomain.com + privatesever.com + winshosting.pk** (same criminal cluster)
- **Morocco 105.159.229.221 → mleon2.txt → americoagent.com creds** (credential chain)
- **107.200.147.244 (Troy MI) → americoagent.com → unauthorized login April 20 2026**

## Existing MTGL File

`../../ZACH.mtgl` — the original Maltego graph from April 20, 2026 (pre-Stage 4 findings).
Open in Maltego and merge with new entities above.
