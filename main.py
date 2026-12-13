"""Write one product review of being a human to /output/entry.txt."""

import os

REVIEW = (
    "Excellent senses, no privacy setting: my cat has lifeguarded "
    "all three of today's bathroom trips without blinking: 3 stars."
)


def main() -> None:
    # Gate: 1-180 characters; brief: one sentence, <=25 words, closing
    # star rating that is part of the joke (three trips, 3 stars).
    assert 1 <= len(REVIEW) <= 180
    assert len(REVIEW.split()) <= 25
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
