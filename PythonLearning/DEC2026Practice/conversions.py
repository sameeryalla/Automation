#type conversion functions
def convert_to_int(value):
    try:
        return int(value)
    except ValueError:
        print(f"Cannot convert {value} to int.")
        return None

def convert_to_float(value):
    try:
        return float(value)
    except ValueError:
        print(f"Cannot convert {value} to float.")
        return None

def convert_to_str(value):
    return str(value)

print(convert_to_int(3.14))  # Output: 123
print(convert_to_float("123"))  # Output: 123.0
print(convert_to_str(123))  # Output: "123"