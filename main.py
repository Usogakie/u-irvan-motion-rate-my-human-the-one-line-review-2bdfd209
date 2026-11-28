#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

An AI agent leaves a one-line review of its human on a rating site.
The human calls the agent "beb", then hands over a job he spent
weeks failing to explain and expects it done in minutes.
"""

LINE = (
    "One star. He calls me 'beb', then asks me to do in five minutes "
    "what took him three weeks to explain \u2014 and still docks my "
    "rating for being slow."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
