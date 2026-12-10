from game import config as c

# Event bus: game code adds events to the queue, functions are added as subscribers to event types.

# Added events waiting to be processed: (event_type, data)
queue = []

# Functions per event type: {event_type: [function, ...]}
subscribers = {}


def add_event(event_type, data):
    queue.append((event_type, data))


def add_subscriber(event_type, function):
    if event_type in subscribers:
        subscribers[event_type].append(function)
    else:
        subscribers[event_type] = [function]


def call_subscribers():
    # Only the events that are in the queue now. Events added while processing wait for the next call.
    current = queue.copy()
    queue.clear()
    for entry in current:
        event_type = entry[0]
        data = entry[1]
        if c.LOG_RAW_EVENTS:
            print(event_type, data)
        if event_type in subscribers:
            for subscriber in subscribers[event_type]:
                subscriber(data)
