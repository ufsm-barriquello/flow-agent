from flow_engine.bridge import ExtensionBridge


def test_cost_routing_prefers_freemium_over_larger_tier0_balance():
    bridge = ExtensionBridge()
    bridge._clients = {"secondary": object(), "primary": object()}
    bridge._tokens = {"secondary": "token-2", "primary": "token-1"}
    bridge._states = {"secondary": "idle", "primary": "idle"}
    bridge._tiers = {"secondary": "G1_FREEMIUM", "primary": "G1_TIER0"}
    bridge._credits = {"secondary": 50, "primary": 93}

    assert bridge._select_client_for_cost(15) == "secondary"


def test_tier0_is_not_classified_as_freemium():
    bridge = ExtensionBridge()
    bridge._tiers = {"primary": "G1_TIER0"}

    assert bridge._is_free("primary") is False
