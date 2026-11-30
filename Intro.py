# Asyncio is a library to write concurrent code using the async/await syntax.
# Concurrency means managing multiple tasks at same time by switching in between them when ever one has to wait.
# Asyncio is a perfect fit for IO bound.

#Example of asyncio:
#import asyncio
import asyncio

async def main():
    print('Hello ...')
    await asyncio.sleep(1)
    print('... World!')

asyncio.run(main())

#  Event Loop:
#  Everything in asyncio happens relative to the event loop. it prefers to work behind the scene, managing and coordinating
#  resources.

# In technical terms event loop contains a collection of tasks/jobs to be run. Some by us or some by asyncio. Event loop takes
# a job from the backlog of work and invokes it, once it pauses or completes it returns the control to the evenet loop again.
# Event loop will select the another job from its pool and invokes it. We can think of jobs as an queue but not in the order.
# This process continues until no jobs remain and event loop is smart enough to rest and avoid wasting CPU cycles.

# Lets manually create an event loop and keep it running so it can continiously execute asynchronous tasks until we tell it to stop.
event_loop = asyncio.new_event_loop()
event_loop.run_forever()