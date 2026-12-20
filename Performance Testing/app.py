from fastapi import FastAPI, Query

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/records")
def get_records(count: int = Query(default=100, ge=1, le=10000)):
    records = []

    for number in range(count):
        records.append({
            "id": number,
            "value": number % 1000,
            "active": number % 2 == 0
        })

    active_records = [
        record for record in records
        if record["active"]
    ]

    total = sum(record["value"] for record in active_records)

    return {
        "requested_records": count,
        "active_records": len(active_records),
        "total_value": total
    }
