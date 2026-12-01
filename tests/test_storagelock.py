import pytest
import web.storagelock as mod

CASES = [
    ("stl_partition_merge", (1,)),
    ("stl_broadcast_loop", (1,)),
    ("stl_lock_token", (1,)),
    ("stl_lease_expire", (1,)),
    ("stl_quota_fallback", (1,)),
    ("stl_version_vector", (1,)),
    ("load_storagelock", (1,)),
    ("build_storagelock", (1,)),
    ("render_storagelock", (1,)),
    ("validate_storagelock", (1,)),
    ("metrics_storagelock", (1,)),
    ("audit_storagelock", (1,)),
    ("fallback_storagelock", (1,)),
    ("determinism_storagelock", (1,)),
    ("replay_storagelock", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
