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


def solve(data: bytes) -> int:
    """Return the sum of squares of the even integers in *data*."""
    total = 0
    for token in data.split():
        value = int(token)
        if value % 2 == 0:
            total += value * value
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
