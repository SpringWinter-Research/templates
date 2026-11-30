import os
import sys
from redis.cluster import RedisCluster
from worker import STREAM

client = RedisCluster.from_url(os.environ["REDIS_URL"], decode_responses=True)
try:
    print(client.xadd(STREAM, {"text": sys.argv[1] if len(sys.argv) > 1 else "hello"}))
finally:
    client.close()
