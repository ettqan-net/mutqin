# Key Concepts — Process Domain (Ettqan summary)

Our own teaching notes, aligned with PMBOK 8 and ECO 2026. They are not PMI text.

## Planning and integration (T1)
- **Project charter:** authorizes the project and the PM. It is issued and approved by the sponsor.
- **Business documents:** business case (costs, benefits, success criteria) and benefits management plan.
- **Integrated project management plan:** subsidiary plans plus baselines (scope, schedule, cost). It is kept current. In adaptive work, planning is progressive: roadmap → release plan → iteration plan.
- **Choosing the approach:** uncertainty about requirements or technology points to adaptive; stable requirements and a high cost of change point to predictive; mixed deliverables point to hybrid.
- **Rolling-wave planning / progressive elaboration:** detail the near term and keep later work at a high level.
- **Data-informed decisions:** dashboards, trend analysis, AI-assisted analysis checked by people.

## Scope (T2)
- **Requirements:** elicit them (interviews, workshops, focus groups, observation, prototypes, personas, user stories) and analyze them. Use a traceability matrix in predictive work.
- **Scope statement → WBS → work packages.** The WBS is **deliverable-oriented**, follows the 100% rule, and is built *with the team*. The WBS dictionary describes each element.
- **Adaptive scope:** product vision → roadmap → product backlog (epics, features, user stories) → refinement.
- **User story:** "As a ⟨role⟩, I want ⟨goal⟩ so that ⟨benefit⟩". Good stories follow INVEST.
- **Acceptance criteria** (per story) vs **Definition of Done** (applies to all work items) vs **Definition of Ready**.
- **Validate scope** (the customer formally accepts deliverables) vs **quality control** (internal correctness checks, done first).
- **Scope creep** is uncontrolled change. Gold plating is adding extras nobody asked for. Both are wrong.

## Value-based delivery (T3)
- **Value:** tangible (ROI, cost savings, revenue) and intangible (satisfaction, reputation, social and environmental impact).
- **MVP / MBI / prototype / spike:** learn and deliver value early.
- **Prioritization:** MoSCoW, Kano, 100-point, cost of delay, WSJF, value vs effort.
- **The product owner prioritizes the backlog** with stakeholders, based on value and feedback. Customers route requests through the PO.
- **Benefits:** use a measurement system (KPIs), and track benefits beyond the project through the benefits management plan.
- **Demos and iteration reviews:** show working increments and gather feedback.

## Resources (T4)
- **Plan, estimate, acquire, lead, monitor and control** team, physical and virtual resources.
- **Matrix environments:** negotiate with functional or resource managers. Use resource calendars and leveling (which may extend the schedule) or smoothing (within float).
- **Skills gaps:** analyze them with the team, then train, mentor or pair.
- **Losing a resource:** first replan with the team (reassign, adjust), then negotiate.
- **Physical resources:** just-in-time, lean, and sustainability (waste and energy).

## Procurement (T5) (PMBOK 8 Appendix X4)
- **Make-or-buy analysis → procurement strategy → bid documents → source selection → contract → manage → close.**
- **Bid documents:** RFI (information), RFQ (price for a defined item), RFP (proposed solution).
- **Source selection:** weighted criteria (technical capability, cost, past performance, risk, sustainability); independent estimates.
- **Contract types:**
  - **Fixed-price (FFP / FPIF / FP-EPA):** the seller bears the cost risk; needs a well-defined scope.
  - **Cost-reimbursable (CPFF / CPIF / CPAF):** the buyer bears more risk; suits uncertain scope.
  - **Time and materials:** a hybrid of the two; suits staff augmentation or small, unclear work, with a not-to-exceed cap.
  - **Collaborative or relational (alliancing, shared risk and reward), and tiered or agile contracts:** fixed for defined parts, flexible for adaptive parts; change points or capped iterations.
- **Managing vendors:** the PM works with the vendor to recover performance before replacing it. Evaluate vendor performance and check that agreement objectives are met.
- **Claims and disputes:** negotiation first, then ADR (mediation, arbitration), then litigation as a last resort. Uphold ethics.
- **Closing contracts:** confirm deliverables were accepted, settle claims, archive records.

## Finance (T6)
- **Estimates:** analogous, parametric, bottom-up, three-point (PERT: (O + 4M + P)/6; triangular: (O + M + P)/3). Accuracy narrows from ROM (−25% to +75%) to definitive (−5% to +10%).
- **Budget = cost baseline + management reserve.** Contingency reserve (for known risks) sits inside the baseline.
- **Earned value:** PV, EV, AC, BAC.
  - CV = EV − AC; SV = EV − PV
  - CPI = EV/AC; SPI = EV/PV (above 1 is good)
  - EAC = BAC/CPI (typical) · EAC = AC + (BAC − EV) (atypical) · EAC = AC + (BAC − EV)/(CPI × SPI)
  - ETC = EAC − AC; VAC = BAC − EAC; TCPI = (BAC − EV)/(BAC − AC)
- **Project selection / value:** ROI, NPV (higher is better), IRR (higher is better), payback period (shorter is better), benefit-cost ratio (above 1). PMBOK 8 also mentions ROA and ROACE. Opportunity cost is the value of the option not chosen. Sunk cost is ignored in decisions.
- **Funding:** internal budget, contracts, grants, crowdfunding. CapEx vs OpEx constraints.
- **Overrun:** assess the impact (EVM, forecast) → change request → governance decision. Budget cut: update the plan with the stakeholders (scope, schedule, priorities).
- **Agile finance:** fixed team cost per iteration; burn rate; funding by value increments.

## Quality (T7)
- **Plan quality → manage quality (assurance: process) → control quality (inspection: product).**
- **Cost of quality:** prevention + appraisal (cost of conformance) vs internal + external failure (cost of nonconformance). Prevention costs less than inspection.
- **Tools:** cause-and-effect (fishbone), Pareto (80/20), control charts (rule of seven, control limits vs specification limits), histograms, checklists, flowcharts, scatter diagrams, design of experiments, audits.
- **Continuous improvement:** PDCA (Deming), Kaizen, Lean, Six Sigma, retrospectives.
- **Agile quality:** DoD, test-driven development, continuous integration, pairing, frequent reviews.
- **Regulatory quality and sustainability:** compliance built in from the start.

## Schedule (T8)
- **Activities, sequencing (FS, SS, FF, SF), leads and lags,** and dependencies (mandatory, discretionary, external, internal).
- **Critical path method:** the longest path; zero total float. Total float = LS − ES (or LF − EF). Free float is slack before the next activity is delayed.
- **Compression:** crashing (add resources; cost goes up; only on critical activities) vs fast tracking (overlap work; risk goes up).
- **Resource leveling** vs **smoothing.**
- **Agile:** story points, planning poker, velocity, timeboxes, release planning, burndown/burnup charts, Kanban (WIP limits, flow, lead and cycle time).
- **Milestone charts** for executives; network diagrams and PERT to analyze task relationships.
- **Baseline** the schedule, then manage variance with SPI, forecasts and corrective actions.
- **Rolling wave and benchmarks / historical data** improve estimates.

## Project status (T9)
- **Metrics:** use meaningful metrics (value delivered, defects, cycle time, EVM, completed MVP scope) and avoid vanity metrics. PMBOK 8 warns about measurement pitfalls such as the Hawthorne effect, vanity metrics, demoralization, misusing metrics and confirmation bias.
- **Artifacts:** tailored, version-controlled, accessible (one source of truth for distributed teams).
- **Status communication:** progress, causes of variance, risks and corrective actions, delivered transparently.

## Closure (T10)
- **Criteria:** acceptance criteria are met; stakeholders formally approve.
- **Transition:** confirm operations is ready (handover checklist, training, support model); involve operations early.
- **Closing activities:** final lessons learned or retrospective, close procurements, financial closure, release resources, archive, celebrate.
- **Early termination** still follows the closing process.
