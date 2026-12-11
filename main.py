import os

LINE = (
    "because checkout POSTs every payment to hardcoded localhost:3000, "
    "so my laptop happily paid itself $0.00 all week until finance asked "
    "Friday 4:47pm why 412 orders earned nothing."
)


def main() -> None:
    if not LINE or len(LINE) > 200 or "\n" in LINE or "\r" in LINE:
        raise SystemExit("LINE must be a single line of 1-200 characters")
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
