import csv


def clean_csv(input_file, output_file, remove_missing=False):
    """
    Cleans a CSV file.

    Parameters:
        input_file (str): Path to input CSV.
        output_file (str): Path to save cleaned CSV.
        remove_missing (bool): Remove rows containing empty cells.
    """

    seen = set()
    cleaned_rows = []

    with open(input_file, "r", newline="", encoding="utf-8") as infile:
        reader = csv.reader(infile)

        # Read header
        header = next(reader)
        header = [col.strip() for col in header]
        cleaned_rows.append(header)

        for row in reader:
            # Remove whitespace
            row = [cell.strip() for cell in row]

            # Skip completely empty rows
            if not any(row):
                continue

            # Remove rows with missing values
            if remove_missing and any(cell == "" for cell in row):
                continue

            # Remove duplicates
            row_tuple = tuple(row)
            if row_tuple in seen:
                continue

            seen.add(row_tuple)
            cleaned_rows.append(row)

    with open(output_file, "w", newline="", encoding="utf-8") as outfile:
        writer = csv.writer(outfile)
        writer.writerows(cleaned_rows)

    print(f"Cleaning complete!")
    print(f"Original file : {input_file}")
    print(f"Cleaned file  : {output_file}")
    print(f"Rows kept     : {len(cleaned_rows)-1}")


if __name__ == "__main__":
    input_csv = "input.csv"
    output_csv = "cleaned.csv"

    clean_csv(input_csv, output_csv, remove_missing=False)