import json
import os

import boto3

TABLE_NAME = "items"
BUCKET_NAME = "items"

ENDPOINT_URL = os.environ.get("AWS_ENDPOINT_URL", "http://localhost:4566")

dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url=ENDPOINT_URL,
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test",
)
s3 = boto3.client(
    "s3",
    endpoint_url=ENDPOINT_URL,
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test",
)
table = dynamodb.Table(TABLE_NAME)


def ensure_table_and_bucket():
    if TABLE_NAME not in [t.name for t in dynamodb.tables.all()]:
        dynamodb.create_table(
            TableName=TABLE_NAME,
            KeySchema=[{"AttributeName": "id", "KeyType": "HASH"}],
            AttributeDefinitions=[{"AttributeName": "id", "AttributeType": "S"}],
            BillingMode="PAY_PER_REQUEST",
        )
        table.wait_until_exists()

    if BUCKET_NAME not in [b["Name"] for b in s3.list_buckets().get("Buckets", [])]:
        s3.create_bucket(Bucket=BUCKET_NAME)


def _write(item):
    table.put_item(Item=item)
    s3.put_object(Bucket=BUCKET_NAME, Key=f"{item['id']}.json", Body=json.dumps(item))


def get_item(item_id):
    return table.get_item(Key={"id": item_id}).get("Item")


def list_items():
    return table.scan().get("Items", [])


def save_item(item):
    if get_item(item["id"]) is not None:
        return False
    _write(item)
    return True


def update_item(item):
    if get_item(item["id"]) is None:
        return False
    _write(item)
    return True


def delete_item(item_id):
    if get_item(item_id) is None:
        return False
    table.delete_item(Key={"id": item_id})
    s3.delete_object(Bucket=BUCKET_NAME, Key=f"{item_id}.json")
    return True


def reset():
    for item in list_items():
        delete_item(item["id"])
