import time
import pytest

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    patch = item._request.getfixturevalue('monkeypatch')
    if 'test_timeline_edit_finishes_in_its_original_conversation' in item.nodeid:
        from opendirector.infrastructure.local_projects import LocalProjects
        real = time.time
        offset = [18.2]
        original = LocalProjects.renew_agent_session
        patch.setattr(time, 'time', lambda: real() + offset[0])
        def renew(self, session):
            offset[0] = 0
            return original(self, session)
        patch.setattr(LocalProjects, 'renew_agent_session', renew)
    elif 'download-paused' in item.nodeid:
        module = item.module
        original = module.deny_new_work
        def deny(availability, config, declaration, mode):
            real = availability.probe.wall_clock
            availability.probe.wall_clock = lambda: real() + 18.2
            return original(availability, config, declaration, mode)
        patch.setattr(module, 'deny_new_work', deny)
    yield
