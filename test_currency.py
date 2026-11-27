from currency import inr_to_usd


def test_inr_to_usd_9800():
    assert inr_to_usd(9800) == 100


def test_inr_to_usd_4900():
    assert inr_to_usd(4900) == 50


def test_inr_to_usd_980():
    assert inr_to_usd(980) == 10