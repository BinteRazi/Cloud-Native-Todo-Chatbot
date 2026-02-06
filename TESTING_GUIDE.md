# Testing Guide for Evolution of Todo Application

## Overview
This document explains how to run tests for both the frontend and backend of the Evolution of Todo application.

## Prerequisites
- Node.js and npm for frontend testing
- Python 3.8-3.12 for backend testing (Python 3.13 has compatibility issues with some libraries)
- Install dependencies for both frontend and backend

## Running Tests

### Frontend Tests
To run all frontend tests:
```bash
cd frontend
npm test
```

To run frontend tests once (without watch mode):
```bash
cd frontend
npm test -- --watchAll=false
```

To run frontend tests with coverage:
```bash
cd frontend
npm test -- --coverage
```

### Backend Tests
To run backend tests:
```bash
cd backend
py -m pytest tests/ -v
```

For a simple backend test without pytest:
```bash
cd backend
py test_api_simple.py
```

### Running All Tests from Root
From the project root directory:
```bash
# Run all tests
npm run test

# Run frontend tests
npm run test:frontend

# Run backend tests
npm run test:backend
```

## Test Structure

### Frontend Tests
- Located in: `frontend/app/page.test.tsx`
- Uses: Jest, React Testing Library
- Tests: Component rendering, functionality, and user interactions

### Backend Tests
- Located in: `backend/tests/test_api.py` and `backend/test_api_simple.py`
- Uses: pytest (or simple Python script for compatibility)
- Tests: API endpoints, health checks, CORS configuration

## Troubleshooting

### Common Issues:

1. **Python Version**: The backend works best with Python 3.8-3.12. The project now supports Python 3.11.8+ with compatible dependencies.

2. **COHERE_API_KEY Environment Variable**: The AI agent requires a COHERE_API_KEY. For testing, the system handles missing keys gracefully with mock responses.

3. **Frontend Import Issues**: If Jest has problems with module mapping, ensure `jest.config.js` has the correct `moduleNameMapper` configuration.

4. **Missing Dependencies**: Make sure to run `npm install` in frontend and install Python requirements in backend.

## Test Coverage

The test suite covers:
- Health check endpoints
- API functionality
- Component rendering
- Basic user interactions
- CORS middleware