import sys,json,importlib.util,inspect
sys.dont_write_bytecode=True
sys.path.insert(0,'verification')
import verify_release as v
src=inspect.getsource(v)
i=src.find('evidence fingerprint is stale');print(src[max(0,i-900):i+60])
