import pytest
from typing import AsyncIterator, List, Dict, Any
from unittest.mock import AsyncMock, patch, MagicMock
from motor.motor_asyncio import AsyncIOMotorClient
from aaacontct import (parse_args)
import pytest_asyncio

#pytestmark = pytest.mark.asyncio

@pytest_asyncio.fixture
async def mongo_client():
    client = AsyncIOMotorClient("localhost:27017")
    yield client
    client.close()

@pytest.mark.asyncio
async def test_create_collection_and_insert(mongo_client):
    db = mongo_client["school"]
    coll = db["stud"]

    await coll.drop()
    doc = {"status":"CLOSED",
            "batchId":"test_batch_001"}
    
    insert_result = await coll.insert_one(doc)
    assert insert_result.inserted_id is not None

    found = await coll.find_one({"_id":insert_result.inserted_id})
    assert found["status"] == "CLOSED"
    assert found["batchId"] == "test_batch_001"

    await coll.drop()


@pytest.fixture
def test_config()->Dict[str,Any]:
    return{
        "test_uri":"localhost:27017",
        "test_db":"school",
        "test_batch_id":"test_batch_001",
        "test_batch_size":"10",
        "test_collection":"stud"
    }

@pytest.fixture
def mock_args(test_config) -> MagicMock:
    """Mock argument parser result."""
    mock_args = MagicMock()
    mock_args.uri = test_config["test_uri"]
    mock_args.Database = test_config["test_db"]
    mock_args.Collection = test_config["test_collection"]
    mock_args.BatchSizeValue = test_config["test_batch_size"]
    mock_args.BatchId = test_config["test_batch_id"]
    return mock_args

def test_parse_args_with_mock_args(mock_args):
    # Here you actually use the fixture and assert
    assert mock_args.uri == "localhost:27017"
    assert mock_args.Database == "school"
    assert mock_args.Collection == "stud"
    assert mock_args.BatchSizeValue == "10"
    assert mock_args.BatchId == "test_batch_001"