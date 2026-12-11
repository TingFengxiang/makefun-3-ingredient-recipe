#!/usr/bin/env python3
"""Entry for make.fun "The 3-Ingredient Home Recipe That Tastes Expensive" bounty.

Prints the entry text (one line, 160 characters, at the 160-character cap)."""

# The line is built from its parts, so the recipe's shape is visible
# in the code as well as in the line:
#   - the three ingredients: eggs, brown butter, chives
#   - the trick: brown the butter till it smells like hazelnuts, poach low and slow
#   - the finish: chives and flaky salt, tastes like a Paris bistro
SHOPPING = "Eggs, brown butter, chives:"
METHOD = "brown butter till it smells like hazelnuts, poach eggs low and slow,"
PLATING = "finish with chives and flaky salt \u2014 tastes like a Paris bistro."

def main():
    # Join the parts with a single space: the printed line is identical.
    print(" ".join([SHOPPING, METHOD, PLATING]))


if __name__ == "__main__":
    main()
