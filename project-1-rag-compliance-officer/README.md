# Project 1 — AI Compliance Officer  
## Regulatory Drift Detection for Sensitive Legal Documents

---

## 🧭 Executive Summary

Large enterprises operate across multiple jurisdictions (EU, France, US…).  
Their internal legal documents — contracts, policies, codes of conduct — are written at a given point in time, while **regulation evolves continuously**.

This project demonstrates the design of a **proactive AI compliance system** able to detect *regulatory drift* and identify **which internal documents become risky, obsolete, or non-compliant** following a regulatory change — *before* issues materialize.

> ⚠️ This system does **not** provide legal advice.  
> It is a **decision-support system** designed to assist legal and compliance teams under strict governance constraints.

---

## 🚨 The Problem — Invisible Regulatory Drift

Regulatory changes rarely break systems overnight.  
Instead, they introduce **latent risk**.

Examples:
- A new EU directive modifies data-transfer conditions
- A CNIL recommendation updates interpretation guidelines
- A court decision subtly changes contractual obligations

The risk:
- Internal documents remain unchanged
- Compliance teams are unaware
- Exposure accumulates silently

> **The most dangerous compliance risk is the one you don’t know exists.**

---

## 💡 The Solution — Proactive Regulatory Drift Detection

This project implements a **surveillance-driven AI architecture** that shifts compliance from a *reactive* to a *proactive* posture.

### Core capabilities

1. **Continuous Regulatory Monitoring**  
   Official regulatory sources (courts, regulators, public bulletins) are monitored for changes.

2. **Differential Impact Analysis**  
   When a new regulation appears, the system compares it against the company’s **private legal corpus** to identify *specific passages* potentially impacted.

3. **Contextual Alerting (Human-in-the-Loop)**  
   The system generates a structured alert:
   - impacted documents
   - relevant excerpts
   - explanation of the potential conflict
   - suggested points of attention  

   👉 **Final decision always remains with a human jurist.**

---

## 🏗️ Architecture Overview

This project focuses on **architecture, governance, and risk control**, not just AI inference.

### Key architectural principles
- Private RAG over internal documents
- No public data leakage
- Strict IAM boundaries and least-privilege access
- Audit-ready logs and traceability
- Event-driven detection of regulatory changes
- Human-in-the-loop by design

### Reference AWS-based stack (illustrative)
- Amazon S3 — versioned document storage  
- AWS Bedrock — managed LLM and Knowledge Base  
- EventBridge — regulatory change triggers  
- AWS Lambda — differential impact analysis  
- CloudWatch — logging and auditability  

> The architecture is intentionally modular and can be adapted to sovereignty, cost, or regulatory constraints.

---

## 🔐 Security, Governance & Compliance

This project explicitly addresses **enterprise compliance requirements**:

- No uncontrolled agent autonomy
- No unsupervised decision-making
- No opaque reasoning paths
- No uncontrolled external data flows

All AI outputs are:
- traceable
- explainable
- reviewable
- attributable

---

## ❗ What This Project Is NOT

To avoid ambiguity:

- ❌ Not a legal advisor  
- ❌ Not a fully automated compliance engine  
- ❌ Not a chatbot answering legal questions  
- ❌ Not a replacement for human expertise  

This is an **AI-augmented compliance architecture**, not a substitute for accountability.

---

## ⚖️ Why Not Open-Source Only?

Open-source tools and agent frameworks can be powerful **components**.

However, **compliance is not a tooling problem**.

### Limitations of open-source-only approaches
- No built-in responsibility or accountability
- No compliance-grade audit trails by default
- No enforced governance model
- No clear separation of duties
- No ownership of risk

In regulated environments, the key question is not:

> *“Can this be built with open-source tools?”*

But:

> *“Who is responsible when it fails?”*

---

## 🧠 The Real Value Proposition

This project demonstrates capabilities that tools alone cannot provide:

- Architectural accountability
- Risk-aware system design
- Governance-first AI
- Audit-ready decision support
- Human authority preserved

Open-source components may be used **inside** the system —  
but the **value lies in the architecture, not the tool**.

---

## 👤 Target Audience

- Legal and Compliance departments  
- Data Protection Officers (DPOs)  
- Risk Officers  
- CTOs and Enterprise Architects  
- Regulated industries (finance, healthcare, data-sensitive sectors)

---

## 📌 Final Note

This project is intentionally **not optimized for speed or minimal cost**.

It is optimized for:
- trust
- control
- responsibility
- enterprise credibility

> **In compliance, the most expensive system is the one that fails silently.**
## Architecture Overview (Logical)

This project is an **AI Compliance Officer** focused on **Regulatory Drift**: detecting when new legal/regulatory updates silently invalidate internal documents (policies, contracts, procedures) and generating **contextual, reviewable** remediation suggestions.

### Core Principle
**Compliance is a socio-technical system**: the goal is not “an LLM that answers questions”, but a **controlled workflow** combining:
- trusted sources ingestion,
- impact analysis against enterprise documents,
- risk scoring & traceability,
- human approval (legal/compliance),
- auditable outputs.

---

## Logical Components

### 1) Regulatory Sources (Trusted Inputs)
- Official publications / regulators (e.g., government bulletins, regulator communications)
- Optional: curated internal “watchlists” (topics, jurisdictions, vendors)

**Output:** normalized regulatory updates (structured events).

---

### 2) Ingestion & Normalization Layer (Evidence First)
**Goal:** turn messy legal text into structured, comparable “change events”.
- Fetch / parse / store updates
- Extract metadata: jurisdiction, effective date, domain (privacy, labor, AML…), keywords
- Keep the **raw source** as immutable evidence

**Output:** `RegulatoryChangeEvent` objects:
- `source_url`, `date`, `jurisdiction`, `topic`, `raw_text`, `summary`, `entities`

---

### 3) Enterprise Document Base (Controlled Knowledge)
Enterprise documents (contracts, policies, SOPs) are stored and indexed with:
- document type + owner + jurisdiction + effective date
- versioning (so we can track what changed internally)
- access control boundaries (sensitive/legal content)

**Output:** a searchable document set with governance metadata.

---

### 4) Candidate Retrieval (Targeted, Not “Search Everything”)
When a new regulation update arrives, we **don’t** scan everything blindly:
- use metadata filters (jurisdiction/topic/department/vendor)
- retrieve likely impacted documents/sections

**Output:** ranked candidates + the exact sections to analyze.

---

### 5) Differential Impact Analysis (The “Brain”)
**Goal:** identify precise contradictions or obsolescence.
- compare new rule intent vs current clauses/process
- detect: prohibited patterns, missing obligations, outdated references
- produce a structured “impact report”

**Output:** `ImpactFinding` items:
- `document_id`, `section_ref`, `risk_type`, `reasoning`, `evidence_links`

---

### 6) Risk Scoring & Prioritization (Operational Value)
Not all drifts are equal. We score impact by:
- severity (legal exposure)
- scope (how many processes/vendors/users)
- time sensitivity (effective date, enforcement likelihood)
- confidence (quality of evidence + match strength)

**Output:** prioritized remediation queue for the legal/compliance team.

---

### 7) Human-in-the-Loop Review (Non-Negotiable)
Compliance cannot be fully automated.
- Every recommendation is presented with evidence + suggested rewrite
- Jurist/compliance officer approves/edits/rejects
- Decision and rationale are captured (audit trail)

**Output:** validated action items + decision logs.

---

### 8) Remediation Output (Actionable Deliverables)
The system generates:
- a concise legal note: *what changed / why it matters / where it breaks*
- a proposed clause/process update (draft)
- references to official sources and impacted internal sections

**Output:** review-ready reports and change proposals.

---

## End-to-End Flow (High Level)

1. **Monitor** official sources → new regulatory update detected  
2. **Normalize** into structured change event + keep raw evidence  
3. **Filter & retrieve** likely impacted internal docs/sections  
4. **Analyze** contradictions / missing obligations / outdated clauses  
5. **Score** and prioritize risks  
6. **Review** (human approval)  
7. **Deliver** remediation note + draft updates + audit trail  

---

## What Makes This Different From “A Simple RAG”
- **Active surveillance** (not only Q&A)
- **Impact detection** (find what became risky/obsolete)
- **Differential analysis** (not summarization)
- **Risk prioritization + traceability**
- **Human approval + auditability** (compliance-grade workflow)
# Project 1 — Regulatory Drift / LegalDoc AI

MVP v1: Local regulatory drift engine.

This tool:
- compares two document versions (.txt)
- detects line-by-line changes
- evaluates compliance risk
- generates a structured JSON report