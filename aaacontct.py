import sys
import logging
import argparse
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime
from bson.objectid import ObjectId


versionField = "versionnr"
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

async def loadMaster(uri,Database,Collection,batchsizeValue,BatchId):
    try:
        src_system = "POC"
        count = 0
        cursor = None
        client = None
        batch_start_time = datetime.now().strftime("%Y.%m.%dT%H:%M:%S,%f")

        client = AsyncIOMotorClient(uri)

        batch_database = client.get_database(Database)
        batch_Collection = batch_database.get_collection('students')
        #customer_collection = client.get_database(Database).get_collection("CUSTOMER")
        #history_collection = client.get_database(Database).get_collection("CUSTOMER_HISTORY")

        batch_record = {
            "status":"CLOSED",
            "batchId":BatchId,
            "batchstarttime":batch_start_time
        }

        await batch_Collection.insert_one(batch_record)
        #total_record_count = customer_collection.count_documents({"Product.srcsystem":src_system})

        count_d = await batch_Collection.count_documents({"status":"CLOSED"})

        print("count-----",str(count_d))

        batch_size = int(batchsizeValue)
        cursor1 = batch_Collection.find({"status":"OPEN"}).batch_size(batch_size)
        #cursor = customer_collection.find({"Product.srssystem":src_system}).batch_size(batch_size)
        print("batchSIze-------",str(cursor1.batch_size))

        async for document in cursor1:
            print(document)
            count+=1
            #version_nr = saveHistory(document,history_collection)
            #document[versionField] = version_nr+1
            #version_nr+=1
            document["batchstarttime"] = batch_start_time
            #customer_collection.replace_one({"_id":ObjectId(document["_id"])},document,upsert=False)

            # if count % 50000 == 0 or count == total_record_count:
            #     logging.info(f"PROCESSED RECORD COUNT - {count}")

    finally:
        if cursor1 is not None:
            await cursor1.close()
        if client is not None:
            client.close()    


# async def saveHistory(doc,history_collection):
#     customer_master_id = str(doc["_id"])
#     version_nr = doc.get("version",0)
#     history_data = doc.copy()
#     history_data["customermasterid"] = customer_master_id
#     history_data["version"] = version_nr
#     history_data.pop("_id":None)
#     history_collection.insert_one(history_data)
#     return version_nr

async def connecting(uri,Database,Collection):
    try:
        client = None
        cursor = None

        client = AsyncIOMotorClient(uri)
        database = client.get_database(Database)
        manager_collection = database.get_collection(Collection)
        cursor = manager_collection.find()
        async for document in cursor:
            print(document)

    except Exception as e:
        logging.error("Database is not connected"+str(e))

def parse_args(args=None):
    parser = argparse.ArgumentParser(description='Testing purpose')
    parser.add_argument('uri',type=str,help='mongo uri')
    parser.add_argument('Database',type=str,help='Database')
    parser.add_argument('Collection',type=str,help='Collection')
    parser.add_argument('BatchSizeValue',type=str)
    parser.add_argument('BatchId',type=str)
    return parser.parse_args(args)

async def main():

    #parser = argparse.ArgumentParser(description='Testing purpose')
    #parser.add_argument('uri',type=str,help='mongo uri')
    #parser.add_argument('Database',type=str,help='Database')
    #parser.add_argument('Collection',type=str,help='Collection')

    try:
        args = parse_args()

        URI = args.uri
        Database = args.Database
        Collection = args.Collection
        BatchSizeValue = args.BatchSizeValue
        BatchId = args.BatchId

        logging.info(f"Connecting to Mongo URI: {URI}")
        logging.info(f"Database: {Database}")
        logging.info(f"Collection: {Collection}")
        logging.info(f"BatchSizeValue: {BatchSizeValue}")
        logging.info(f"BatchId: {BatchId}")

        await connecting(URI,Database,Collection)
        await loadMaster(URI,Database,Collection,BatchSizeValue,BatchId)

    except Exception as e:
        logging.error("An error occurred: "+str(e))
        print("Something is wrong")    
        sys.exit(1)



if __name__ == "__main__":
    asyncio.run(main())