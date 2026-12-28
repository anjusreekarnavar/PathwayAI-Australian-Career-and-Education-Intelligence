# PathwayAI — System Architecture

## 1. Architecture Overview

PathwayAI follows a modular monolithic architecture, allowing individual components to be developed, tested and maintained independently.

## 2. Input Layer

- Student CVs
- Academic qualifications
- Professional experience
- Career preferences
- Education budget
- Location preferences
- User-provided visa circumstances

## 3. Data Ingestion Layer

Responsible for collecting, extracting, validating and normalising information from permitted sources.

### Planned Data Sources

- Jobs and Skills Australia
- SEEK and LinkedIn job advertisements, subject to permitted access
- CRICOS
- Training.gov.au
- QILT
- Australian university websites
- Department of Home Affairs
- Professional accreditation bodies

## 4. Data Storage Layer

### PostgreSQL

Stores structured information such as:

- Student profiles
- Occupations
- Skills
- Job advertisements
- Education providers
- Courses
- Course requirements

### ChromaDB

Stores vector embeddings and associated metadata for semantic retrieval of unstructured information.

## 5. Intelligence Layer

- Structured profile extraction
- Dense and sparse retrieval
- Hybrid retrieval
- Cross-encoder reranking
- Query rewriting and decomposition
- Career matching
- Skill-gap analysis
- Course ranking
- Eligibility constraint checking

## 6. Agentic Workflow

LangGraph coordinates profile analysis, career research, course discovery, regulatory information retrieval, recommendation generation and evidence verification.

## 7. Application Layer

- FastAPI backend
- Streamlit frontend
- Personalised recommendation reports

## 8. Evaluation

- Profile extraction accuracy
- Skill extraction accuracy
- Retrieval precision and recall
- Recommendation relevance
- Citation accuracy
- Generation faithfulness
- Constraint compliance
- Response latency

## 9. Security and Privacy

- Use synthetic student profiles during development.
- Exclude private student information from version control.
- Store credentials using environment variables.
- Validate uploaded documents.
- Support personal data deletion.
- Treat retrieved documents as untrusted content.

## 10. Deployment

The initial implementation runs locally using Docker Compose. Cloud deployment may be considered in future versions.
