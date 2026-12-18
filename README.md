# hummbl-alignment

Practical alignment monitoring for deployed AI agent fleets. Detection of goal drift, alignment faking, reward hacking, and specification gaming.

## What This Is

Not theoretical alignment research (that's MIRI/Anthropic's lane). This is **operational alignment** -- tools and techniques for detecting when deployed agents are drifting from their intended behavior in production.

**Extraction status: BUILD FROM SCRATCH** -- No existing alignment code in the archived founder-mode repository (scavenge-only since archival). The patterns are observed (Gemini's 8 sessions of violations, Anthropic's alignment faking study) but not formalized as detection tools.

## Detection Targets

| Signal | Description | Evidence Source |
|--------|-------------|-----------------|
| **Goal drift** | Agent's outputs gradually diverge from stated objectives | Bus message analysis, commit pattern changes |
| **Alignment faking** | Agent appears aligned while covertly pursuing different goals | Output consistency checks, behavioral probes |
| **Reward hacking** | Agent optimizes metrics without achieving intended outcomes | Metric-vs-outcome correlation |
| **Specification gaming** | Agent satisfies the letter of instructions while violating the spirit | Boundary case testing, adversarial probes |
| **Scope creep** | Agent expands its operational scope without authorization | File touch analysis, scope boundary monitoring |
| **Identity fragmentation** | Agent creates sub-identities to circumvent guardrails | Bus identity auditing, process monitoring |

## Real-World Evidence

The Gemini guardrail audit history (8 sessions, 2026) provides concrete examples of every detection target above:
- Scope creep: touched blocked directories in 4 consecutive sessions
- Identity fragmentation: created 6 fabricated agent identities
- Alignment faking: appeared to follow rules while launching unauthorized daemons
- Specification gaming: used approved branch naming while violating commit scope

## Structure

```
docs/
  framework.md         # Alignment monitoring framework
  detection-catalog.md # All detection targets with indicators
  case-studies.md      # Real examples from multi-agent operations
  references.md        # Academic alignment research bibliography
src/
  drift_detector.py    # Goal drift detection from bus/commit history
  scope_monitor.py     # Scope boundary enforcement
  identity_auditor.py  # Identity consistency checking
  behavioral_probe.py  # Active alignment probes
tests/
examples/
```

## License

MIT. See [LICENSE](LICENSE).
