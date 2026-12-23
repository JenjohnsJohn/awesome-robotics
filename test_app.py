import unittest, app
class Tests(unittest.TestCase):
    def test_route_and_blocked_goal(self):
        grid=[[0,1,0],[0,0,0],[1,0,0]]
        self.assertEqual(app.shortest_path(grid,(0,0),(0,2)),[(0,0),(1,0),(1,1),(1,2),(0,2)])
        self.assertIsNone(app.shortest_path([[0,1],[1,0]],(0,0),(1,1)))
        with self.assertRaises(ValueError): app.shortest_path([[0,1]],(0,0),(0,1))
if __name__=="__main__": unittest.main()
