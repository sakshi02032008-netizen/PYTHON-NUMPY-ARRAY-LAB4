import pandas as pd


def read_input():
    n = int(input().strip())
    if n < 0:
        raise ValueError("n must be non-negative")
    records = []
    for i in range(n):
        parts = input().split()
        if len(parts) != 3:
            raise ValueError(f"Line {i + 2}: expected 'name marks attendance'")
        name, marks, attendance = parts
        marks, attendance = float(marks), float(attendance)
        if not (0 <= marks <= 100 and 0 <= attendance <= 100):
            raise ValueError(f"Line {i + 2}: marks and attendance must be 0-100")
        records.append((name, marks, attendance))
    return pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])


def case_insensitive(col):
    # Sort names alphabetically ignoring case; leave numeric columns as is
    return col.str.lower() if pd.api.types.is_string_dtype(col) else col


def main():
    try:
        df = read_input()
    except (ValueError, EOFError) as e:
        print(f"Invalid input: {e}")
        return

    eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]
    eligible = eligible.sort_values(
        by=["Marks", "Name"], ascending=[False, True], key=case_insensitive
    )

    if eligible.empty:
        print("No Eligible Students")
        return

    w = max(4, eligible["Name"].str.len().max()) + 2
    print("Eligible Students:")
    print(f"{'Name':<{w}}{'Marks':>7}{'Attendance':>12}")
    for row in eligible.itertuples(index=False):
        print(f"{row.Name:<{w}}{row.Marks:>7g}{row.Attendance:>12g}")
    print(f"Total eligible students: {len(eligible)}")


if __name__ == "__main__":
    main()
