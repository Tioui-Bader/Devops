from fastapi import FastAPI
from redis import Redis
import os

redis_client=Redis(
    host=os.getenv('REDIS_HOST', 'localhost'),
    port=int(os.getenv('REDIS_PORT', 6379))
)
app=FastAPI (
    title='micros service for signing'
)

@app.get('/')
def index():
    return {'status':'healthy'}

@app.post('/cache')
def store_in_cache():
    redis_client.incr('event')
    return {'event':redis_client.get('event')}

@app.get('/cache')
def get_from_cache():
    return {
        'event': redis_client.get('event')
    }

#CHAQUE app doit executer dans son propre reseau 