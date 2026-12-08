# Idle Window: conditional sleep decisions between embeddings

A conservative prewake rule certifies 2,398 of 9,216 authored idle intervals, with zero false energy or timing certificates in 38,368 parameter-corner checks. This confirms the implementation of the stated inequality on a finite cohort. It does not establish that hypothetical transition bounds cover a physical chip.

The study connects to HyVox (Addy, Calle Ortiz, Shenoy and Nguyen, arXiv:2611.03735v1). Its extension examines idle periods outside the source's execution-period energy definition. The source already acknowledges higher neuromorphic idle power. No source bug, new scheduler, accuracy improvement or hardware reproduction is claimed.

## Actual cohort and controls

48 authored eight-gap traces × four wake-energy profiles × three wake-duration profiles × two hardware profiles = 1,152 contexts. Each context has resident, nominal offline oracle, conservative prewake, online one-second timeout, and online break-even timeout schedules. Every policy processes the same nine buffered jobs; only eight intervening idle gaps are scored. Physical capture, buffer, shutdown and restoration costs are unmeasured. Wake energy includes the entire wake interval and shutdown is assumed free.

| Finite count | HyVox profile | BC-ResNet-1 profile |
|---|---:|---:|
| Contexts | 576 | 576 |
| Idle intervals | 4,608 | 4,608 |
| Certified-off intervals | 2,038 | 360 |
| Associated parameter-corner checks | 32,608 | 5,760 |
| False certificates | 0 | 0 |
| Contexts improving over resident | 447 | 144 |
| Contexts tying resident | 129 | 432 |
| Contexts matching nominal offline oracle | 415 | 501 |
| Contexts trailing nominal offline oracle | 161 | 75 |
| Nominal oracle contexts with an infeasible timing corner | 50 | 0 |

The certificate abstains on 6,818 intervals. It matches the nominal oracle in 916 contexts and trails it in 236. This is a practical negative result for conservative utility: safety does not recover all midpoint savings. The one-second online timer consumes less nominal idle energy than the certificate in 12 contexts, ties in 233, and consumes more in 907. The break-even timer is lower in zero, ties in 526, and is higher in 626. These are not fully matched delay comparisons: online policies permit up to 0.5 seconds added delay, while offline choices require no added delay and know each future gap. The oracle is a lower bound only within the zero-added-delay warm/cold feasible choices, not across differently constrained online policies.

## Useful saved cases

- Case 1: a short gap with a sufficiently cheap, fast hypothetical wake; the conservative rule permits sleep.
- Case 28: conservative abstention misses a nominal oracle benefit. Inspect the source precision and wake bounds before interpreting the loss.
- Case 39: a midpoint wake fits a two-second gap, but its three-second upper bound does not. The robust rule stays warm while the midpoint oracle risks infeasible timing corners.
- Case 43: a one-second online timer costs more than remaining resident under this profile. Timers can pay both a warm waiting period and a wake cost.

These witnesses were selected after scoring to explain the fixed results. They were not prospective evaluation endpoints.

## Supplemental periodic accounting

Using Table 1b's rounded idle power and dynamic energy, a resident inference period D costs E_dynamic + P_idle × D, assuming the execution fits inside D. At three seconds, HyVox is 8.53 mJ and BC-ResNet-1 is 22.16 mJ. At twelve seconds, the values are 29.23 and 22.61 mJ. The crossover from these displayed numbers is 9.057777… seconds. This arithmetic was already explored before the evaluation seal; it is not an unseen-test finding. It does not establish recognition accuracy for changed window cadence, nor battery life or actual sparse device energy. All five source rows and eight fixed periods are retained; MLP-d128 is infeasible at a three-second period because its reported execution exceeds three seconds.

## Verification and failure history

The root commit e7be28b freezes protocol, reading ledger and input hashes before implementation/scoring. The producer uses exact rational arithmetic. An independently written checker imports no producer helpers and reconstructs all 46,080 method-interval records and 737,280 corner computations. Eight analytic fixtures exhaust 256 schedules each; another eight saved cases independently exhaust the schedule space. Eight deliberate semantic output corruptions are rejected. Ten invalid-input classes are rejected. The initial input generator's uniqueness assertion failed before any seal or scoring because one alternating trace duplicated a constant trace; the generator was corrected prospectively. The first completed producer, checker and preflight runs passed. Two clean local replays match all 1,156 deterministic scientific files byte for byte.

A standalone SVG build first failed because an optional parsing module was absent; standard-library extraction replaced it, without changing scientific results. That failure is private engineering history, not a failed study outcome.

Two fresh GitHub Linux runs at release 6d25275f3f61d48faf324965f9fc210a48c7f2ec (workflow 48119062993) match all 1,156 original scientific files and pass independent checks. Actual desktop/phone QA is documented in QUALITY.md. The first hosted scan had two connection resets; its failed evidence is retained and the same-release serial retries are recorded separately. Final deployment artifact equality and fresh hosted interactions are separate publication requirements, tracked with the release proof. No email, Gmail draft, form or other contact was sent. The lab's advertised PhD/postdoctoral pre-application package does not establish an available terminal MS route.
