# Eshopbox — Backend Engineering Test

## Task
Build a rate limiter exposing a function allowRequest -> boolean, that would allow only N (given) number of requests per second. Make it threadsafe

## Implementation
**Language Used** : Python

Implemented a class RateLimiter that defines a function allowRequest. Maintaining a numpy array for storing the timestamp of requests. allowRequest, would first store the timestamp at which it was called, and use the Lock function of threading module in Python so that only one request can be evaluated at a moment, making it thread-safe. The function filters the array of timestamps to keep only the current interval (1s) requests, and if they do not exceed the limit, it allows the request.