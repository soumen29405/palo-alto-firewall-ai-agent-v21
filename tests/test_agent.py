import unittest
from agent import workflow
class Tests(unittest.TestCase):
 def setUp(self): self.p={"r":{"action":"allow","meta":{"x":1}}};self.c={"rule":"r","action":"deny"}
 def test_pending(self): self.assertEqual(workflow(self.p,self.c)["status"],"pending_review")
 def test_reject(self): self.assertEqual(workflow(self.p,self.c,"reject")["after"],self.p)
 def test_approve(self): self.assertEqual(workflow(self.p,self.c,"approve")["after"]["r"]["action"],"deny")
 def test_restore(self): self.assertEqual(workflow(self.p,self.c,"approve")["restored"],self.p)
 def test_unknown(self): self.assertEqual(workflow(self.p,{"rule":"x","action":"deny"},"approve")["status"],"unknown_rule")
 def test_decision(self):
  with self.assertRaises(ValueError): workflow(self.p,self.c,"execute")
 def test_extra(self):
  with self.assertRaises(ValueError): workflow(self.p,{**self.c,"x":1})
 def test_policy(self):
  with self.assertRaises(ValueError): workflow({"r":{"action":"drop"}},self.c)
 def test_copy(self):
  x=workflow(self.p,self.c,"approve");x["after"]["r"]["meta"]["x"]=2;self.assertEqual(x["before"]["r"]["meta"]["x"],1)
 def test_input(self): workflow(self.p,self.c,"approve");self.assertEqual(self.p["r"]["action"],"allow")
