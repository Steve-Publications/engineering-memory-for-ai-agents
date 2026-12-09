# Chapter 14 | Caching, Batching and Throughput | python | source.md line 3548
# Instead of N individual inserts:
for memory in memories:
    db.insert(memory)  # N round-trips

# Batch insert:
db.executemany("INSERT INTO memories VALUES (...)", memories)  # 1 round-trip
