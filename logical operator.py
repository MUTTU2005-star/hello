


a = True
b = False

# Logical AND
print("AND Operator:")
print("a and a:", a and a)  # True
print("a and b:", a and b)  # False
print("b and b:", b and b)  # False

# Logical OR
print("\nOR Operator:")
print("a or a:", a or a)    # True
print("a or b:", a or b)    # True
print("b or b:", b or b)    # False

# Logical NOT
print("\nNOT Operator:")
print("not a:", not a)      # False
print("not b:", not b)      # True

# Combined logic
print("\nCombined Logical Operations:")
print("(a and b) or (not b):", (a and b) or (not b))  # True
print("not (a or b):", not (a or b))                  # False
