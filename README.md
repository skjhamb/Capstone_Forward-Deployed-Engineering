# Prior Authorization Intake Workflow Agent
### Cohort 5 Forward Deployed Engineer Capstone Submission
**Author:** Ayushi  
**Track:** Prior Authorization Intake Workflow Agent  
**Program:** UHC Tech AI Transformation | CTO Office | Cohort 5 FDE Program

---

# Executive Summary

The Prior Authorization (PA) Intake Workflow Agent is an AI-assisted workflow automation solution designed to streamline the processing of prior authorization requests.

The solution reduces manual reviewer effort by:

- Detecting missing information
- Generating provider follow-up questions
- Explaining decisions and routing recommendations
- Routing requests to the appropriate review team
- Maintaining a human approval checkpoint
- Supporting enterprise-grade controls and auditability

The system uses synthetic data and follows a human-in-the-loop architecture to ensure responsible AI deployment.

---

# Business Problem

## Current State

Prior authorization intake remains a largely manual process across healthcare operations.

Reviewers manually:

1. Review prior authorization packets
2. Verify completeness
3. Identify missing documentation
4. Determine routing teams
5. Draft provider follow-ups
6. Research policy requirements
7. Document review outcomes

### Challenges

- High administrative burden
- Significant reviewer effort
- Long turnaround times
- Inconsistent review quality
- Repeated follow-up cycles
- Delayed patient access to care
- Lack of standardization

---

# Desired Future State

A reviewer should be able to:

1. Upload a prior authorization packet
2. Automatically detect missing information
3. Automatically generate provider follow-up questions
4. Receive routing recommendations
5. Receive AI-generated case rationale
6. Make the final decision

The human reviewer remains accountable for all final decisions.

---

# Solution Overview

The Prior Authorization Intake Workflow Agent combines deterministic business logic with AI-assisted decision support.

The platform performs:

- PHI protection
- Completeness validation
- Missing information detection
- Follow-up question generation
- Case summarization
- Routing recommendation
- Decision explanation
- Human approval workflow
- Audit logging

---

# Capability Matrix

| Capability | Automated |
|------------|-----------|
| PHI Detection | ✅ |
| Packet Validation | ✅ |
| Missing Information Detection | ✅ |
| Follow-Up Question Generation | ✅ |
| Routing Recommendation | ✅ |
| Decision Explanation | ✅ |
| Human Review | Required |
| Audit Logging | ✅ |
| Eligibility Integration | Future |
| Formulary Integration | Future |

---

# Architecture

```text
Provider / Reviewer
        │
        ▼
 ┌─────────────────┐
 │  Streamlit UI   │
 └────────┬────────┘
          │
          ▼
 ┌─────────────────┐
 │ FastAPI Backend │
 └────────┬────────┘
          │
          ▼
 ┌─────────────────┐
 │ Workflow Engine │
 └────────┬────────┘
          │
          ▼
 ┌─────────────────┐
 │  PHI Guard      │
 └────────┬────────┘
          │
          ▼
 ┌─────────────────┐
 │ Completeness    │
 │ Validation      │
 └────────┬────────┘
          │
          ▼
 ┌─────────────────┐
 │ Follow-Up       │
 │ Question Agent  │
 └────────┬────────┘
          │
          ▼
 ┌─────────────────┐
 │ Q&A Layer       │
 └────────┬────────┘
          │
          ▼
 ┌─────────────────┐
 │ Routing Agent   │
 └────────┬────────┘
          │
          ▼
 ┌─────────────────┐
 │ Decision Layer  │
 └────────┬────────┘
          │
          ▼
 ┌─────────────────┐
 │ Human Approval  │
 └────────┬────────┘
          │
          ▼
 ┌─────────────────┐
 │ Audit Logging   │
 └─────────────────┘
```

---

# Agent Workflow

## Agent 1: PHI Guard

### Purpose

Protect sensitive information before any AI processing.

### Responsibilities

- Detect PHI
- Tokenize identifiers
- Mask member information
- Create audit entries

### Example

Input:

```json
{
  "member_name": "John Doe",
  "member_id": "123456789"
}
```

Output:

```json
{
  "member_name": "TOKEN_member_name",
  "member_id": "TOKEN_member_id"
}
```

---

# Agent 2: Completeness Validation

### Purpose

Determine whether the packet contains all required information.

### Checks

- Diagnosis Code
- Drug Name
- Provider ID
- Clinical Notes
- Supporting Documentation

### Output

```json
{
  "status": "PEND",
  "missing_fields": [
    "diagnosis_code"
  ]
}
```

---

# Agent 3: Follow-Up Question Generation

### Purpose

Generate provider-ready requests for missing information.

### Example

Input:

```json
{
  "missing_fields": [
    "diagnosis_code"
  ]
}
```

Output:

```text
Please provide the ICD-10 diagnosis code supporting the requested therapy.
```

### Business Value

- Reduces reviewer effort
- Standardizes communications
- Accelerates packet completion

---

# Agent 4: Question & Answer Layer

### Purpose

Provide transparency and explainability.

### Provider Questions

Example:

```text
What information is missing?
```

Response:

```text
Diagnosis code is missing from the submitted packet.
```

### Reviewer Questions

Example:

```text
Why was this case routed?
```

Response:

```text
Humira requires specialty review and was routed accordingly.
```

---

# Agent 5: Routing Agent

### Purpose

Determine the appropriate review queue.

### Routing Logic

| Condition | Route |
|------------|--------|
| Specialty Drug | Specialty Team |
| Standard Drug | Standard Team |
| Escalation Required | Clinical Reviewer |

### Example

```text
Humira
```

Output:

```text
SPECIALTY_TEAM
```

---

# Agent 6: Recommendation Layer

### Purpose

Provide decision support.

### Decision Types

```text
APPROVE
DENY
PEND
ROUTE
```

### Example

```json
{
  "recommendation": "ROUTE",
  "confidence": 0.92,
  "reason": "Packet complete and requires specialty review."
}
```

---

# Human-in-the-Loop Design

The solution never executes autonomous care decisions.

Every recommendation proceeds through:

```text
AI Recommendation
        │
        ▼
Human Review
        │
        ▼
Final Decision
```

### Benefits

- Increased trust
- Better compliance
- Reduced operational risk
- Regulatory alignment

---

# Where AI Is Used

AI is intentionally applied only to language-based tasks.

### AI Components

✅ Follow-Up Question Generation

✅ Case Summarization

✅ Routing Explanation

✅ Reviewer Decision Explanation

✅ Natural Language Q&A

---

# Where AI Is NOT Used

The following are deterministic:

❌ Eligibility Verification

❌ Coverage Validation

❌ Formulary Rules

❌ PHI Detection

❌ Routing Rules

❌ Policy Enforcement

These functions remain rule-driven for enterprise reliability.

---

# Technology Stack

## Frontend

```text
Streamlit
```

## Backend

```text
FastAPI
```

## Language

```text
Python 3.x
```

## Agent Components

```text
PHI Guard Agent
Completeness Agent
Follow-Up Agent
Q&A Layer
Routing Agent
Decision Layer
Audit Layer
```

## Future LLM Providers

```text
GPT
Claude
Gemini
Ollama
OpenRouter
Enterprise Internal Models
```

The architecture remains model-agnostic.

---

# Repository Structure

```text
prior-auth-agent/

├── frontend/
│   ├── __init__.py
│   └── app.py
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── workflow.py
│   ├── llm_service.py
│   └── audit.py
│
├── agents/
│   ├── __init__.py
│   ├── phi_guard.py
│   ├── completeness.py
│   ├── followup.py
│   └── routing.py
│
├── data/
│   └── synthetic_pa_cases.csv
│
├── requirements.txt
│
└── 
