import unittest

def Test(test):
  name = test.__name__
  
  try:
    test(unittest.TestCase())
    print(f"✅ {name}")
  except Exception as ex:
    print(f"❌ {name}\n{ex}")

  return test
