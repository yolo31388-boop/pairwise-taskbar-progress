import pytest
import desktop.taskbar as mod

CASES = [
    ("tkb_aggregate", (1,)),
    ("tkb_minimized_update", (1,)),
    ("tkb_error_state", (1,)),
    ("tkb_weighted_merge", (1,)),
    ("tkb_background_continue", (1,)),
    ("tkb_real_state", (1,)),
    ("load_taskbar", (1,)),
    ("build_taskbar", (1,)),
    ("render_taskbar", (1,)),
    ("validate_taskbar", (1,)),
    ("metrics_taskbar", (1,)),
    ("audit_taskbar", (1,)),
    ("fallback_taskbar", (1,)),
    ("determinism_taskbar", (1,)),
    ("replay_taskbar", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
