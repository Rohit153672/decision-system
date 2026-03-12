# Workflow Decision Platform

A Configurable Workflow Decision Platform built using FastAPI and a State Machine Architecture.

This system processes incoming requests, evaluates configurable rules, executes workflow stages, maintains state, records audit trails, and handles failures and retries.

Designed for real-world business workflows under changing requirements.

Features

Configurable workflows via JSON

State Machine workflow engine

Rule-based decision engine

Idempotent request handling

Audit logging for decisions

Workflow state history tracking

External dependency simulation

Retry mechanism for failures

REST API interface

Automatic API documentation (Swagger)

Architecture Overview

System components:

Client Request
      │
      ▼
FastAPI API Layer
      │
      ▼
Validation Layer (Pydantic)
      │
      ▼
State Machine Workflow Engine
      │
      ▼
Rule Engine
      │
      ▼
External Dependency (Fraud Check)
      │
      ▼
Database (SQLite)
      │
      ▼
Audit Logs + State History
Project Structure
workflow_state_machine/

main.py

api/
   routes.py

engine/
   state_machine.py
   rule_engine.py

models/
   database.py
   models.py
   schemas.py

services/
   external_service.py
   retry_handler.py
   idempotency_service.py

config/
   workflows.json

tests/
   test_workflow.py
