inventory=[
    {
        "name":"notebook",
        "quantity":14,
        "price":float(150.00)
    },
    {
        "name":"pen",
        "quantity":52,
        "price":float(15.00)
    },
    {
        "name":"hp elitebook",
        "quantity":27,
        "price":float(45000.00)
    },
    {
        "name":"sleeping with sirens vinyl",
        "quantity":5,
        "price":float(5750.00)
    }
]




while True:
    print("Welcome to the Pierce's Inventory Management System!\nYou can do the following:\nA.Add a new Item\nB.View all items\nC.Update an item\nD.Delete an item\nE.Search an item by name\nF.Exit")

    user_input=input("What would you want to do:A,B,C,D,E or F: ").upper()

    if user_input=="A":
        print("What item do you want to add?")
        repeated_item=False

        New_name=input("Name of the product being added: ").lower()
        for items in inventory:
            if items["name"]==New_name:
                print("This item is already in the inventory")
                repeated_item=True
                break

        if repeated_item==False:
            try:
                New_quantity=int(input("What is the quantity of the product: "))
                New_price=float(input("How much is each of your product: "))

                inventory.append({
                        "name":New_name,
                        "quantity":New_quantity,
                        "price":New_price
                        })
            except ValueError:
                print("Please type an actual number for the quantitiy and a decimal point number for the price")


    elif user_input=="B":
        print("The Items in your Inventory are: ")
        for items in inventory:
            print(f"Name: {items["name"]}, Quantity: {items["quantity"]}, Price: {items["price"]}")


    elif user_input=="C":
        updateitem=str(input("What is the name of the product being updated: ")).lower()

        product_modified=False
        for items in inventory:
            if items["name"]==updateitem:
                product_modified=True
                print("What do you want to update?")
                updated_category=input("Name, Quantity or Price: ").lower()
                if updated_category=="name":
                    updated_name=input(f"What is the new name of {items['name']}: ").lower()
                    items["name"]=updated_name
                elif updated_category=="quantity":
                    try:
                        updated_quantity=int(input(f"What is the new quantity of {items['name']}: "))
                        items["quantity"]=updated_quantity
                    except ValueError:
                        print("Please type an actual integer")


                else:
                    try:
                        updated_price=float(input(f"What is the new price of {items['name']}: "))
                        items["price"]=updated_price
                    except ValueError:
                        print("Please type a decimal value.")
                        break

        if product_modified==False:
            print("The item is not in the inventory")


    elif user_input=="D":
        death_row_item=input("What is the name of the item you want to delete: ").lower()

        item_deleted=False

        for items in inventory:
            if death_row_item == items["name"]:
              inventory.remove(items)
              print("Item deleted Successfully")
              item_deleted=True
              break

        if item_deleted==False:
            print("Item not found")

    elif user_input=="E":
        searched_item=input("What is the name of the item you are searching: ").lower()

        found=False
        for items in inventory:
            if searched_item in items["name"]:
                print(f"The item you are searching for is:\nName:{items['name']}, Quantity:{items['quantity']}, Price:{items['price']}")
                found=True
                break

        if found==False:
            print("The item is not in the inventory")

    elif user_input == "F":
        break

    else:
        print("Invalid option")
