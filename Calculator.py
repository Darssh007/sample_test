
def calculate_total(price, quantity):
    # Bug: Addition instead of multiplication
    total = price + quantity
    return total


def get_user(user_id):
    # Security issue: SQL query built using string formatting
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return query


def find_duplicates(numbers):
    # Performance issue: Nested loops
    duplicates = []

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j]:
                if numbers[i] not in duplicates:
                    duplicates.append(numbers[i])

    return duplicates


def process_data(data):
    x = data
    y = 100
    z = x * y
    return z
