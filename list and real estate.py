def getFloatInput(prompt):
    """
    Prompts the user for a float value.
    Ensures the value is numeric, non-zero, and positive.
    Returns a valid float.
    """
    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Error: Value must be greater than zero. Please try again.")
            else:
                return value

        except ValueError:
            print("Error: Invalid input. Please enter a numeric value.")


def getMedian(values):
    """
    Receives a sorted list of numbers and returns the median.
    Custom implementation (does NOT use statistics.median).
    """
    count = len(values)
    mid = count // 2

    if count % 2 == 1:
        # Odd number
        return values[mid]
    else:
        # Even number
        return (values[mid - 1] + values[mid]) / 2


def main():
    sales_list = []

    while True:
        # get sales price
        sale_price = getFloatInput("Enter property sales value: ")
        sales_list.append(sale_price)

        # ask enter another value
        while True:
            choice = input("Enter another value Y or N: ").strip().lower()
            if choice == 'y':
                break
            elif choice == 'n':
                break
            else:
                print("Error: Please enter Y or N.")

        if choice == 'n':
            break

    # Sort list
    sales_list.sort()

    # sorted sales values output
    print("\n--- Property Sales Values ---")
    for value in sales_list:
        print(f"${value:,.2f}")

    minimum = sales_list[0]
    maximum = sales_list[-1]
    total = sum(sales_list)
    average = total / len(sales_list)
    median = getMedian(sales_list)
    commission = total * 0.03

    # analytics output
    print("\n--- Sales Analytics ---")
    print(f"Minimum Sale:   ${minimum:,.2f}")
    print(f"Maximum Sale:   ${maximum:,.2f}")
    print(f"Total Sales:    ${total:,.2f}")
    print(f"Average Sale:  ${average:,.2f}")
    print(f"Median Sale:   ${median:,.2f}")
    print(f"Commission:    ${commission:,.2f}")

main()