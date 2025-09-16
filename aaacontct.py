import sys
import logging
import argparse
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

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

        logging.info(f"Connecting to Mongo URI: {URI}")
        logging.info(f"Database: {Database}")
        logging.info(f"Collection: {Collection}")

        await connecting(URI,Database,Collection)

    except Exception as e:
        logging.error("An error occurred: "+str(e))
        print("Something is wrong")    
        sys.exit(1)



if __name__ == "__main__":
    asyncio.run(main())