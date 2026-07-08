# Customer Support Swarm Example

This is an example implementation of a multi-agent customer support system using custom agents and workflows. 

## Overview

The system consists of three specialized agents:
- **Triage Agent**: Routes user queries to appropriate specialists.
- **Refund Agent**: Handles billing, returns, and payment queries.
- **Technical Support Agent**: Troubleshooting software, crashes, and error messages.

These agents can dynamically transfer control to each other using handoff tools, allowing for a seamless support experience.

## Quickstart

Run the main application:
```bash
python ../../run_customer_support.py
```
