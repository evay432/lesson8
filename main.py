#import logging
#logging.basicConfig(filename='file_info.log', filemode='w', level=logging.INFO)
#logging.debug('info')
#logging.info('info2')
#logging.debug('info3')

#assert 2+2==5




#"""
#>>> 2+2
#5
#"""

#if __name__ =="__main__":
#    import doctest
#    doctest.testmod()


import unittest
from main import *

def multiple(a, b):
    return a * b

class My_Test(unittest.TestCase):

    def test1(self):
        self.assertEqual(multiple(1, 4), 4)
    def test2(self):
        self.assertEqual(multiple(1, "abc"), ["abc"])


if __name__== "__main__":
    unittest.main()