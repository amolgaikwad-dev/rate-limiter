import redis

client = redis.Redis(
    host="localhost", 
    port=6379, 
    decode_responses=True
    )

#client.set("rate_limit:test", 1)

count = client.incr("rate_limit:test")
LIMIT = 5

if count > LIMIT:
        print("limit exeeded")
if count == 1:
    client.expire("rate_limit:test", 60)
    

print (count)

#client.expire("rate_limit:test", 60)

print(client.get("rate_limit:test"))   

print(client.ttl("rate_limit:test"))