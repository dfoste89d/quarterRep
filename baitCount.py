import csv
from pathlib import Path
from baitClass import Bait

def main() -> None:
    csv_path = Path(__file__).resolve().parent / "data" / "quarterly_sales_data-v3.csv"

    baits: list[Bait] = []
    for row in Bait.read_rows(csv_path):
        bait = Bait(
            size = row["size"],
            sinkRate = row["sink_rate"],
            isTact = row["is_tactical"].strip().lower() == "true",
            sales = int(row["sales"]),
            )
        baits.append(bait)

    totalSales = sum(bait.sales for bait in baits)
    tacticalSales = sum(bait.sales for bait in baits if bait.isTact)
    todaydate = bait.date_made()

    print(f"Date created {todaydate}")
    print(f"Total Burrito Sales: {totalSales}")
    print(f"Total Tactical Burritos: {tacticalSales}")

if __name__ == "__main__":
    main()
