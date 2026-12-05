import json
import os
import threading
import time
from pathlib import Path

output = Path(os.environ['PR685_DIAGNOSTICS'])
node = ''
lock = threading.Lock()
stop = threading.Event()
wall = time.time
mono = time.monotonic

def emit(kind, **values):
    with lock:
        with output.open('a') as stream:
            stream.write(json.dumps(dict(kind=kind, node=node, wall=wall(), mono=mono(), **values)) + '\n')

def watch():
    previous = (wall(), mono())
    while not stop.wait(.05):
        current = (wall(), mono())
        shift = current[0] - previous[0] - (current[1] - previous[1])
        if abs(shift) > .01:
            emit('clock_shift', shift=shift)
        previous = current

def pytest_sessionstart(session):
    threading.Thread(target=watch, daemon=True).start()
    from opendirector.infrastructure.local_projects import LocalProjects
    for name in ('start_agent_session', 'renew_agent_session'):
        original = getattr(LocalProjects, name)
        def wrapped(self, *args, _original=original, _name=name, **kwargs):
            before = (wall(), mono())
            result = _original(self, *args, **kwargs)
            if 'test_background_turn_keeps_write_session' in node:
                emit('lease', method=_name, before=before, lease_seconds=self.LEASE_SECONDS, result=result)
            return result
        setattr(LocalProjects, name, wrapped)

def pytest_runtest_setup(item):
    global node
    node = item.nodeid
    emit('start')

def pytest_sessionfinish(session, exitstatus):
    stop.set()
    emit('finish', exitstatus=exitstatus)
