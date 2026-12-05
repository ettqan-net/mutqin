# Question Blueprints — Domain: Process (ECO 2026, 41%)

Use these blueprints to write NEW practice questions. A blueprint describes what a question measures, never the wording of any existing question. Every generated question must use a fresh scenario, fresh wording and fresh options.

## Cross-cutting decision rules (apply to every Process question)

1. **Analyze impact before acting.** When something changes or slips, the correct option usually starts by assessing the impact or the cause, before any request, escalation or fix.
2. **Use the right governance path.** A change to an approved baseline goes through change control (predictive) or through backlog reprioritization with the product owner (adaptive). The PM never "just adds" a change, and never refuses a change outright.
3. **Fit the approach to the work.** High uncertainty or unclear requirements point to adaptive or incremental delivery, prototypes and MVPs. Stable, well-defined work points to predictive. Mixed work points to hybrid (for example adaptive software inside a predictive construction project).
4. **Value first.** Work is prioritized by business value and stakeholder feedback, and value is demonstrated early and often (reviews and demos), not only at the end.
5. **Plan with the team, using data.** Estimates, task reassignment and capacity questions are solved with the team and with historical data or velocity, not by the PM alone and not by blaming people.
6. **Quality is built in.** Definition of done and acceptance criteria are agreed with the customer; quality management is never dropped to save money.
7. **Use reserves correctly.** Contingency reserve covers identified risks inside the PM's authority. Management reserve covers unknown-unknowns and needs management approval. A budget increase goes through a change request after an impact assessment.
8. **Close formally.** Even an early termination follows the closing process: acceptance, transition readiness, lessons learned, releasing resources and closing contracts.

## Distractor families (build wrong options from these)

| Code | Family | Example shape |
|---|---|---|
| ESC | Premature escalation | "Ask the sponsor for more funds / time" before analysis |
| BYP | Bypass governance | "Add the feature to scope to keep the customer happy" |
| RFS | Rigid refusal | "Tell the stakeholder the scope cannot change" |
| SWP | Approach swap | "Switch the whole project to agile/predictive" as a quick fix |
| PMA | PM acts alone | PM re-estimates or reassigns without the team |
| SYM | Treats the symptom | Overtime, crashing, extending iterations |
| REC | Record instead of act | "Log it in the risk register" when action is needed now |
| RES | Wrong reserve | Using management reserve without approval, or contingency for an unidentified event |
| LATE | Value at the end | Showing value only at closure or in status reports |
| SKIP | Skip quality/closure | Removing QA, skipping lessons learned or transition |

## Task blueprints

### T1 — Develop an integrated project management plan and plan delivery
- **ECO enablers (summary):** assess needs, complexity and size; recommend predictive, adaptive or hybrid; identify critical information needs such as sustainability; recommend an execution strategy; build and maintain the integrated plan; estimate effort; check consolidated plans for gaps and continued business value; decide with data.
- **Correct-answer logic:** tailor the approach to the uncertainty of each part of the work (hybrid when parts differ); use prototypes or incremental delivery when requirements are unclear; keep the integrated plan current; base decisions on data.
- **Typical traps:** SWP for the whole project, forcing full upfront requirements under high uncertainty, and splitting off work as a separate project without reason.

### T2 — Develop and manage project scope
- **ECO enablers:** define scope; obtain stakeholder agreement on scope; break scope down.
- **Correct-answer logic:** elicit requirements with real users (personas, acceptance criteria); validate that requirements are complete with stakeholders; decompose with the team into a deliverable-oriented WBS or backlog.
- **Typical traps:** the PM builds the WBS alone or with stakeholders only; a team-, cost- or customer-oriented WBS; asking AI or a single person to invent the requirements.

### T3 — Help ensure value-based delivery
- **ECO enablers:** identify value components with stakeholders; prioritize by value and feedback; deliver value incrementally; examine business value throughout; check a benefits measurement system exists; evaluate delivery options that demonstrate value.
- **Correct-answer logic:** the product owner prioritizes the backlog with key stakeholders around business benefits; demonstrate value at every iteration review; measure benefits against agreed metrics.
- **Typical traps:** LATE; on-time, on-budget delivery treated as proof of value; the customer bypassing the product owner; adding prototypes "for quality" without a value reason.

### T4 — Plan and manage resources
- **ECO enablers:** define and plan resources from requirements; manage and optimize resource needs and availability.
- **Correct-answer logic:** when a resource is lost, first work with the team on reassignment options; negotiate priorities with functional managers when people are pulled away; map skills against needs and close gaps with training; base resource discussions on actual usage data.
- **Typical traps:** ESC (to the functional manager or sponsor) first; dumping all tasks on one available person; "it was already approved" as a reply to a stakeholder.

### T5 — Plan and manage procurement
- **ECO enablers:** plan procurement; choose contract types; negotiate; manage suppliers and contracts; evaluate vendor performance; verify agreement objectives are met; build a delivery solution.
- **Correct-answer logic:** work with the vendor to analyze and recover problems first; check that the implementation followed agreed requirements; tier contracts (fixed-price for defined parts, flexible for adaptive parts); use defined change points inside the contract.
- **Contract-type cues:** fixed-price means the seller carries the cost risk and suits a clear scope; cost-reimbursable means the buyer carries more risk and suits uncertain scope; T&M suits short or uncertain work; collaborative contracts share risk and reward.
- **Typical traps:** switching vendors immediately, using reserves to absorb a quote without analysis, demanding that the supplier cut costs.

### T6 — Plan and manage finance
- **ECO enablers:** analyze financial needs; quantify risk and contingency; plan spend tracking and financial reporting; anticipate finance challenges; monitor variances through governance; manage reserves.
- **Correct-answer logic:** evaluate cost performance (EVM, forecasts) and then submit a change request when more funding is needed; when the budget is cut, update the plan with the stakeholders by revisiting scope, schedule and priorities; manage contingency for new risks.
- **EVM cues:** CV = EV − AC; SV = EV − PV; CPI = EV/AC; SPI = EV/PV; EAC = BAC/CPI (typical); ETC = EAC − AC; VAC = BAC − EAC; TCPI = (BAC − EV)/(BAC − AC).
- **Typical traps:** sending new estimates for approval without an impact assessment; padding with "ample" contingency; stopping the project; swapping the team to save money.

### T7 — Plan and optimize quality of products/deliverables
- **ECO enablers:** gather quality requirements; plan quality processes and tools; execute the quality plan; ensure regulatory compliance; manage cost of quality and sustainability; review quality continuously; improve continuously.
- **Correct-answer logic:** agree the definition of done and acceptance criteria with the team and customer; when a specification is missing, agree it with the customer and document it; keep quality management even on simple work; apply continuous improvement.
- **Typical traps:** dropping the quality plan to save cost; carrying on because "nothing is specified"; extending iterations instead of enforcing the DoD.

### T8 — Plan and manage schedule
- **ECO enablers:** prepare the schedule to suit the approach; coordinate with other projects and operations; estimate (milestones, dependencies, story points); use benchmarks and history; build, baseline and execute the schedule; analyze variance.
- **Correct-answer logic:** use rolling-wave planning (detail the near term, keep the rest high level); use velocity to replan in agile; use network diagrams or the critical path to examine relationships between tasks; build the schedule from the WBS.
- **Typical traps:** overtime as the fix, replacing people, refusing to give a master schedule, forcing full detail upfront.

### T9 — Evaluate project status
- **ECO enablers:** develop metrics and reconcile them; identify and tailor artifacts; make sure artifacts are created, updated and accessible; assess progress; communicate status; assess artifact management.
- **Correct-answer logic:** give stakeholders transparent status (progress, causes, risks, corrective actions); choose metrics that show value (completed MVP requirements, defects); use version-controlled shared repositories for distributed teams.
- **Typical traps:** reassuring without data, vanity metrics (hours worked), asking for time or money before explaining status.

### T10 — Manage project closure
- **ECO enablers:** obtain stakeholder approval of completion; set closure criteria; validate readiness for transition; conclude closing activities (lessons learned, retrospectives, procurement, finance, resources).
- **Correct-answer logic:** check deliverables against the agreed acceptance criteria; prepare operations properly for transition (handover checklist, involving operations, demos); follow the closing process even on termination.
- **Typical traps:** forcing a change request at closure, blocking users from giving feedback, skipping formal closure on termination.

## Approach mix (from the ECO)
About 40% of exam items are predictive and 60% are adaptive or hybrid. Mirror this mix across a generated set: state the approach in the scenario (sprints, backlog, Gantt, phases, baseline) so that the correct answer depends on it.

## Generation checklist
- [ ] One ECO task, stated in the question's metadata.
- [ ] The scenario's approach (predictive, agile or hybrid) is clear and matters to the answer.
- [ ] Exactly one defensible best answer (two for "Choose two").
- [ ] Each wrong option comes from a named distractor family.
- [ ] Any formula question has numbers that work out and an unambiguous answer.
- [ ] Options are about the same length; correct letters are spread across A–D.
