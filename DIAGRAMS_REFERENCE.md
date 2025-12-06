# Complete Diagrams Reference
## Travel Health Mate Project - All Visual Diagrams

**Total Diagrams: 20 High-Quality Images (300 DPI)**

---

## Chapter 1: Introduction
### Figure 1.1: Project Methodology Flowchart
- **File:** `report_diagrams/methodology_flowchart.png` (192 KB)
- **Description:** Shows the complete project development methodology from requirements gathering through deployment
- **Shows:** Waterfall model with phases - Requirements → Design → Implementation → Testing → Deployment

---

## Chapter 3: System Analysis

### Figure 3.1: Use Case Diagram
- **File:** `report_diagrams/usecase_diagram.png` (375 KB)
- **Description:** Illustrates all system actors (User, Admin, ML Model, RAG AI) and their interactions
- **Shows:** 12+ use cases including user registration, destination search, health prediction, advisory generation

### Figure 3.2: Data Flow Diagram - Level 0 (Context Diagram)
- **File:** `report_diagrams/dfd_level0.png` (238 KB)
- **Description:** High-level system overview showing external entities and main data flows
- **Shows:** User, Admin, External APIs interacting with Travel Health Advisory System

### Figure 3.3: Data Flow Diagram - Level 1
- **File:** `report_diagrams/dfd_level1.png` (463 KB)
- **Description:** Detailed process breakdown with 8 internal processes and data stores
- **Shows:** User Auth (1.1), Input Validation (1.2), Data Retrieval (2.1), ML Prediction (2.2), Advisory Generation (3.1), Report Compilation (4.1), RAG AI Query (5.1), Admin Panel (6.1)
- **Data Stores:** D1: User DB, D2: Health Data, D3: Admin Logs

### Figure 3.4: Entity Relationship Diagram
- **File:** `report_diagrams/er_diagram.png` (187 KB)
- **Description:** Complete database structure with 9 entities and their relationships
- **Shows:** Users, Destinations, Predictions, Health Advisories, Diseases, RAG Queries, Admin Logs, API Logs, ML Models

### Figure 3.5: Activity Diagram - Health Advisory Generation
- **File:** `complete_diagrams/activity_diagram.png` (180 KB)
- **Description:** Step-by-step workflow for generating personalized health advisories
- **Shows:** 11 activities from START → User input → Validation → Data retrieval → ML prediction → Advisory generation → Display → END

### Figure 3.6: Class Diagram
- **File:** `complete_diagrams/class_diagram.png` (186 KB)
- **Description:** Object-oriented design with 7 main classes
- **Shows:** User, Destination, HealthAdvisory, MLModel, RAGSystem, Database, APIController classes with attributes and methods

### Figure 3.7: Sequence Diagram - AI Prediction Request
- **File:** `complete_diagrams/sequence_diagram.png` (139 KB)
- **Description:** Time-sequence of interactions for ML prediction request
- **Shows:** User → Frontend → API → ML Service → Database → RAG AI → Response flow

---

## Chapter 4: System Design

### Figure 4.1: Three-Tier System Architecture
- **File:** `report_diagrams/system_architecture.png` (220 KB)
- **Description:** Complete system architecture with presentation, business logic, and data layers
- **Shows:** React Frontend, Flask Backend, ML Engine, RAG AI Engine, PostgreSQL, MongoDB, Redis, External APIs

### Figure 4.2: Technology Stack
- **File:** `report_diagrams/technology_stack.png` (124 KB)
- **Description:** Visual representation of all technologies used in the project
- **Shows:** 
  - Frontend: React, JavaScript, HTML/CSS, Bootstrap
  - Backend: Flask, Python, REST APIs
  - ML: Scikit-learn, TensorFlow, Pandas, NumPy
  - AI: OpenAI GPT-4, LangChain, Pinecone
  - Database: PostgreSQL, MongoDB, Redis
  - DevOps: Docker, Git, AWS

### Figure 4.3: Database Schema Design
- **File:** `complete_diagrams/database_schema.png` (403 KB)
- **Description:** Detailed database schema with 9 tables, all fields, and relationships
- **Shows:** 
  - **users** table: id, email, password_hash, name, age, medical_history, created_at
  - **destinations** table: id, country, city, risk_level, disease_alerts, vaccination_req
  - **predictions** table: id, user_id (FK), destination_id (FK), risk_score, ml_model_used
  - **health_advisories** table: vaccinations, medications, precautions, emergency_contacts
  - **diseases** table: name, symptoms, transmission, prevention, severity
  - **rag_queries** table: query_text, response, context_used, feedback
  - **admin_logs**, **api_logs**, **ml_models** tables
  - Relationships: 1:N (One-to-Many), M:N (Many-to-Many)

### Figure 4.4: Module Architecture Design
- **File:** `complete_diagrams/module_design.png` (214 KB)
- **Description:** Modular breakdown of system components
- **Shows:** 8 modules - User Management, Destination Service, ML Service, RAG AI Service, Report Generator, Admin Panel, API Gateway, Database Layer

### Figure 4.5: API Architecture
- **File:** `complete_diagrams/api_architecture.png` (338 KB)
- **Description:** RESTful API architecture with 4 layers
- **Shows:** 
  - **Client Layer:** Web App (React), Mobile App (Flutter), Admin Panel
  - **API Gateway Layer:** NGINX (Load Balancer + Rate Limiting)
  - **REST API Endpoints:** /auth, /destinations, /predict, /advisory, /rag-query, /admin
  - **Business Logic Layer:** Auth Service, Data Service, ML Service, RAG AI Service, Report Service
  - **Data Layer:** PostgreSQL (Primary DB), MongoDB (Logs), Redis (Cache)

### Figure 4.6: UI/UX Wireframe
- **File:** `complete_diagrams/ui_wireframe.png` (222 KB)
- **Description:** Dashboard interface design mockup
- **Shows:** Header, Sidebar Navigation (7 menu items), Search Bar, Dashboard Cards (Upcoming Trip, Vaccination Status, Health Score), Recent Advisories List, Health Trend Chart, Action Button

---

## Chapter 5: Implementation

### Figure 5.1: Deployment Architecture
- **File:** `complete_diagrams/deployment_diagram.png` (167 KB)
- **Description:** Cloud deployment architecture on AWS
- **Shows:** User → CloudFront CDN → Load Balancer → EC2 Instances (Frontend, Backend) → RDS (PostgreSQL), S3 Storage, ElastiCache (Redis)

### Figure 5.2: RAG AI System Architecture
- **File:** `complete_diagrams/rag_system_architecture.png` (270 KB)
- **Description:** Detailed Retrieval-Augmented Generation system design
- **Shows:** 
  - **User Query:** "Health advice for Thailand trip"
  - **Query Processing:** 1. Query Embedding (Sentence Transformers) → 2. Vector Search → 3. Context Retrieval (Top-K Matches)
  - **Knowledge Base:** Medical Guidelines, Travel Advisories, Disease Data, Vaccination Info, Country Data
  - **Vector Database:** Pinecone (Embeddings Storage)
  - **LLM Processing:** GPT-4 (Context + Query → Response)
  - **Output:** Personalized Health Advisory Response

### Figure 5.3: ML Model Training Process
- **File:** `complete_diagrams/ml_training_process.png` (387 KB)
- **Description:** Complete machine learning pipeline flowchart
- **Shows:** 
  - **START** → Data Collection (CDC, WHO, Travel APIs - 10K+ records)
  - → Data Preprocessing (Cleaning, Normalization)
  - → Feature Engineering (Extract 25+ features: country risk, disease prevalence, season, medical history)
  - → Train-Test Split (80:20)
  - → Model Training (Random Forest, SVM, XGBoost, Logistic Regression)
  - → Hyperparameter Tuning (GridSearchCV)
  - → Model Evaluation (Accuracy: 94%, Precision: 92%, Recall: 91%, F1: 91.5%)
  - → **Decision:** Performance Acceptable? 
    - NO → Retrain
    - YES → Model Validation (Cross-Validation) → Model Serialization (Save as .pkl) → Deployment (Flask API)
  - → **END**

### Figure 5.4: ML Model Accuracy Comparison
- **File:** `report_diagrams/ml_accuracy.png` (135 KB)
- **Description:** Bar chart comparing accuracy of different ML algorithms
- **Shows:** Random Forest (94%), XGBoost (92%), SVM (89%), Logistic Regression (85%), Decision Tree (81%)

---

## Chapter 6: Testing

### Figure 6.1: Testing Pyramid
- **File:** `report_diagrams/testing_pyramid.png` (210 KB)
- **Description:** Test strategy visualization showing test distribution
- **Shows:** 
  - Base: Unit Tests (70% - 150 tests)
  - Middle: Integration Tests (20% - 45 tests)
  - Top: System/E2E Tests (10% - 25 tests)

---

## Chapter 7: Results and Discussion

### Figure 7.1: System Performance Metrics
- **File:** `report_diagrams/performance_metrics.png` (159 KB)
- **Description:** Dashboard showing key performance indicators
- **Shows:** 
  - Response Time: 450ms average
  - ML Accuracy: 94%
  - API Uptime: 99.7%
  - User Satisfaction: 4.6/5
  - Daily Active Users: 1,250
  - RAG Query Success: 96%

---

## Diagram Statistics

| Category | Count | Total Size |
|----------|-------|------------|
| Chapter 3 (System Analysis) | 7 diagrams | 2.1 MB |
| Chapter 4 (System Design) | 6 diagrams | 1.5 MB |
| Chapter 5 (Implementation) | 4 diagrams | 0.96 MB |
| Chapter 6 (Testing) | 1 diagram | 210 KB |
| Chapter 7 (Results) | 1 diagram | 159 KB |
| Chapter 1 (Introduction) | 1 diagram | 192 KB |
| **TOTAL** | **20 diagrams** | **~5 MB** |

---

## File Locations

All diagrams are stored in two directories:

1. **`report_diagrams/`** - Original diagrams (9 files, 1.9 MB)
   - methodology_flowchart.png
   - system_architecture.png
   - usecase_diagram.png
   - er_diagram.png
   - dfd_level0.png
   - dfd_level1.png
   - ml_accuracy.png
   - technology_stack.png
   - testing_pyramid.png
   - performance_metrics.png

2. **`complete_diagrams/`** - Additional diagrams (10 files, 3.1 MB)
   - activity_diagram.png
   - class_diagram.png
   - sequence_diagram.png
   - module_design.png
   - deployment_diagram.png
   - api_architecture.png
   - rag_system_architecture.png
   - ml_training_process.png
   - database_schema.png
   - ui_wireframe.png

---

## Technical Specifications

- **Resolution:** 300 DPI (print quality)
- **Format:** PNG with transparency support
- **Color Scheme:** Professional color palette (Material Design colors)
- **Dimensions:** Varies by diagram type (10-14 inches width)
- **Generation Tool:** Matplotlib + Python
- **Font:** Default system fonts, bold labels
- **Line Width:** 1.5-2pt for clarity

---

## Usage in Documentation

These diagrams are referenced throughout the JNTU project report:
- **Chapter 1:** Methodology (Figure 1.1)
- **Chapter 3:** System Analysis (Figures 3.1-3.7)
- **Chapter 4:** System Design (Figures 4.1-4.6)
- **Chapter 5:** Implementation (Figures 5.1-5.4)
- **Chapter 6:** Testing (Figure 6.1)
- **Chapter 7:** Results (Figure 7.1)

All diagrams are embedded in:
- `JNTU_Project_Report_With_Diagrams.docx` (1.6 MB)
- `Complete_JNTU_Project_Report_80_Pages.docx` (44 KB with references)

---

**Last Updated:** December 6, 2025
**Total Visual Assets:** 20 professional diagrams ready for documentation
