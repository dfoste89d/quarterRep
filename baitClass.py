import csv
from pathlib import Path
import datetime

class Bait:
    def __init__(self, size: str, sinkRate: str, isTact: bool, sales: int):
        self.size = size
        self.sinkRate = sinkRate
        self.isTact = isTact
        self.sales = sales

    


    @staticmethod
    def read_rows(path: Path) -> list[dict[str, str]]:
        with path.open(mode="r", newline="", encoding="utf-8") as source:
            return list(csv.DictReader(source))

    @staticmethod
    def date_made():
            return datetime.datetime.now()
    



csv_path = Path(__file__).resolve().parent / "data" / "quarterly_sales_data-v3.csv"

baits: list[Bait] = []
for row in Bait.read_rows(csv_path):
    bait = Bait(
        size=row["size"],
        sinkRate=row["sink_rate"],
        isTact=row["is_tactical"] == "True",
        sales=int(row["sales"]),
    )
    baits.append(bait)
    print(
        f"Size: {bait.size} | Sink: {bait.sinkRate} | "
        f"Tactical: {bait.isTact} | Sales: {bait.sales}"
    )