
	import sys
	import unittest

	import src.DevOps

	class ExampleTest(unittest.TestCase):

		def setUpClass(cls) -> None:
			cls.DEBUG = True
			cls.VERBSON = True
		

	if __name__ == "__main__":
		unittest.main()
	