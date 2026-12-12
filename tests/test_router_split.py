from core.router import smart_router


def test_smart_router_domains():
    res_code = smart_router.route("Buatkan fungsi binary search dalam Python.")
    assert res_code["domain"] in {"code", "math", "paper", "general"}
    assert 0.0 <= res_code["confidence"] <= 100.0