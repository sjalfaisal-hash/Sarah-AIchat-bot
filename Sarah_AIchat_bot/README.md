# Sarah AIchat bot
### AI-Powered Beneficiary Experience Assistant
### Saudi Food and Drug Authority (SFDA)

**Developed by:** Sarah Al-Faisal  
**Project Type:** AI Chatbot – Proof of Concept  
**Program:** SDAIA Academy – LLM Application Engineering

---

## 1. Project Overview

Sarah AIchat bot is an AI-powered virtual assistant designed to enhance the beneficiary experience by providing investors and consumers with accessible, reliable, and context-aware information related to food, drugs, and medical devices.

The project demonstrates how AI application engineering and information retrieval techniques can support digital transformation, improve service accessibility, empower investors, and enhance beneficiary satisfaction.

## 2. Live Demo
(https://sarah-aichat-bot-bwbhkcusemfm5jleejccux.streamlit.app/)

The interactive application allows users to select their beneficiary type, submit inquiries, and receive responses based on a demonstration knowledge base.

## 3. Project Objectives

- Enhance the beneficiary experience.
- Empower investors by facilitating access to service information.
- Improve consumer access to food, drug, and medical device information.
- Reduce repetitive inquiries and operational workload.
- Improve response consistency and reliability.
- Support Arabic and English interactions.
- Reduce unsupported responses through grounding and validation.
- Support future integration with digital services and customer relationship management systems.

## 4. Target Users

### Investors

The chatbot supports inquiries related to:

- Food product clearance.
- Drug registration.
- Medical device registration.
- Service requirements and documentation.
- Application status guidance.
- Technical and procedural inquiries.

### Consumers

The chatbot supports inquiries related to:

- Food safety.
- Adverse drug reaction reporting.
- Medical device reporting.
- Product-related complaints.
- Consumer awareness and service guidance.

## 5. Key Features

| Feature | Description |
|---|---|
| Beneficiary Segmentation | Personalized interface for investors and consumers. |
| Arabic Text Normalization | Processes Arabic characters, diacritics, and numerical formats. |
| BM25 Retrieval | Retrieves relevant information from the demonstration knowledge base. |
| Grounded Responses | Provides responses based on available reference passages. |
| Citation Validation | Checks references against available knowledge sources. |
| Abstention Mechanism | Avoids answering when sufficient supporting information is unavailable. |
| Conversation History | Maintains user interactions during the session. |
| Interactive Interface | Provides a user-friendly Streamlit chat experience. |
| Retrieval Evaluation | Supports evaluation using Hit@1, Hit@5, and MRR. |

## 6. Technical Architecture

```mermaid
flowchart TD
    A[Investor or Consumer] --> B[Sarah AIchat bot]
    B --> C[Arabic Text Normalization]
    C --> D[BM25 Knowledge Retrieval]
    D --> E{Sufficient Evidence?}
    E -->|Yes| F[Grounded Response]
    F --> G[Citation Validation]
    G --> H[Response to Beneficiary]
    E -->|No| I[Abstention or Official Channel Guidance]
```

The current prototype demonstrates the retrieval and grounding components of a RAG-oriented architecture without requiring an external LLM API.

## 7. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive web application |
| Pandas | Data processing and evaluation |
| Regular Expressions | Arabic text normalization |
| BM25 | Keyword-based information retrieval |
| JSON | Structured information representation |
| GitHub | Source code management |
| Streamlit Community Cloud | Application deployment |

## 8. Example User Questions

### Investor Questions

- ما متطلبات فسح المنتجات الغذائية؟
- كيف أتابع حالة طلب الفسح؟
- ما متطلبات تسجيل الأجهزة الطبية؟
- كيف أتابع طلب تسجيل الجهاز الطبي؟
- كيف أقدم طلب تسجيل دواء؟

### Consumer Questions

- كيف أبلغ عن الأعراض الجانبية للأدوية؟
- ما البيانات المطلوبة للإبلاغ عن الأعراض الجانبية؟
- كيف أبلغ عن مشكلة في منتج غذائي؟
- كيف أبلغ عن مشكلة في جهاز طبي؟

### Safety and Abstention Testing

The application is designed to abstain from answering unsupported or unrelated questions rather than providing unverified information.

## 9. AI Safety and Governance

The prototype incorporates responsible AI principles through:

- Knowledge-based responses.
- Reference and citation validation.
- Abstention when supporting evidence is insufficient.
- Separation of technical evaluation metrics from the beneficiary interface.
- Avoidance of confidential and personal information.
- Transparency regarding the limitations of the demonstration.

## 10. Evaluation Framework

The project includes retrieval evaluation concepts to assess information retrieval performance.

| Metric | Description |
|---|---|
| Hit@1 | Measures whether the correct reference appears first. |
| Hit@5 | Measures whether the correct reference appears within the first five results. |
| MRR@5 | Measures the ranking quality of the correct reference. |
| Citation Validation | Checks the validity of response references. |
| Abstention | Assesses the ability to avoid unsupported answers. |

Evaluation results are based on demonstration data and do not represent validated production performance.

## 11. Expected Business Impact

- Improved beneficiary satisfaction.
- Enhanced investor empowerment.
- Faster access to service information.
- Reduced repetitive inquiries.
- Improved consistency of responses.
- Enhanced operational efficiency.
- Support for data-driven decision-making.
- Improved digital beneficiary experience.

## 12. Project Structure

```text
Sarah-AIchat-bot/
├── app.py
├── requirements.txt
└── README.md
```

## 13. Installation and Local Execution

Clone the repository:

```bash
git clone REPOSITORY_URL
cd Sarah-AIchat-bot
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 14. Future Development Roadmap

- Integration with Large Language Models (LLMs).
- Full Retrieval-Augmented Generation (RAG) implementation.
- Semantic search using vector embeddings.
- Hybrid search using BM25 and vector retrieval.
- Reciprocal Rank Fusion (RRF).
- Integration with approved SFDA knowledge sources.
- Integration with CRM and digital service APIs.
- Automated request status tracking.
- Intelligent inquiry classification and routing.
- Human-in-the-loop escalation.
- Voice-enabled interactions.
- Beneficiary feedback and satisfaction analytics.
- AI governance and continuous performance monitoring.

