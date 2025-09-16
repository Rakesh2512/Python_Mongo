import unittest
from aaacontct import parse_args

class TestMain(unittest.IsolatedAsyncioTestCase):

    def test_parse_args(self):
        args = parse_args([
            "uri","localhost:27017",
            "Database","Employees",
            "Collection","Managers"
        ])

        self.assertEqual(args.uri,"localhost:27017")
        self.assertEqual(args.Database,"Employees")
        self.assertEqual(args.Collection,"Managers")



if __name__ == "__main__":
    unittest.main()