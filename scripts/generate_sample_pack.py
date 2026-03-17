#!/usr/bin/env python3
from pathlib import Path
import sys

TEMPLATE = """# Sample Pack\n\n## Source\n- Title: {title}\n- URL: {url}\n- Audience: {audience}\n\n## Core themes\n1. \n2. \n3. \n4. \n\n## X Posts\n1. \n2. \n3. \n4. \n5. \n6. \n7. \n8. \n9. \n10. \n\n## LinkedIn Posts\n### Post 1\n\n### Post 2\n\n### Post 3\n\n## Email Draft\n**Subject options:**\n- \n- \n- \n\n**Body:**\n\n## Blog Draft\n**Working title:**\n\n**Draft:**\n\n## Short-Form Hooks\n1. \n2. \n3. \n4. \n5. \n"""

if len(sys.argv) < 4:
    print("Usage: generate_sample_pack.py <slug> <title> <url> [audience]", file=sys.stderr)
    sys.exit(1)
slug, title, url = sys.argv[1:4]
audience = sys.argv[4] if len(sys.argv) > 4 else "founders/operators"
out = Path(__file__).resolve().parents[1] / "examples" / f"{slug}.md"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEMPLATE.format(title=title, url=url, audience=audience))
print(out)
