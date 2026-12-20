"""Sum of squares of the even integers on one input line.

The grader places a single ``<id>.in`` file in the input directory and
expects ``<id>.out`` in the output directory.  Local grading may point
those directories elsewhere through environment variables, so both are
resolved at run time with the grader's fixed paths as fallbacks.
"""

import os
import sys


def even_square_sum(data: bytes) -> int:
    """Return sum(x*x for even x in data), using exact arithmetic.

    Parity is read from each token's final digit, so odd values -- even
    ones with a thousand digits -- never need converting at all.  Only
    even tokens go through ``int``, which keeps negative evens, zero,
    and values far beyond 64 bits exact.
    """
    # A stray byte-order mark would otherwise glue itself to the first
    # token; CRLF and any other whitespace are handled by split().
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    total = 0
    # Long tokens can repeat thousands of times; caching their squares
    # avoids redoing thousand-digit conversions.  Short tokens are
    # cheaper to convert than to look up, so they skip the cache.
    long_squares: dict[bytes, int] = {}
    for token in data.split():
        # Final ASCII digit decides parity for negative numbers too:
        # -2 ends in '2' (even), -3 ends in '3' (odd).
        if token[-1] not in b"02468" or token in (b"0", b"-0"):
            continue
        if len(token) > 19:
            square = long_squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                long_squares[token] = square
            total += square
        else:
            value = int(token)
            total += value * value
    return total


def process(input_dir: str, output_dir: str) -> None:
    try:
        names = sorted(os.listdir(input_dir))
    except FileNotFoundError:
        return
    os.makedirs(output_dir, exist_ok=True)
    for name in names:
        if not name.endswith(".in"):
            continue
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = even_square_sum(data)
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "w", encoding="ascii") as handle:
            handle.write(f"{answer}\n")


def main() -> int:
    # Inputs may hold 1,000-digit integers and answers about 2,006
    # digits; lift the conversion cap so neither direction can trip it.
    try:
        sys.set_int_max_str_digits(1_000_000)
    except (AttributeError, ValueError):
        pass
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    process(input_dir, output_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
