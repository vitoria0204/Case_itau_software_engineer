import json
import pickle
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("survivors")

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

def lambda_handler(event, context):

    body = json.loads(event["body"])
    passenger_id = body["id"]
    features = body["features"]

    prob = model.predict_proba([features])[0][1]

    table.put_item(
        Item={
            "id": passenger_id,
            "probability": float(prob)
        }
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "id": passenger_id,
            "probability": prob
        })
    }

response = table.scan()
items = response["Items"]

table.get_item(Key={"id": passenger_id})

table.delete_item(Key={"id": passenger_id})
