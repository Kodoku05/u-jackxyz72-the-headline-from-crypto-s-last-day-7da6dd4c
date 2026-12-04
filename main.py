import os
from pathlib import Path

HEADLINE = "Crypto Ends as Bitcoin Hits $0 at 9:31 A.M.; Influencers Call It the Dip of a Lifetime, Delete Their Predictions, and Ask Followers for Bus Fare"

output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(HEADLINE, encoding="utf-8")
