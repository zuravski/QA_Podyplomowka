def generate_records(count):
    records = []

    for number in range(count):
        records.append({
            "id": number,
            "value": number % 1000,
            "active": number % 2 == 0
        })

    return records


def filter_records(records):
    return [
        record for record in records
        if record["active"] and record["value"] > 500
    ]


def calculate_average(records):
    if not records:
        return 0

    total = sum(record["value"] for record in records)

    return total / len(records)


def main():
    records = generate_records(2500000)
    filtered_records = filter_records(records)
    average = calculate_average(filtered_records)

    print(f"Records: {len(records)}")
    print(f"Filtered records: {len(filtered_records)}")
    print(f"Average value: {average:.2f}")


if __name__ == "__main__":
    main()
