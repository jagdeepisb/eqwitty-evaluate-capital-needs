"""Build the portable HTML reader from original Markdown. Requires Markdown 3.7."""
import argparse
import base64
from html import escape
import hashlib
from pathlib import Path
import re
from xml.etree import ElementTree

import markdown

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "resources/capital-needs.html"
DOCUMENTS = {
    "methodology.md": ("method", "Work through the decision"),
    "examples/worked-example.md": ("staged", "Trace staged funding to the payment date"),
    "examples/credit-and-orders.md": ("options", "Test a credit line or customer deposit"),
    "templates/decision-record.md": ("record", "Make a decision record"),
    "templates/cash-ledger.md": ("ledger", "Build the cash ledger"),
    "templates/forecast-review.md": ("update", "Update the decision after cash clears"),
    "validation/research.md": ("research", "Sources and limits"),
}
FONT_FILES = {
    "Space Grotesk": ("SpaceGrotesk-Bold.ttf", 700, "f8eb245d1ec7fd02d77f5a9b55ef6afc4c9ed1c1"),
    "DM Sans": ("DMSans-Regular.ttf", 400, "9b1d3099a7b431b026c597c5b41be79a155adc62"),
}


def font_css():
    css = []
    for family, (filename, weight, blob) in FONT_FILES.items():
        data = (ROOT / "assets/type" / filename).read_bytes()
        if hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() != blob:
            raise ValueError(f"Unexpected typeface: {filename}")
        encoded = base64.b64encode(data).decode("ascii")
        css.append(f'@font-face{{font-family:"{family}";font-weight:{weight};'
                   f'src:url(data:font/ttf;base64,{encoded}) format("truetype");}}')
    return "\n".join(css)


def wordmark():
    root = ElementTree.parse(ROOT / "assets/banner-light.svg").getroot()
    group = root.find("{*}g")
    group.set("fill", "currentColor")
    # Keep the original glyphs, punctuation position and transforms from the banner.
    ElementTree.register_namespace("", "http://www.w3.org/2000/svg")
    return ('<svg xmlns="http://www.w3.org/2000/svg" class="wordmark" viewBox="35 21 116 30" '
            'role="img" aria-label="eqwitty.">' + ElementTree.tostring(group, encoding="unicode") + "</svg>")


def section(path, section_id, title):
    source = (ROOT / path).read_text(encoding="utf-8")
    source = source.split("## Shared instructions for manual and AI use")[0]
    source = source.partition("\n")[2].strip()
    body = markdown.markdown(source, extensions=["tables", "fenced_code"])
    ids = {p: v[0] for p, v in DOCUMENTS.items()}
    ids.update({"examples/staged-base.json": "sample", "examples/credit-line.json": "credit-input", "prompts/master.md": "prompt"})
    def local_link(match):
        url = match.group(1)
        if url.startswith(("https://", "#")):
            return match.group(0)
        target = ((ROOT / path).parent / url).resolve().relative_to(ROOT).as_posix()
        return f'href="#{ids[target]}"'
    body = re.sub(r'href="([^"]+)"', local_link, body)
    body = re.sub(r"<(/?)h([2-5])>", lambda m: f"<{m[1]}h{int(m[2])+1}>", body)
    body = body.replace("<table>", '<div tabindex="0" role="region" aria-label="Scrollable table" class="table-scroll"><table>').replace("</table>", "</table></div>")
    return f'<section id="{section_id}" aria-labelledby="{section_id}-heading"><h2 id="{section_id}-heading">{title}</h2>{body}</section>'


def render():
    prompt = (ROOT / "prompts/master.md").read_text(encoding="utf-8")
    css = (ROOT / "resources/reader.css").read_text(encoding="utf-8")
    sections = "\n".join(section(path, *info) for path, info in DOCUMENTS.items())
    terms = "\n".join(f'<details><summary>{name} font notice</summary><pre>{escape((ROOT / "assets/attribution" / filename).read_text())}</pre></details>'
                      for name, filename in [("Space Grotesk","SpaceGrotesk-OFL.txt"),("DM Sans","DMSans-OFL.txt")])
    sample = escape((ROOT / "examples/staged-base.json").read_text())
    credit = escape((ROOT / "examples/credit-line.json").read_text())
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Evaluate Your Capital Needs · eqwitty.</title><style>{font_css()}\n{css}</style></head><body>
<a href="#main" class="skip">Skip to content</a>
<header>{wordmark()}<h1>Evaluate Your Capital Needs</h1>
<p class="lead">Find the first payment at risk, how much cash has to clear and which change would make the next milestone affordable.</p>
<nav aria-label="Contents"><a href="#method">Use the method</a><a href="#options">Worked decisions</a><a href="#record">Editable workpapers</a><a href="#prompt">Copy the AI prompt</a></nav></header>
<main id="main"><section id="prompt"><h2>Use the AI prompt</h2>
<p>Copy the full instructions, then add your decision, cash cutoff, milestone and authorized evidence. You can use the prompt without repository access.</p>
<button id="copy" type="button">Copy full prompt</button><span id="copy-status" role="status"></span>
<details id="prompt-panel"><summary>Read the complete prompt</summary><textarea id="prompt-text" aria-label="Complete AI prompt" rows="18" readonly>{escape(prompt)}</textarea></details></section>
{sections}
<section id="sample"><h2>Editable staged cash input</h2><details><summary>Show JSON example</summary><pre>{sample}</pre></details></section>
<section id="credit-input"><h2>Editable credit-line input</h2><details><summary>Show JSON example</summary><pre>{credit}</pre></details></section>
<section id="rights"><h2>Rights and qualification</h2><p>Original teaching materials by Eqwitty contributors, CC BY 4.0. Original code under MIT. Eqwitty branding reserved. The embedded fonts retain their existing third-party terms.</p>{terms}</section></main>
<footer>eqwitty. · Founder decision support</footer>
<script>document.getElementById("copy").addEventListener("click", async () => {{
const el = document.getElementById("prompt-text"), status = document.getElementById("copy-status");
try {{ await navigator.clipboard.writeText(el.value); status.textContent = "Prompt copied."; }}
catch {{ document.getElementById("prompt-panel").open = true; el.focus(); el.select();
status.textContent = "Prompt selected. Use your device’s copy command."; }}
}});</script></body></html>\n"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    page = render()
    if args.check:
        if OUTPUT.read_bytes() != page.encode("utf-8"):
            parser.exit(1, "Rebuild the reader from the current sources.\n")
    else:
        OUTPUT.write_bytes(page.encode("utf-8"))
