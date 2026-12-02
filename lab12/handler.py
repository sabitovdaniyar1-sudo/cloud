def handler(event, context):
    name = "World"
    if event.get("queryStringParameters"):
        name = event["queryStringParameters"].get("name", "World")

    body = {
        "message": f"Hello, {name}!",
        "lab": "ЛР 12 — Serverless",
        "status": "ok"
    }

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": __import__("json").dumps(body, ensure_ascii=False)
    }