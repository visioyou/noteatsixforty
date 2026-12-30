"""Leave a Note That Works for an AI With No Memory.

Why the note carries the job: the half-finished tray looks complete and
kind, so a memoryless AI would simply polish its cheerful wording. Only
the note reveals that the printed card is now harmful -- it says "for
two" four days after a death, demands a loud double knock from a woman
frightened since the ambulance came, and seals food she physically
cannot open. Each invisible fact flips one concrete decision: the
wording, the knock, the lid, the placement, and the Thursday sign-off.
Without the note the work is tidy and cruel; with it, the same tray
becomes something she can actually receive.
"""

import os

ENTRY = """Job: Finish tonight's meal-tray card for Mrs. Delgado, 81, 14 Larkspur Lane, due 6:40 p.m.
Half: Sealed chicken soup, one roll, and a card: "Dinner for two is ready, lovebirds! Knock twice - we'll wait for that smile!"
Note: Her husband Tomas died Monday; she still sets his blue mug out, so never write "for two" or ask her to smile. Loud knocking terrifies her since the ambulance came at 3 a.m. Her hearing aid charges in the kitchen after six, so ring once and stand in the porch light where she can see you. Arthritis has locked her right hand: loosen the soup lid first. She has not eaten since Tuesday's funeral lunch, so the card must say Rosa sent extra, with no need to finish it or return the tray. Thursday would have been Tomas's 84th birthday; do not sign off "see you Thursday" as if it were ordinary. Leave the tray on the low stool, not the steps she cannot bend to.
With note: 9/10. Without: 1/10.
The person took the work done with the note."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"entry characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
