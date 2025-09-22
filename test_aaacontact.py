import unittest
from aaacontct import parse_args,main
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.errors import ConnectionFailure
from unittest import mock
import sys,argparse


# class TestMongoConnectionMotor(unittest.IsolatedAsyncioTestCase):

#     async def asyncSetUp(self):
#         self.host = "localhost"
#         self.port = 27017
#         self.db_name = "Employees"
#         self.client = None

#     async def test_mongo_connection(self):
#         try:
#             self.client = AsyncIOMotorClient(self.host,self.port)
#             await self.client.admin.command({"ping":1})
#             self.assertTrue(True,"MongoDb Connection successfull")
#         except ConnectionFailure as e:
#             self.fail(f"MongoDB connection failed: {e}")    

#     async def asyncTearDown(self):
#         if self.client is not None:
#             self.client.close()          


class Parse_Args(unittest.TestCase):

    def test_parse_args_from_sysargv(self):
        test_args = ['mongodb://localhost:27017', 'Employees', 'Managers',"100","batch123"]
        parsed_args = parse_args(test_args)
    
        self.assertEqual(parsed_args.uri, 'mongodb://localhost:27017')
        self.assertEqual(parsed_args.Database, 'Employees')
        self.assertEqual(parsed_args.Collection, 'Managers')
        self.assertEqual(parsed_args.BatchSizeValue,'100')
        self.assertEqual(parsed_args.BatchId,"batch123")


    def test_parse_args(self):
        
        args = parse_args([
            "localhost:27017",
            "Employees",
            "Managers"
        ])

        self.assertEqual(args.uri,"localhost:27017")
        self.assertEqual(args.Database,"Employees")
        self.assertEqual(args.Collection,"Managers")



if __name__ == "__main__":
    unittest.main()