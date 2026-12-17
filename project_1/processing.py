import logging

def clean_rows(rows):
    cleanrows=[]
    for row in rows:
        try :
            branch = row["branch"].strip()
            product = row["product"].strip()
            qty = int(row["qty"])
            price = float(row["price"])
            if qty <= 0 or price <= 0 :
                raise ValueError('quntity and price cannot be naegative')
            
            cleanrows.append({"branch" : branch ,"product" :product ,"qty" : qty , "price" :price   })
        except(ValueError,TypeError,KeyError) as error :
            logging.warning("Skipping sales record %s: %s", rows, error)
    return cleanrows


def calculate(rows):
    total_revenue = 0
    branch_total = {}
    product_totals = {}

    for row in rows :
        qty = int(row["qty"])
        branch = row["branch"]
        product = row["product"]
        revenue = row["qty"]*row["price"]
        total_revenue += revenue 

        branch_total[branch]=branch_total.get(branch,0)+revenue
        product_totals[product]=product_totals.get(product,0)+revenue

    average_sale = total_revenue/len(rows) if rows else 0 

    top_products = sorted(product_totals.items(),key=lambda item:item[1],reverse=True)[:3]

    return {"total_revenue : " : total_revenue ,
            "average_sale : " :average_sale,
            "branch_total : " :branch_total ,
            "product_totals": product_totals,
            "top_products": top_products}


def export_report(report,folder="output"):
    import csv 
    import json
    from pathlib import Path 

    folder = Path(folder)
    folder.mkdir(parents=True,exist_ok=True)

    with open(folder / "report.json" ,"w",encoding="utf-8") as file :
        json.dump(report,file,indent=4,ensure_ascii=False)

    with open(folder/"report.csv","w",encoding="utf-8",newline=" ") as file :
        writer = csv.writer(file)
        writer.writerow(["branch","revenue"])
        writer.writerows(report["branch_totals"].items())






            