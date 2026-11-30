def calculate_average(numbers):
    total = 0

    for number in numbers:
        total += number

    average = total / len(numbers)

    return average

scores = [80, 90, 70]

result = calculate_average(scores)

print(f"Average: {result}")
 
# Print() debugging

def calculate_total(prices):

    total = 0

    for price in prices:

        print("Current price:", price)

        total += price

        print("Running total:", total)

    return total

prices = [100, 200, 300]

print("Final total:", calculate_total(prices))
