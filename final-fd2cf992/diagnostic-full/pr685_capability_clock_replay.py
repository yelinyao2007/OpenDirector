import json
import os
from pathlib import Path
import pytest

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    if 'test_minimax_fixed_response_format_is_checked_before_acceptance[False-http]' in item.nodeid:
        from opendirector.integrations.capability_probe import CapabilityProbe, timestamp
        patch = item._request.getfixturevalue('monkeypatch')
        original = CapabilityProbe._observation
        def observation(self, document, reason):
            if document is None:
                return original(self, document, reason)
            wall_clock = self.wall_clock
            observed = timestamp(document.observed_at)
            self.wall_clock = lambda: observed - 18.168445443130622
            try:
                value = original(self, document, reason)
            finally:
                self.wall_clock = wall_clock
            with Path(os.environ['PR685_CLOCK_REPLAY_LOG']).open('a') as stream:
                stream.write(json.dumps(dict(node=item.nodeid, observed=observed, checked=value.checked,
                    reason=value.reason, retained_document=value.document is not None)) + '\n')
            return value
        patch.setattr(CapabilityProbe, '_observation', observation)
    yield
