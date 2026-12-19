transactions = [
    {"id": "T1001", "customer": "Ava", "category": "Electronics", "amount": 249.99, "status": "completed"},
    {"id": "T1002", "customer": "Liam", "category": "Office", "amount": 89.50, "status": "completed"},
    {"id": "T1003", "customer": "Ava", "category": "Electronics", "amount": 129.99, "status": "pending"},
    {"id": "T1004", "customer": "Noah", "category": "Furniture", "amount": 450.00, "status": "completed"},
    {"id": "T1005", "customer": "Mia", "category": "Office", "amount": 35.00, "status": "refunded"},
    {"id": "T1006", "customer": "Liam", "category": "Electronics", "amount": 199.99, "status": "completed"},
    {"id": "T1007", "customer": "Zoe", "category": "Furniture", "amount": 275.00, "status": "pending"},
    {"id": "T1008", "customer": "Noah", "category": "Office", "amount": 120.00, "status": "completed"},
    {"id": "T1009", "customer": "Mia", "category": "Electronics", "amount": 79.99, "status": "completed"},
    {"id": "T1010", "customer": "Ava", "category": "Furniture", "amount": 310.00, "status": "completed"}
]

#returns the total amount of transactions
def total_transactions(transaction):

    if transaction == []:
        return 0
    
    total = 0

    for i in range(len(transaction)):
        total += 1

    return total

#returns the number of completed transactions
def completed_transactions(transactions):

    if transactions == []:
        return 0

    total = 0

    for i in range(len(transactions)):
        if transactions[i]["status"] == "completed":
            total += 1

    return total

#returns the number of pending transactions
def pending_transactions(transactions):

    if transactions == []:
        return 0
    
    total = 0

    for i in range(len(transactions)):
        if transactions[i]["status"] == "pending":
            total += 1

    return total

#returns the number of refunded transactions
def refunded_transactions(transaction):

    if transaction == []:
        return 0

    total = 0

    for i in range(len(transaction)):
        if transaction[i]["status"] == "refunded":
            total += 1

    return total

#returns the total revenue from completed transactions
def total_completed_revenue(transactions):

    if transactions == []:
        return 0

    total_revenue = 0

    for i in range(len(transactions)):
        if transactions[i]["status"] == "completed":
            total_revenue += transactions[i]["amount"]

    return total_revenue

#returns average completed transaction value
def avg_completed_transaction_value(transactions):

    if transactions == []:
        return 0

    total = total_completed_revenue(transactions)

    complete = completed_transactions(transactions)

    if complete == 0:
        return 0

    average = total / complete

    return round(average, 2)

#returns the highest value completed transaction
def highest_value_transaction(transaction):

    if transaction == []:
        return 0

    highest = []

    for i in range(len(transaction)):
        if transaction[i]["status"] == "completed":
            highest.append(transaction[i]["amount"])

    high = 0

    for i in range(len(highest)):
        if highest[i] > high:
            high = highest[i]

    return high

#returns the lowest value completed transaction
def lowest_value_transaction(transactions):

    lowest = None

    for i in transactions:
        if i["status"] == "completed":
            amount = i["amount"]
            if lowest is None or amount < lowest:
                lowest = amount

    return lowest

#returns completed revenue for the any of the categories
def dynamic_calculation(transactions):

    if transactions == []:
        return {}

    hold = []

    for category in transactions:
        if category["status"] == "completed":
            hold.append(category["category"])

    unique_categories = []

    for category in hold:
        if category not in unique_categories:
            unique_categories.append(category)

    revenue_by_category = {}

    for category in unique_categories:
        amount = 0

        for transaction in transactions:
            if transaction["category"] == category and transaction["status"] == "completed":
                amount += transaction["amount"]

        revenue_by_category[category] = round(amount, 2)

    return revenue_by_category

#returns customer spending analysis

def customer_spending_analysis(transactions):

    if transactions == []:
        return 0

    unique_customer = []

    for customer in transactions:
        if customer["customer"] not in unique_customer:
            unique_customer.append(customer["customer"])

    customer_revenue = {}

    for customer in unique_customer:
        amount = 0

        for transaction in transactions:
            if transaction["customer"] == customer and transaction["status"] == "completed":
                amount += transaction["amount"]

        customer_revenue[customer] = round(amount, 2)

    return customer_revenue

#returns highest spending customer
def customer_revenue_high(transactions):

    if transactions == []:
        return None

    total_revenue = customer_spending_analysis(transactions)

    cs = {}

    highest = 0
    name = " "

    for customer in total_revenue:
        if total_revenue[customer] > highest:
            highest = total_revenue[customer]
            name = customer

    return name, highest
#returns the status that the caller wants , example: all pending transactions
def transaction_search(transactions, status):

    if transactions == []:
        return []

    if status is None:
        return []

    status_list = []

    for state in transactions:
        if state["status"] == status:
            status_list.append(state)
        

    return status_list

#spending analysis that identifies each customer's purchasing behavior and determines who contributes the most revenue.
def spending_analysis(transactions):

    if transactions == None:
        return None

    persons = {}
    
    for i in range(len(transactions)):

        if transactions[i]["status"] == "completed":
            if transactions[i]["customer"] not in persons:
                persons[transactions[i]["customer"]] = {
                    "revenue": transactions[i]["amount"],
                    "total": 1,
                }

            else: 
                persons[transactions[i]["customer"]]["revenue"] += transactions[i]["amount"]
                persons[transactions[i]["customer"]]["total"] += 1

    for person in persons:
        persons[person]["average"] = persons[person]["revenue"] / persons[person]["total"]

                

            








    

    
    




# for i, transaction in enumerate(transactions):
    


