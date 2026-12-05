import json, os, threading, time
from pathlib import Path

node = ''
lock = threading.Lock()
output = Path(os.environ['PR685_DIAGNOSTICS'])
stop = threading.Event()
wall, mono = time.time, time.monotonic

def emit(kind, **values):
    with lock:
        with output.open('a') as f:
            f.write(json.dumps({'kind':kind,'node':node,'wall':wall(),'mono':mono(),'clock_realtime':time.clock_gettime(time.CLOCK_REALTIME),**values})+'\n')

def watch():
    previous = (wall(), mono())
    while not stop.wait(.02):
        current = (wall(), mono())
        shift = current[0]-previous[0]-(current[1]-previous[1])
        if abs(shift) > .01:
            emit('clock_shift', shift=shift)
        previous = current

def pytest_sessionstart(session):
    threading.Thread(target=watch, daemon=True).start()
    from opendirector.infrastructure.local_projects import LocalProjects
    for name in ('start_agent_session','renew_agent_session'):
        original = getattr(LocalProjects,name)
        def wrapped(self,*args,_original=original,_name=name,**kwargs):
            result = _original(self,*args,**kwargs)
            if 'test_timeline_edit_finishes' in node:
                emit('lease',method=_name,lease_seconds=self.LEASE_SECONDS,result=result)
            return result
        setattr(LocalProjects,name,wrapped)
    from opendirector.integrations.capability_probe import CapabilityProbe
    original = CapabilityProbe._observation
    def observe(self,document,reason):
        value = original(self,document,reason)
        if 'test_accepted_generation_keeps_original' in node:
            emit('observation',reason=value.reason,checked=value.checked,received=value.received,valid_until=value.valid_until,document=document.model_dump(mode='json') if document else None)
        return value
    CapabilityProbe._observation = observe

def pytest_runtest_setup(item):
    global node
    node=item.nodeid
    emit('start')

def pytest_sessionfinish(session,exitstatus):
    stop.set()
    emit('finish',exitstatus=exitstatus)
