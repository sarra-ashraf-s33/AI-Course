from datatools.datasets import CSV_dataset, Json_dataset , API_dataset
from datatools.processing import calculate, clean_rows , export_report
import logging
from pathlib import Path

ROOT = Path(__file__).resolve().parent

CSV_PATH = ROOT / "data/sales.csv"
JSON_PATH = ROOT / "data/sales.json"

url = "https://open.er-api.com/v6/latest/EGP"


def main():
    csv_rows=[]
    json_rows=[]
    cleaned = None
    rates = None

    while True :
        print("=========================================")
        print("1. Load sales from CSV")
        print("2. Load sales from JSON")
        print("3. Load exchange rates (EGP to USD)")
        print("4. Clean combined sales data")
        print("5. Show sales statistics")
        print("6. Export report (JSON and CSV)")
        print("0. Exit")
        print("=========================================")

        choice=input("choose a number :  ").strip()

        if choice=="0":
            break
        
        elif choice=="1":
            try :
                dataset = CSV_dataset(JSON_PATH)
                csv_rows = dataset.load()
                cleaned = None
                stats = None

            except Exception as error:
                logging.exception("Could not load CSV")
                print(f"Could not load CSV: {error}")

        elif choice=="2":
            try:
                dataset = Json_dataset(JSON_PATH)
                json_rows = dataset.load()
                
            except Exception as error:
                logging.exception("Could not load JSON")
                print(f"Could not load JSON: {error}")

        elif choice == "3":
            try :
                dataset = API_dataset(url)
                data = dataset.load()
                
                exchange_rate = float(data["rates"]["EUR"])
                print(f"Loaded exchange rate: 1 EGP = {exchange_rate} EUR")
            except Exception as error:
                exchange_rate = None
                logging.exception("Could not load exchange rates")
                print(f"Could not load exchange rates: {error}")

        elif choice == "4" :
            try :
                uncleaned_rows = csv_rows + json_rows
                cleaned_rows = clean_rows( csv_rows + json_rows )
                rates = calculate(cleaned)

                if not csv_rows and not json_rows:
                    print("No sales data loaded ")

                else :
                    invalid = len(uncleaned_rows) - len(cleaned_rows)
                    print(f"Input records: {len(uncleaned_rows)}")
                    print(f"Valid records: {len(cleaned_rows)}")
                    print(f"Rejected records: {invalid}")

            except Exception as error:
                logging.exception("Could not clean sales data")

        elif choice == "5" :
            print(f"Total revenue: {rates['total_revenue']}")
            print(f"Average sale: {rates['average_sale']}")

            print("*****Revenue by branch*****")
            for branch, revenue in rates["branch_totals"].items():
                print(f"branch : " , branch ,"-->", revenue)

            print("*****Revenue by product*****")
            for product, revenue in rates["product_totals"].items():
                print(f"product : " , product ,"-->", revenue)

            print("*****Top 3 products*****")
            for product  in rates["top_products"].items():
                print(f"{product['product']} {product['revenue']}")

        elif choice == "6":
            try :
               export_report(rates,ROOT/"output")
               print(f"  JSON: {ROOT/"output" / 'report.json'}")
               print(f"  CSV: {ROOT/"output" / 'report.csv'}")

            except Exception as error:
               logging.exception("Couldnot export reports")


if __name__ == "__main__":
    main()
            
            



                

                 



