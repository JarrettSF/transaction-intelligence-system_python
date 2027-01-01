transactions = [
    {"id": "T1001", "customer": "Ava", "category": "Electronics", "amount": 249.99, "status": "completed"},
    {"id": "T1002", "customer": "Liam", "category": "Clothing", "amount": 89.50, "status": "completed"},
    {"id": "T1003", "customer": "Emma", "category": "Groceries", "amount": 45.75, "status": "pending"},
    {"id": "T1004", "customer": "Noah", "category": "Electronics", "amount": 599.99, "status": "completed"},
    {"id": "T1005", "customer": "Ava", "category": "Groceries", "amount": 32.40, "status": "completed"},
    {"id": "T1006", "customer": "Sophia", "category": "Clothing", "amount": 120.00, "status": "refunded"},
    {"id": "T1007", "customer": "Liam", "category": "Electronics", "amount": 349.99, "status": "completed"},
    {"id": "T1008", "customer": "Mason", "category": "Groceries", "amount": 67.25, "status": "completed"},
    {"id": "T1009", "customer": "Emma", "category": "Clothing", "amount": 75.00, "status": "completed"},
    {"id": "T1010", "customer": "Noah", "category": "Groceries", "amount": 28.99, "status": "pending"},
    {"id": "T1011", "customer": "Ava", "category": "Electronics", "amount": 899.99, "status": "completed"},
    {"id": "T1012", "customer": "Sophia", "category": "Groceries", "amount": 54.30, "status": "completed"},
    {"id": "T1013", "customer": "Mason", "category": "Clothing", "amount": 149.99, "status": "completed"},
    {"id": "T1014", "customer": "Liam", "category": "Groceries", "amount": 38.50, "status": "refunded"},
    {"id": "T1015", "customer": "Emma", "category": "Electronics", "amount": 429.99, "status": "completed"},
    {"id": "T1016", "customer": "Noah", "category": "Clothing", "amount": 95.00, "status": "completed"},
    {"id": "T1017", "customer": "Ava", "category": "Clothing", "amount": 110.00, "status": "pending"},
    {"id": "T1018", "customer": "Sophia", "category": "Electronics", "amount": 699.99, "status": "completed"},
    {"id": "T1019", "customer": "Mason", "category": "Groceries", "amount": 82.75, "status": "completed"},
    {"id": "T1020", "customer": "Liam", "category": "Clothing", "amount": 159.99, "status": "completed"},
    {"id": "T1021", "customer": "Emma", "category": "Groceries", "amount": 41.25, "status": "refunded"},
    {"id": "T1022", "customer": "Noah", "category": "Electronics", "amount": 799.99, "status": "completed"},
    {"id": "T1023", "customer": "Sophia", "category": "Clothing", "amount": 135.50, "status": "completed"},
    {"id": "T1024", "customer": "Mason", "category": "Electronics", "amount": 529.99, "status": "pending"},
    {"id": "T1025", "customer": "Ava", "category": "Groceries", "amount": 62.80, "status": "completed"},
    {"id": "T1026", "customer": "Liam", "category": "Electronics", "amount": 459.99, "status": "completed"},
    {"id": "T1027", "customer": "Emma", "category": "Clothing", "amount": 89.99, "status": "completed"},
    {"id": "T1028", "customer": "Noah", "category": "Groceries", "amount": 73.40, "status": "completed"},
    {"id": "T1029", "customer": "Sophia", "category": "Electronics", "amount": 899.50, "status": "refunded"},
    {"id": "T1030", "customer": "Mason", "category": "Clothing", "amount": 199.99, "status": "completed"},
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
        return 0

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

    if persons == {}:
            return 0
    for person in persons:
       
        name = person
        highest = persons[name]["revenue"]
        break
    for person in persons:
        if persons[person]["revenue"] > highest:
            highest = persons[person]["revenue"]
            name = person

    for person in persons:
        for data in persons[person]:


            print(persons[person][data])

#identify duplicate ids in dictionary of transactions and return them
def identify_duplicates(transactions):

    duplicates = {}
    new_duplicates = set()

    for i in range(len(transactions)):

        if transactions[i]["id"] not in duplicates:
            duplicates[transactions[i]["id"]] = 1
        else:
            duplicates[transactions[i]["id"]] += 1

    for duplicate in duplicates:    
        if duplicates[duplicate] > 1:
            new_duplicates.add(duplicate)


    return list(new_duplicates)

#highest amount spent for each customer and their average spent
def spending_report(transactions):

    customers = {

        }
    
    
    for i in range(len(transactions)):
        if transactions[i]["customer"] not in customers:
            if transactions[i]["status"] == "completed":
                customers[transactions[i]["customer"]] = {}
                customers[transactions[i]["customer"]]["total"] = 1
                customers[transactions[i]["customer"]]["amount"] = transactions[i]["amount"]
                customers[transactions[i]["customer"]]["highest_transaction"] = transactions[i]["amount"]
                    
        else:
            if transactions[i]["status"] == "completed":
                    customers[transactions[i]["customer"]]["total"] += 1
                    customers[transactions[i]["customer"]]["amount"] += transactions[i]["amount"]
                    if transactions[i]["amount"] > customers[transactions[i]["customer"]]["highest_transaction"]:
                        customers[transactions[i]["customer"]]["highest_transaction"] = transactions[i]["amount"]
        
    for customer in customers:
                
        customers[customer]["average"] = customers[customer]["amount"] / customers[customer]["total"]

    return customers

#passed in customers from the prior function and returned top spender, most transactions, highest indivdual transaction and organized customer ranked by amount
def top_customer(customers):
    highest_amount = 0
    total = 0
    highest_transaction = 0
    lowest_transaction = 0
    name = ""
    n = ""
    na = ""
    for customer in customers:
        if customers[customer]["amount"] > highest_amount:
            highest_amount = customers[customer]["amount"]
            name = customer
        if customers[customer]["total"] > total:
            total = customers[customer]["total"]
            n = customer
        if customers[customer]["highest_transaction"] > highest_transaction:
            highest_transaction = customers[customer]["highest_transaction"]
            na = customer

    print("Top Spending Customer: ", name, " - ", highest_amount)
    print("Most Transactions: ", n, " - ", total)
    print(" Highest Individual Transaction: ", na, " - ", highest_transaction)

    #rank customer amount highest to least
    remaining = customers.copy()
    rank = 1

    while remaining:
        highest = 0
        name = " "
        for customer in remaining:
            if remaining[customer]["amount"] > highest:
                highest = remaining[customer]["amount"]
                name = customer

        print( rank, name, remaining[name]["amount"])

        del remaining[name]
        rank += 1











        

















"""

# everything below this line is just stuff im working on
node3 = ListNode(30)
node2 = ListNode(20, node3)
node1 = ListNode(10, node2)

head = node1
total = 0
current = head
while current  is not None:
    total += current.val
    current = current.next

print(total)







# for i, transaction in enumerate(transactions):
    


"""