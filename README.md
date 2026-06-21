# The AI Delivery Contract

An industry-neutral reference for taking an AI solution from data to compliant production and ongoing management.

**▶ Interactive overview: https://shipbehaves.github.io/ai-delivery-contract/** — explore the lifecycle and
watch a fairness check block a biased change, no code required.

**The thesis:** AI value is a lifecycle property, not a model property. It is created or destroyed at every
stage from data to decommission, and governance is the thread that runs through all of it, not a gate at the
end. The model is the easy, replaceable part. The contract around it is the product.

## What "contract" means

An architecture diagram is a contract between teams about what exists, what does not, and where
responsibility lives. If your team cannot draw it on a whiteboard, you have an opinion, not an architecture.
This reference draws that contract for the whole delivery lifecycle, as four bands with a governance spine
running across all of them:

```
GOVERNANCE & TRUSTWORTHY-AI SPINE   (register . evidence-or-it-didn't-happen . jurisdiction slot . human oversight)
=================================================================================================
  DISCOVER & SCOPE  ->  DECIDE & SPECIFY  ->  BUILD  ->  RUN & SUSTAIN
  (opportunity,          (prioritise,          (deliver,    (the runtime system, deploy,
   process, data          business case,        eval gate,   observe, enable, decommission)
   suitability)           requirements/PRD)     risk)
```

Each band names what must exist, the gate that lets work pass to the next band, and the single accountable
owner. The full contract, the C4 diagram, and the failure-mode catalogue are in
[`THE-CONTRACT.md`](./THE-CONTRACT.md).

## How to read this (layered)

- **Prefer prose?** Read the essay: [`ARTICLE.md`](./ARTICLE.md). It is the whole argument in one narrative.
- **Skimmer (decision-maker):** read the thesis above, [`PRINCIPLES.md`](./PRINCIPLES.md), and the one-page
  contract diagram in [`THE-CONTRACT.md`](./THE-CONTRACT.md).
- **Practitioner:** add the per-band depth in [`docs/bands/`](./docs/bands/), the
  [`templates/`](./templates/) you can lift, and the two worked [`case-studies/`](./case-studies/).
- **Builder:** run the governance-as-code gate below.

## The runnable proof: governance as code

Most governance is a PDF nobody enforces. This repo ships a small, dependency-free gate that enforces
governance the way code is enforced: a golden dataset scored against pre-registered thresholds (including a
**fairness** threshold), wired into CI so a change that weakens the system cannot merge.

```bash
make test    # CPU unit tests, no network or model
make gate    # score the golden set vs pre-registered thresholds; exits non-zero if any bar is missed
```

See [`docs/bands/build.md`](./docs/bands/build.md) for how to make the gate go red on purpose and watch the
merge get blocked.

## Relationship to the regulated runtime reference

The **Run & Sustain** band contains the runtime system: the request path of a single model call. A deep,
regulated worked-example of exactly that band is published separately as
[`regulated-llm-architecture`](https://github.com/shipbehaves/regulated-llm-architecture). This reference is
the industry-neutral umbrella; that one is one sector's runtime instantiation.

## What this is not

Not a platform, not a product, not anyone's internal system. It is a reference design plus a minimal runnable
gate, built on public frameworks (named in [`FRAMEWORKS.md`](./FRAMEWORKS.md)) and synthesised into one
opinionated contract. The contribution is the conjunction: the whole lifecycle held in one voice, with
governance as the through-line and one idea (governance as code) made concrete enough to run.

## License

MIT. See [`LICENSE`](./LICENSE).
