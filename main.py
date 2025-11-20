purchases = [
    {"item": "apple", "category": "fruit", "price": 1.2, "quantity": 10},
    {"item": "banana", "category": "fruit", "price": 0.5, "quantity": 5},
    {"item": "milk", "category": "dairy", "price": 1.5, "quantity": 2},
    {"item": "bread", "category": "bakery", "price": 2.0, "quantity": 3},
]
def total_revenue(vhod):
    sum = 0
    for i in vhod:
        sum += i["price"] * i["quantity"]
    return(sum)
def items_by_category(vhod):
    catg = {"fruit": [], "dairy": [], "bakery": []}
    for i in vhod:
        catg[i["category"]].append(i["item"])
    return(catg)
def expensive_purchases(vhod1, min):
    l = list(vhod1)
    res = []
    j = 0
    for i in vhod1:
        if i["price"] > min:
            res.append(l[j])
        j += 1
    return(res)
def average_price_by_category(vhod):
    sum_catg = {"fruit": [0, 0], "dairy": [0, 0], "bakery": [0, 0]}
    #j = 0
    #res = Counter()
    for i in vhod:
        if i["category"] == 'fruit':
            sum_catg["fruit"][0] += i["price"]
            sum_catg["fruit"][1] += 1
        if i["category"] == 'dairy':
            sum_catg["dairy"][0] += i["price"]
            sum_catg["dairy"][1] += 1
        if i["category"] == 'bakery':
            sum_catg["bakery"][0] += i["price"]
            sum_catg["bakery"][1] += 1
    sr_catg = {"fruit": sum_catg["fruit"][0] / sum_catg["fruit"][1],
               "dairy": sum_catg["dairy"][0] / sum_catg["dairy"][1],
               "bakery": sum_catg["bakery"][0] / sum_catg["bakery"][1]}
    return(sr_catg)
def most_frequent_category(vhod):
    max = 0
    res = ""
    for i in vhod:
        if i["quantity"] > max:
            max = i["quantity"]
            res = i["category"]
    return(res)
print ("Общая выручка: ", total_revenue(purchases))
print ("Товары по категориям: ", items_by_category(purchases))
print ("Покупки дороже 1.0: ", expensive_purchases(purchases, 1.0))
print ("Средняя цена по категориям: ", average_price_by_category(purchases))
print ("Категория с наибольшим количеством проданных товаров: ", most_frequent_category(purchases))
