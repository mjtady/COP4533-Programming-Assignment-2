# handles eviction of items from the cache when it reaches its capacity
# eviction policies: fifo, lru, optff
class EvictionPolicy:
    # https://www.geeksforgeeks.org/python/queue-in-python/
    def fifo(k, requests):
        cache = [] # uses a list for queue operations
        missCount = 0

        for request in requests:
            # if the request is not in the cache, it's a miss
            if request not in cache:
                missCount += 1
                if len(cache) < k:
                    cache.append(request)
                else:
                    cache.pop(0)
                    cache.append(request)
        return missCount
    
    # https://www.geeksforgeeks.org/python/python-lru-cache/
    # https://www.geeksforgeeks.org/python/stack-in-python/ 
    def lru(k, requests):
        cache = [] # uses a list for stack operations
        missCount = 0

        for request in requests:
            # similar to fifo, but it moves the accessed item to the end of the cache to mark it as most recently used
            if request not in cache:
                missCount += 1
                if len(cache) < k:
                    cache.append(request)
                else:
                    cache.pop(0)
                    cache.append(request)
            else:
                # move the accessed item to the end of the cache
                cache.remove(request)
                cache.append(request)
        return missCount

    def optff(k, requests):
        cache = [] 
        missCount = 0

        for i in range(len(requests)):
            # iterate through the requests and check if the current request is in the cache
            request = requests[i]
            # if not in cache, it's a miss and we need to add it to the cache
            if request not in cache:
                missCount += 1
                if len(cache) < k:
                    cache.append(request)
                else:
                    futureReq = requests[i+1:]
                    evictCandidate = None
                    maxDist = -1

                    # if the item is in the cache but not in the future requests, it is the best candidate for eviction
                    for item in cache:
                        if item not in futureReq:
                            evictCandidate = item
                            break
                        # if the item is in the future requests, this calculates the distance to its next occurrence
                        else:
                            distance = futureReq.index(item)
                            if distance > maxDist:
                                maxDist = distance
                                evictCandidate = item
                    
                    cache.remove(evictCandidate)
                    cache.append(request)
            else:
                pass
        return missCount