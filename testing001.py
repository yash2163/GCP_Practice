# from tools import upload_user_document, query_user_vault

# # 1. Ingest from local path
# print(upload_user_document("user_A", "test.txt"))

# # 2. Query as User A
# # (upload_file is usually faster than import_files, but give it 30s)
# import time
# time.sleep(30)

# print("\nQuerying as User A:")
# print(query_user_vault("user_A", "What is in the test file?"))



from tools import upload_user_document, query_user_vault
import time

# 1. Upload both
upload_user_document("user_A", "secret_a.txt")
upload_user_document("user_B", "secret_b.txt")

print("Waiting for indexing (45s)...")
time.sleep(45)

# 2. Cross-check isolation
print("Testing User A query:")
print(query_user_vault("user_A", "What is my password?")) # Should say APPLE

print("\nTesting User B query:")
print(query_user_vault("user_B", "What is my password?")) # Should say BANANA