"""Write the one-line robots-moved-in joke to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 240 characters; the joke below is
154 characters on a single line.
"""

import os

JOKE = (
    "The thermostat, vacuum and fridge formed a tenants' union, "
    "voted me 'least efficient appliance,' and now I need their "
    "approval to make toast after 10 p.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
