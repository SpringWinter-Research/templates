"""At-least-once stream worker. No public port. Only idempotent jobs belong here."""
import os
import signal
import socket
import sys
import time
from redis.cluster import RedisCluster
from redis.exceptions import ResponseError, RedisError

STREAM = "{template-jobs}:stream"
GROUP = "template-workers"


def process_message(client, message_id, fields):
    # The deterministic key makes replay of this sample operation harmless.
    result = fields.get("text", "").upper()
    client.set(f"{{template-jobs}}:result:{message_id}", result, ex=86400)
    client.xack(STREAM, GROUP, message_id)


def main():
    client = RedisCluster.from_url(os.environ["REDIS_URL"], decode_responses=True, socket_timeout=10, socket_connect_timeout=5)
    if "--healthcheck" in sys.argv:
        client.ping()
        return
    try:
        client.xgroup_create(STREAM, GROUP, id="0", mkstream=True)
    except ResponseError as error:
        if "BUSYGROUP" not in str(error):
            raise
    consumer = socket.gethostname()
    running = True
    def stop(*_):
        nonlocal running
        running = False
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    claim_cursor = "0-0"
    while running:
        try:
            # Recover messages left unacknowledged by stopped consumers first.
            claim_cursor, claimed, *_ = client.xautoclaim(STREAM, GROUP, consumer, 60000, claim_cursor, count=10)
            for message_id, fields in claimed:
                process_message(client, message_id, fields)
            for _, messages in client.xreadgroup(GROUP, consumer, {STREAM: ">"}, count=10, block=5000):
                for message_id, fields in messages:
                    process_message(client, message_id, fields)
        except RedisError:
            print("Cache operation failed; retrying without acknowledging unfinished work.", file=sys.stderr)
            time.sleep(2)
    client.close()


if __name__ == "__main__":
    main()
