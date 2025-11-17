import unittest

def osszeadd(a:int, b:int) -> int:
    return a+b

class tesztek(unittest.TestCase):
    def test_nulla(self):
        fgv = osszeadd(1, -1)
        self.assertEqual(fgv, 0)

    
unittest.main()