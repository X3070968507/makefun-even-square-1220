"""Sum the squares of the even integers in the input line.

The grader puts one line of space-separated integers in the only
file under the input directory (/input/<id>.in, or
$MAKEFUN_INPUT_DIR) and reads the answer from the matching file
under the output directory (/output/<id>.out, or
$MAKEFUN_OUTPUT_DIR).  Integers may have up to 1,000 digits and
there may be up to 500,000 of them, so exact Python integers and a
single fast split are the whole job.  Zero and negative evens
count; odd integers, negative ones included, are ignored.  With
no even integer the answer is 0.
"""

import os


_EVEN_LAST_DIGITS = frozenset(b"02468")


def solve(data: bytes) -> int:
    """Return the sum of squares of the even integers in *data*.

    Parity is read from each token's last digit, so odd integers --
    including 1,000-digit ones -- are skipped without paying for a
    big-integer parse that would only be thrown away.  The last
    digit decides parity for negative integers too, and empty
    input (no tokens) naturally sums to 0.
    """
    total = 0
    # Inputs may repeat a small set of values hundreds of thousands
    # of times; memoising each even token's square turns those
    # repeats into dict lookups.  The cache is capped so a line of
    # all-distinct values cannot grow it without bound.
    squares: dict[bytes, int] = {}
    for token in data.split():
        if token[-1] in _EVEN_LAST_DIGITS:
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                if len(squares) < 100_000:
                    squares[token] = square
            total += square
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(input_dir)
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = solve(data)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, out_name), "wb") as handle:
            handle.write(str(answer).encode("ascii"))
            handle.write(b"\n")


if __name__ == "__main__":
    main()
