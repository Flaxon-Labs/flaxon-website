import pytest

code = pytest.main(["-q", "-p", "no:cacheprovider", "test_app.py"])
print("tests finished ->", "all passed" if code == 0 else "failed")
