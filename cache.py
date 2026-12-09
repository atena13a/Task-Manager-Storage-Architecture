import redis
import json

cache = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)


def save_cache(key, data):
    cache.setex(
        key,
        300,
        json.dumps(data)
    )


def get_cache(key):
    data = cache.get(key)

    if data:
        return json.loads(data)

    return None


def delete_cache(key):
    cache.delete(key)
