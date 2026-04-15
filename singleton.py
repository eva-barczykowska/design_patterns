# used when we want to create only 1 instance of the class. Why?
# examples:
# 1. Database connection
# 2. Logger instance
# 3. Configuration manager
# 4. Cache manager

# in microservices, singleon lives per service, not per whole system
# it is used inside one service to share resources that should only exist in that process
# typical examples:
# 1. A logger singleton
# 2. A config/settings manager , logs env/config once and is reused everywhere in that service
# 3. A connection ppol for HTTP client pool singleton that magnges DB or external API connections for that service

# Q: So when refactoring my connection to Redis should be a singleton?
# A: Yes, a Redis connection pool should typically be a singleton in a microservice.
# This ensures all parts of your service reuse the same connection pool,
# avoiding the overhead of creating multiple pools and exhausting connections.
# Example:
# class RedisConnectionPool(Singleton):
#     def __init__(self):
#         if not hasattr(self, 'initialized'):
#             self.initialized = True
#             self.pool = redis.ConnectionPool(host='localhost', port=6379, db=0)
#
#     def get_connection(self):
#         return redis.Redis(connection_pool=self.pool)# A: Yes, a Redis connection pool should typically be a singleton in a microservice.
# This ensures all parts of your service reuse the same connection pool,
# avoiding the overhead of creating multiple pools and exhausting connections.
# Example:
# class RedisConnectionPool(Singleton):
#     def __init__(self):
#         if not hasattr(self, 'initialized'):
#             self.initialized = True
#             self.pool = redis.ConnectionPool(host='localhost', port=6379, db=0)
#
#     def get_connection(self):
#         return redis.Redis(connection_pool=self.pool)

# easy, no thread safety

class Singleton:
    _instance = None # class level variable (to store the singleton instance),_instance: Shared across all instances (class attribute, not instance attribute).

    def __new__(cls): # cls - class Singleton itself
        if cls._instance is None:  # first time? Create it
            cls._instance = super().__new__(cls) # create the actual instance/object
        return cls._instance # always return the same instance

first_singleton = Singleton()
second_singleton = Singleton()
print(first_singleton is second_singleton)  # True
print(Singleton.__mro__)  # (<class '__main__.Singleton'>, <class 'object'>)

# !!!
# These are IDENTICAL:
# cls._instance = super().__new__(cls)     # Method 1
# cls._instance = object.__new__(cls)      # Method 2 - same result
# Both create a new, uninitialized Singleton instance

# another code example of a Singleton class - thread safe version
# class Singleton:
#     __instance = None
#     _lock = threading.Lock()
#
#     def __new__(cls):
#         if cls.__instance is None:
#             with cls._lock:
#                 if cls.__instance is None:
#                     # recheck the lock
#                     cls.__instance = super().__new__(cls)
#         return cls.__instance
#
#     def __init__(self):
#         # initialize only once
#         if not hasattr(self, 'initialized'):
#             self.initialized = True
#             # put your one time initialization code here
#             print("Singleton initialized.")
#
# # how to invoke an object of a Singleton class
# # every single time you call Singleton(), you get the same instance
#
# first_singleton = Singleton() #
# second_singleton = Singleton() # it will print "Singleton initialized." only once
# print(first_singleton is second_singleton) # will print True - BOTH VARIABLES point to the same instance

