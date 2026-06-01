## Task 7: Mini Project – Export Discounted Prices

prices = {
    "Mouse": 500,
    "Keyboard": 800,
    "Monitor": 7000,
    "Pendrive": 400,
    "Camera": 5000
}

discount = float(input("Enter discount percentage: "))

total = 0
count = 0

with open("discount_report.txt", "w") as file:

    file.write("Product | Original Price | Discounted Price\n")

    for product in prices:

        original_price = prices[product]

        discounted_price = original_price - (original_price * discount / 100)

        file.write(product + " | " +
                   str(original_price) + " | " +
                   str(discounted_price) + "\n")

        total = total + discounted_price
        count = count + 1

    average = total / count

    file.write("\nTotal Items: " + str(count))
    file.write("\nAverage Discounted Price: " + str(average))

with open("discount_report.txt", "r") as file:
    print(file.read())