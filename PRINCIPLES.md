# Principles

Ten load-bearing opinions. The rest of this reference is the evidence for them. If you read nothing else,
read these and the one-page contract in [`THE-CONTRACT.md`](./THE-CONTRACT.md).

### 1. AI value is a lifecycle property, not a model property.

Value is created or destroyed at every stage from data to decommission. A brilliant model on top of unfit
data, a broken process, or no adoption plan produces nothing. Optimize the lifecycle, not the checkpoint.

### 2. The model is the easy part; the contract around it is the product.

Swapping the model is a config change. Deciding who may ask, what context it may use, what it may say, and
whether you can reconstruct any decision later is the actual engineering. That work does not get easier as
models improve.

### 3. An architecture is a contract between teams.

A diagram states what exists, what does not, and where responsibility lives. If your team cannot draw it on a
whiteboard, you have an opinion, not an architecture. Every band in this reference names one accountable
owner because an unowned box is a wish.

### 4. Governance is a thread, not a gate.

Governance bolted on at the end is theatre. It has to run through every stage as an operating discipline: a
register that is the single source of truth, controls with evidence, human oversight that can actually stop
the system. Mostly operational, not paperwork.

### 5. Choose the model last.

Decide the problem, fix the process, and prove the data first. The model is the final, most replaceable
choice. Teams that start by picking a model are usually solving for the demo, not the outcome.

### 6. Don't pave the cow paths.

Automating a broken process makes it fail faster and at scale. Map the current state and decide, per step,
whether to eliminate, simplify, automate, or augment, before any tool is chosen. AI amplifies the
organisation it lands in; it does not fix it.

### 7. Evidence or it didn't happen.

A control is satisfied only when you can produce the evidence: a document, a test result, a signed approval,
with a location and a date. An unmet control is an explicit risk with an owner and an expiry, not a silent
gap.

### 8. Pre-register the bar, then enforce it as code.

Set the thresholds before the run, commit them to version control, and never retrofit them. Then wire them
into CI so a change that weakens the system, including one that introduces a fairness disparity, cannot
merge. If a rule matters, enforce it the way you enforce code, not in a PDF nobody reads. This repo ships a
runnable example.

### 9. Accountability is singular and non-transferable.

One accountable name per system, per deliverable, per risk. Two means zero: shared accountability is the
absence of accountability. You can outsource the work; you can never outsource the answerability.

### 10. Adoption is the deliverable; go-live is the start.

Shipping is the beginning of the work, not the end. Budget change management up front, and measure honestly:
task-level value and real use, never licences sold or a satisfaction smile sheet. And cost the whole life,
not the build: you build once and run forever.
