# Changelog

## v0.1.1 — 2026-11-28

- Correct backward-reachability calculations when a broad uncertain action or disturbance makes the one-step robust predecessor **empty**; return `None` and propagate emptiness rather than raising an exception.
- Require discretized operator arrival **strictly before** the first unsafe step when reporting the latest viable human-review request. A simultaneous arrival is not treated as safe.
- Compute intervention slack using the rounded-up response latency and the last discrete step before first unsafe entry, matching the stated request-window semantics.
- Reject apparent recoverability after an earlier unsafe entry, even if the reachable interval later returns outside the unsafe region without a human intervention.
- Check that a provided trace's unsafe flags match the supplied unsafe set; keep existing timing consistency checks.
- Reject boolean and non-finite interval/model/action inputs and detect overflow in effective human latency or configured simulation duration.
- Add focused regression tests for uncertain predecessors, boundary-time intervention, early unsafe entry, inconsistent trace flags, and numeric input integrity.

These are improvements to a **one-dimensional abstract research model**. The project does not certify deployed CPS safety or model the behavior of actual human operators.

## v0.1.0

- Initial human-in-the-loop forward reachability, recovery-action screening, backward recoverability and human-latency analysis.
