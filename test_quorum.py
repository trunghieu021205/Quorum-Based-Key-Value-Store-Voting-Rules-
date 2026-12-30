from quorum import QuorumConfig, validate


def test_gifford_overlap_and_write_majority_rules():
    assert QuorumConfig(5, 3, 3).valid()
    assert QuorumConfig(5, 2, 4).valid()
    assert not QuorumConfig(5, 2, 2).valid()
    assert not QuorumConfig(5, 4, 2).valid()


def test_read_write_availability_under_crashes():
    config = QuorumConfig(5, 2, 4, crashes=1)
    assert config.valid()
    assert config.readable()
    assert config.writable()
    assert not QuorumConfig(5, 3, 3, crashes=3).readable()
    assert not QuorumConfig(5, 3, 3, crashes=3).writable()


def test_invalid_config_and_crash_count():
    assert not QuorumConfig(0, 1, 1).valid()
    assert not QuorumConfig(5, 1, 5, crashes=6).readable()
    is_valid, availability = validate(5, 2, 4, crashes=1)
    assert is_valid and availability == {"read_available": True, "write_available": True}
