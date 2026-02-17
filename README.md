# Claim Processing Pipeline – LangGraph + FastAPI

## Overview

This project implements a Claim Processing Pipeline using FastAPI and LangGraph to demonstrate document segregation and multi-agent data extraction from insurance claim PDFs.

The system processes a single PDF containing multiple document types (ID proofs, discharge summaries, bills, etc.), classifies pages using an AI-style Segregator Agent, routes relevant pages to dedicated extraction agents, and aggregates the extracted data into a unified JSON response.

The primary focus of this implementation is agent orchestration, routing logic, and backend system design.

---

## Architecture Overview

The system follows a multi-agent workflow orchestrated using LangGraph:

START  
↓  
Segregator Agent (AI-style classification)  
↓  
ID Agent / Discharge Summary Agent / Itemized Bill Agent  
↓  
Aggregator  
↓  
END  

---

## LangGraph Workflow Design

### Shared State
A shared state object flows through all agents and contains:
- claim_id
- extracted PDF pages
- classified pages
- extracted data from each agent
- final aggregated output

### Nodes

#### 1. Segregator Agent (AI-powered – mocked)
- Input: Page-wise extracted text from the PDF
- Classifies pages into:
  - claim_forms  
  - cheque_or_bank_details  
  - identity_document  
  - itemized_bill  
  - discharge_summary  
  - prescription  
  - investigation_report  
  - cash_receipt  
  - other
- Routes relevant pages to extraction agents
- Implemented using rule-based logic to simulate LLM behavior

#### 2. Extraction Agents

Each agent processes only the pages assigned by the Segregator Agent.

**ID Agent**
- Extracts patient name, DOB, ID numbers, and policy details

**Discharge Summary Agent**
- Extracts diagnosis, admission date, discharge date, and physician details

**Itemized Bill Agent**
- Extracts bill items and costs
- Calculates total amount programmatically

#### 3. Aggregator Node
- Combines outputs from all extraction agents
- Produces the final structured JSON response

---

## API Specification

### Endpoint
POST /api/process

### Input
- claim_id (string)
- file (PDF)

### Output
JSON containing aggregated extracted data

---

## Tech Stack

- Python
- FastAPI
- LangGraph
- PyPDF2

---

## Assumptions & Notes

- LLM responses are mocked to focus on LangGraph orchestration and system design.
- The Segregator Agent is conceptually AI-powered.
- Mocked logic can be replaced with real LLMs (OpenAI/Gemini) in production.
- Medical extraction accuracy is not the focus of this assignment.

---

## How to Run Locally

pip install fastapi uvicorn langgraph PyPDF2  
uvicorn main:app --reload  

Swagger UI:
http://127.0.0.1:8000/docs

---

## Future Improvements

- Replace mocked classification with real LLMs
- Add OCR for scanned PDFs
- Improve extraction accuracy
- Persist results to a database

---

## Conclusion

This project demonstrates an agentic backend architecture for claim document processing using LangGraph. The design focuses on workflow orchestration, agent isolation, and scalability.
