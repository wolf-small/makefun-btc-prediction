"""BTC forecast entry for make.fun's Bitcoin Prediction Price Tomorrow.

Writes the forecast to /output/entry.txt. The gate requires UTF-8
text of 1 to 280 characters: a specific USD price for the close of
the day after entries close, plus a sentence or two of reasoning.
"""

import os

FORECAST = (
    "Bitcoin closes at $97,420 on 6 December 2026. Steady spot-ETF inflows "
    "and a thin weekend order book should let buyers grind price up toward "
    "the $98,000 resistance without breaking it, while profit-taking caps "
    "the upside; a surprise macro headline is the main risk to this call."
)


def main() -> None:
    text = FORECAST.strip()
    assert 1 <= len(text) <= 280, "forecast must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # The grader reads /output as another user: keep the file world-readable.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
