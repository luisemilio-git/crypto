from Crypto.Util.number import *

hex_key1 = "a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313"
hex_key2_key1 = "37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e"
hex_key2_key3 = "c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1"
hex_flag_key1_key3_key2 = "04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf"

key1 = bytes_to_long(bytes.fromhex(hex_key1))
key2_key1 = bytes_to_long(bytes.fromhex(hex_key2_key1))
key2_key3 = bytes_to_long(bytes.fromhex(hex_key2_key3))
flag_key1_key3_key2 = bytes_to_long(bytes.fromhex(hex_flag_key1_key3_key2))

key2 = key1 ^ key2_key1
key3 = key2 ^ key2_key3
flag = key1 ^ key2 ^ key3 ^ flag_key1_key3_key2
flag = long_to_bytes(flag)

print(f"key1: {key1}")
print(f"key2: {key2}")
print(f"key3: {key3}")
print(f"flag: {flag}")
