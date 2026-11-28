import pytest

from hitl_reachability_cps import (
    LinearIntervalDynamics,
    ReachabilityConfig,
    StateInterval,
    first_unsafe_step,
    propagate_reachable_set,
)


def test_reachable_interval_propagates_conservatively():
    trace = propagate_reachable_set(
        StateInterval(0.0, 0.1),
        LinearIntervalDynamics(0.1, 0.2),
        StateInterval(0.8, 2.0),
        config=ReachabilityConfig(step_duration_s=1.0, horizon_steps=5),
    )
    assert trace[0].interval == StateInterval(0.0, 0.1)
    assert trace[3].interval.lower == pytest.approx(0.3)
    assert trace[3].interval.upper == pytest.approx(0.7)
    assert not trace[3].unsafe
    assert trace[4].unsafe


def test_first_unsafe_step_returns_none_when_horizon_is_safe():
    trace = propagate_reachable_set(
        StateInterval(0.0, 0.1),
        LinearIntervalDynamics(0.01, 0.02),
        StateInterval(1.0, 2.0),
        config=ReachabilityConfig(horizon_steps=3),
    )
    assert first_unsafe_step(trace) is None


def test_interval_shift_rejects_reversed_effect_bounds():
    # A wide state interval could otherwise hide reversed shift bounds and
    # silently produce a numerically valid but semantically invalid interval.
    with pytest.raises(ValueError, match="delta_lower"):
        StateInterval(0.0, 10.0).shifted(5.0, -5.0)


@pytest.mark.parametrize("value", [True, float("nan"), float("inf"), "1.0"])
def test_state_intervals_reject_nonreal_and_nonfinite_bounds(value):
    with pytest.raises(ValueError, match="finite"):
        StateInterval(value, 1.0)


@pytest.mark.parametrize("value", [True, float("nan"), float("inf")])
def test_dynamics_reject_invalid_drifts(value):
    with pytest.raises(ValueError, match="finite"):
        LinearIntervalDynamics(value, 0.0)


def test_operator_effective_latency_must_remain_finite():
    from hitl_reachability_cps import HumanResponseModel

    with pytest.raises(ValueError, match="finite"):
        HumanResponseModel(nominal_latency_s=1e308, workload=1.0, fatigue=1.0)


def test_horizon_duration_product_must_remain_finite():
    with pytest.raises(ValueError, match="finite"):
        ReachabilityConfig(step_duration_s=1e308, horizon_steps=20)
