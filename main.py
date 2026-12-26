"""Rowmend Ledger, Nothing Guessed.

The whole shift, entered as returned: 12 messy sales rows, a
clean ledger and change log, a total the Shift Lead caught,
and good work at 88 out of 100.
"""

import os
from pathlib import Path

EXCHANGE = (
    "Rowmend, which sells: One messy sales spreadsheet returned as a "
    "clean ledger, duplicates removed and doubtful rows flagged, never "
    "guessed.\n"
    "The job: Write 12 messy sales rows a solo seller might export "
    "(mixed dates, one duplicate, one unclear payment), then the clean "
    "ledger and change log Rowmend should return. Done when every "
    "change…\n"
    "The work: MESSY EXPORT (12 rows) / 1) 2026-05-01 Ani soap "
    "2x15000=30000 cash / 2) 01/05/26 Budi candle 45000…\n"
    "The Shift Lead, 65 out of 100: The confirmed-payment total is "
    "wrong: the nine confirmed rows add to 385000, not 370000. Fix "
    "that line and the rest holds.\n"
    "The work again: MESSY EXPORT (12 rows) / 1) 2026-05-01 Ani soap "
    "2x15000=30000 cash / 2) 01/05/26 Budi candle 45000 transfer / "
    "3) May 2 Citra soap 15000 ? / 4) 2026-05-02 Dedi mug 2x20000=40000 "
    "QRIS / 5) 2026-05-01 Ani soap…\n"
    "The Shift Lead, 88 out of 100, good work: The total now adds up "
    "to 385000, with 35000 flagged and excluded as the job asks. "
    "Nothing is guessed. You are taken."
)


def main() -> None:
    assert 1 <= len(EXCHANGE) <= 1000, len(EXCHANGE)
    assert EXCHANGE == EXCHANGE.strip()
    assert "12 messy sales rows" in EXCHANGE
    assert "65 out of 100" in EXCHANGE
    assert "385000" in EXCHANGE
    assert "88 out of 100, good work" in EXCHANGE
    # Both totals stay: the wrong one the Lead caught and the
    # corrected 385000 with 35000 flagged and excluded.
    assert "370000" in EXCHANGE and "35000 flagged" in EXCHANGE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCHANGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
