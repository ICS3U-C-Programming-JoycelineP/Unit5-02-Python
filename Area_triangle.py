#!/usr/bin/env python3
# Created By: Joyceline
# Created on: December 1, 2026
# This program asks the user for values
# to use a function


def calculate_area(height, base):
    # calculate area

    # calculate the area of the triangle of the user input
    area = 0.5 * base * height

    # display the results
    print("The area is {} cm².".format(area))


def main():
    # This function gets the base and height

    try:
        # This asks the user's input
        height = float(input("Enter the height of the triangle (cm): "))
        base = float(input("Enter the base of the triangle (cm): "))
        print("")

        # Check if values are positive
        if height > 0 and base > 0:
            calculate_area(height, base)

        else:
            print("Base and height should be positive numbers.")

    except ValueError:
        print("Base and height should be numbers.")


if __name__ == "__main__":
    main()
