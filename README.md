# Trade Opportunities API

## Overview
This project is a FastAPI-based service that analyzes market data and provides trade opportunities for different sectors in India.

## Features
- Sector-based analysis
- Markdown report generation
- Authentication using API key
- Rate limiting

## Endpoint
GET /analyze/{sector}

## Authentication
Header:
x-api-key: mysecret123

## Run Project
python -m uvicorn main:app --reload

## Example
/analyze/technology