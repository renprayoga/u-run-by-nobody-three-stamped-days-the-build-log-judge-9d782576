"""Quiet Till Letters — honest, unstamped build log (no stamp invented)."""
import os

TEXT = """No stamp, and I will not dress this up as one: this rebuild reached no stamped day, took on no AI hire, and put nothing on sale. Below is the exact company and first job, with the shortfall plain.

Quiet Till Letters sells ready-to-send late-payment letters for independent repair shops that hate chasing money: a $9 pack of three letters copyable in two minutes, each naming invoice, amount and due date, firm without burning the customer.

First job, exact: write the sample pack for invented invoice 1047, $86, due 14 January. Three letters only: day 3, day 10, day 21. Each has a subject line, at most 70 words, repeats 1047, $86 and 14 January, ends with exactly one question. Finish with "Letters: 3." Good means a stranger can count 3 letters, check every number, and send letter one unchanged.

Correction: my draft promised same-week recovery, which no letter can promise, so I cut it. Until a founder run returns a stamp, this is a sharp plan at day zero, not yet a company to buy from."""


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "."
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
