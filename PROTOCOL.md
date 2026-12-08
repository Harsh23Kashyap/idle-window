# Idle Window: prospective bounded study

## Question and scope

Can a conservative power-down rule certify lower idle-interval energy than staying resident, while meeting a known next-request time, using rounded HyVox measurements and explicit hypothetical transition bounds? This is an energy accounting and scheduling sensitivity study. It neither reproduces speaker recognition nor proposes a new power-management algorithm. The substantive extension is a source-connected failure and abstention analysis under joint wake-energy, wake-delay and printed-precision uncertainty, with a clairvoyant strong control.

We considered a chip-simulator audit and fixed-point prototype scoring. The source already addresses chip constraints; no trained configuration or host fixed-point scale was verified. Idle accounting is locally tractable without pretending to execute the source model. Development reasoning already included the periodic formula E_dynamic + P_idle × period and an approximate nine-second HyVox/BC-ResNet crossover. Those derivations are known before freezing; they are not an unseen evaluation discovery.

## Frozen population and endpoint

Exactly 48 authored traces, eight positive idle gaps each, cross four wake-energy intervals, three wake-duration intervals and two hardware profiles: 1,152 contexts and 9,216 interval decisions. Eight constant traces, eight alternating traces, sixteen burst traces and sixteen SHA-256-derived traces are generated deterministically. Inputs are frozen before any scoring. No natural workload, participant, biometric data, stochastic seed tuning or inference is used. All contexts are retained, including ties, abstentions and losses. No statistical confidence interval or population inference is appropriate for this finite authored census.

Primary safety endpoint: count of certified-off decisions for which any of 16 parameter-box corners has either greater idle energy than staying warm or a wake interval longer than the available gap. Criterion: zero false certificates. Utility endpoints: certified-off count, energy saved relative to resident at nominal parameters, and energy regret relative to a nominal offline oracle. Report denominators by hardware and transition profile. A large abstention rate or missed benefit is a negative utility result, even if safety passes.

## Energy boundary and assumptions

Each gap starts immediately after a completed embedding and ends when the next requested embedding is ready to begin. Its duration is externally specified and known to the offline rules. Both tasks are already buffered; microphone/AFE capture, buffering, energy prediction, shutdown, clock/configuration restore feasibility, and actual sleep circuitry are outside this model. A physical system must measure them before using a policy. The two hardware profiles are evaluated separately. Their model accuracy and input representations differ; energy alone does not make them interchangeable.

A resident interval of duration g seconds costs P_idle × g mJ. An offline cold interval costs P_off × (g − w) + W when g ≥ w, with wake finishing exactly at the request. W includes all energy during wake and is independent of the hypothetical wake duration w. Shutdown energy is assumed zero; off leakage lies in [0, 0.01] mW. These assumptions are conditional, not source measurements. No terminal idle tail, initial startup, inference energy or dynamic power is charged to the idle-only endpoint. Every policy processes the same nine jobs per trace. Source execution energy may be displayed separately; it must never be mislabeled idle savings.

Rounded idle powers have conservative half-last-digit intervals: HyVox 2.30 ± 0.005 mW, BC-ResNet-1 0.05 ± 0.005 mW. These intervals encode printed precision, not hardware confidence bounds. Hypothetical wake-energy and wake-time ranges are in inputs/cohort.json. All arithmetic uses exact rational decimal inputs. Power bounds are shared across a context, not independently resampled per gap.

## Registered methods

1. Resident: keep the model loaded through each gap.
2. Nominal offline oracle: at midpoint parameters, enumerate warm and cold costs per gap, allowing cold only when midpoint wake time fits; ties choose warm. It knows every gap, like the proposed rule. This is a lower bound at those parameters, not an implementable online competitor.
3. Certified prewake: cold only if g ≥ maximum wake duration and maximum cold cost W_hi + P_off_hi × (g − w_lo) is strictly below minimum resident cost P_idle_lo × g. Otherwise stay warm. This is conservative box certification, not a new optimal scheduler. Its worst cold expression may overbound correlated physical parameters; no physical correlation is known.
4. Online one-second timeout: with no future-gap knowledge, sleep after one second if the request has not arrived. Wake on request, adding w delay. It is disabled for an entire transition profile if its upper wake duration exceeds a 0.5-second extra-delay budget. Equal-to-timeout requests stay warm.
5. Online break-even timeout: use W_mid/(P_idle_mid − P_off_mid), the standard break-even duration, with the same latency guard. If sleeping, pay P_idle × timeout + P_off × (g − timeout) + W. This policy lacks lookahead; do not attribute the oracle's advantage to a new algorithm.

For each fixed saved schedule, retain all 16 corner costs. Timeout corner delay is w only when sleep occurs; warm delay is zero. Midpoint energy, maximum corner cost, wake count, and extra delay are saved. Compare the certificate to the equally informed oracle and resident. Timer controls are additional operational references. The offline rule's prior knowledge is a material limitation.

## Independent checking and stopping

Implement producer and separately written checker without importing producer helpers. Independently reconstruct the cohort, schedule decisions, exact rational costs and all corner checks. Exhaust all 256 binary schedules on eight analytic trace/profile pairs to verify the oracle lower bound, including infeasible wakes and equality boundaries. Validate eight deliberate output corruptions and at least eight invalid input classes; retain first failures. Run two clean local replays and compare all deterministic scientific files. Fresh Linux execution, website testing and publication are later requirements and must remain marked pending until observed.

Budget: one fixed census, no parameter fitting, no revised evaluation cohort after inspection. Stop after producer, independent checks and two deterministic replays; fix implementation errors with failures preserved and explain any protocol deviation. Any scientific hypothesis change requires a prospective amendment. Supplemental periodic accounting uses all five Table 1b rows and eight fixed periods [3,6,9,10,12,20,30,60] seconds. Mark execution exceeding the period as infeasible; no sparse-period recognition-accuracy claim is made.
