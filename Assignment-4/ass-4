orders = [
    {"id": 101,"customer": "Ahmed","city": "Alexandria","items": [
                    {"name": "Keyboard", "quantity": 1, "price": 700},
                    {"name": "Mouse", "quantity": 2, "price": 250} ] },

    {"id": 102,"customer": "Sara","city": "Cairo","items": [
                    {"name": "Headphones", "quantity": 1, "price": 900}] },

    {"id": 103,"customer": "Ahmed","city": "Alexandria","items": [
                    {"name": "USB Cable", "quantity": 3, "price": 100}]},
    
    {"id": 104,"customer": "Omar","city": "Giza","items": [
                    {"name": "Mouse", "quantity": 1, "price": 250},
                    {"name": "Monitor", "quantity": 1, "price": 3500}] },
    
    {"id": 105,"customer": "Mona","city": "Cairo","items": [
                    {"name": "Keyboard", "quantity": 1, "price": 700},
                    {"name": "USB Cable", "quantity": 2, "price": 100}] }
]


customers = set()
cities = set()
products = set()
for order in orders:
    customers.add(order['customer'])
    cities.add(order['city'])
    
    for item in order["items"]:
        products.add(item['name'])

print('Unique Customers : ',sorted(customers))
print('Unique cities : ',sorted(cities))
print('Unique products : ',sorted(products))
print('Number of Customers : ',len(customers))
print('Number of Cities : ',len(cities))
print('Number of Products : ',len(products))

order_summary = []
for order in orders :
    order_summary.append((order['id'] , order['customer'] , order['city'])) 
    # X,Y,Z=order['id'],order['customer'],order['city']
    # print(X,'-',Y,'-',Z)
for ID,CUST,CITY in order_summary:
    print(ID,'-',CUST,'-',CITY)

total_rev=0
order_price={}
for order in orders:
    total=0
    for item in order["items"]:
        x=item["quantity"]
        y=item["price"]
        z=x*y
        total+=z
        # print(order['id'],total)
    order_price[order['id']]=total
    total_rev+=total
print('order prices : ',order_price)
print('Total Revenue:',total_rev,'EGP')

Customer_Spending={}
for order in orders:
    total=0
    for item in order["items"]:
        total+=item["quantity"]*item["price"]

    customer = order["customer"]
    if customer not in Customer_Spending:
        Customer_Spending[customer] = 0
    
    Customer_Spending[customer] += total
    print(order['customer'],':',Customer_Spending[customer],'EGP')


# l_high = []
# # l_city = []

# for order in orders:
#     total = 0
#     for item in order["items"]:
#         total += item["quantity"] * item["price"]
#     if total > 1000:
#         l_high.append(order["id"])
# for order in orders:
#     if order["city"] == "Cairo":
#         l_city.append(order["id"])


High_Spending={}
for cust,spend in Customer_Spending.items():
    if spend > 1000 :
        High_Spending[cust]=spend
l_high = [order["id"]for order in orders if order_price[order["id"]] > 1000] 
l_city=[order["id"] for order in orders if order["city"] == "Cairo"]
print('Expensive Orders : ',l_high)
print('Cairo Orders : ',l_city)
print('High Spending Customers:',High_Spending)

print('========== CUSTOMER RANKING ========== ')
print('Rank Customer Total Spending') 
print('-------------------------------------- ')
sorted_customers = sorted(Customer_Spending.items(),key=lambda x: x[1], reverse=True)
# print(sorted_customers)
for rank , (cust,price) in enumerate(sorted_customers, 1):
    print(f'{rank}  {cust}  {price}'  , "EGP")