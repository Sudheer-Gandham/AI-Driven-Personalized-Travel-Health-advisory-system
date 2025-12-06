"""
Generate Additional Diagrams for Chapters 3, 4, 5
Creates missing diagrams: DFD Level 1, API Architecture, RAG System, ML Training Process
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os

class ChapterDiagramGenerator:
    def __init__(self):
        self.report_dir = 'report_diagrams'
        self.complete_dir = 'complete_diagrams'
        os.makedirs(self.report_dir, exist_ok=True)
        os.makedirs(self.complete_dir, exist_ok=True)
    
    def generate_dfd_level1(self):
        """Generate DFD Level 1 - Detailed Process Breakdown"""
        print("📊 Generating DFD Level 1...")
        fig, ax = plt.subplots(figsize=(14, 10))
        ax.set_xlim(0, 14)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        # External Entities
        entities = [
            (1, 8, "User", '#FF6B6B'),
            (1, 2, "Admin", '#4ECDC4'),
            (13, 8, "CDC API", '#95E1D3'),
            (13, 2, "WHO API", '#F38181')
        ]
        
        for x, y, text, color in entities:
            rect = patches.Rectangle((x-0.6, y-0.3), 1.2, 0.6,
                                     edgecolor='black', facecolor=color, linewidth=2)
            ax.add_patch(rect)
            ax.text(x, y, text, ha='center', va='center',
                   fontsize=9, fontweight='bold', color='white')
        
        # Processes (circles)
        processes = [
            (3.5, 8, "1.1\nUser\nAuth", '#3498DB'),
            (5.5, 8, "1.2\nInput\nValidation", '#3498DB'),
            (7, 6.5, "2.1\nData\nRetrieval", '#9B59B6'),
            (7, 4.5, "2.2\nML\nPrediction", '#E74C3C'),
            (7, 2.5, "3.1\nAdvisory\nGen", '#F39C12'),
            (10.5, 6.5, "4.1\nReport\nCompile", '#27AE60'),
            (10.5, 4.5, "5.1\nRAG AI\nQuery", '#E67E22'),
            (3.5, 4, "6.1\nAdmin\nPanel", '#34495E')
        ]
        
        for x, y, label, color in processes:
            circle = patches.Circle((x, y), 0.6, edgecolor='black',
                                   facecolor=color, linewidth=2)
            ax.add_patch(circle)
            ax.text(x, y, label, ha='center', va='center',
                   fontsize=7, fontweight='bold', color='white')
        
        # Data Stores
        stores = [
            (7, 8.5, "D1: User DB", '#95A5A6'),
            (7, 1.5, "D2: Health Data", '#7F8C8D'),
            (3.5, 2, "D3: Admin Logs", '#BDC3C7')
        ]
        
        for x, y, text, color in stores:
            # Top and bottom lines for data store
            ax.plot([x-1, x+1], [y+0.2, y+0.2], 'k-', linewidth=2)
            ax.plot([x-1, x+1], [y-0.2, y-0.2], 'k-', linewidth=2)
            rect = patches.Rectangle((x-1, y-0.2), 2, 0.4,
                                     facecolor=color, alpha=0.5)
            ax.add_patch(rect)
            ax.text(x, y, text, ha='center', va='center',
                   fontsize=8, fontweight='bold')
        
        # Data Flows (arrows)
        flows = [
            # User flows
            ((1.6, 8), (2.9, 8), "Login"),
            ((4.1, 8), (4.9, 8), "Destination"),
            ((5.5, 7.4), (7, 7.1), "Valid Data"),
            # Data retrieval
            ((7.6, 6.5), (12.4, 7.8), "API Request"),
            ((12.4, 7.5), (7.6, 6.2), "Disease Data"),
            # ML & Advisory
            ((7, 5.7), (7, 5.1), "Features"),
            ((7, 3.7), (7, 3.1), "Predictions"),
            ((8.3, 2.5), (9.9, 4.5), "Advisory"),
            # Report compilation
            ((10.5, 5.7), (10.5, 5.1), "Data"),
            ((10.2, 4.2), (8.3, 6.8), "Report"),
            # RAG AI
            ((11.1, 4.5), (12.4, 2.2), "Query"),
            ((12.4, 1.8), (11.1, 4.2), "Context"),
            # Database operations
            ((3.5, 7.4), (6.4, 8.3), "User Info"),
            ((7.6, 2.5), (6.4, 1.7), "Save Data"),
            # Admin
            ((1.6, 2), (2.9, 3.8), "Manage"),
            ((3.5, 3.4), (3.5, 2.6), "Logs")
        ]
        
        for (x1, y1), (x2, y2), label in flows:
            ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                       arrowprops=dict(arrowstyle='->', lw=1.5, color='#2C3E50'))
            # Add label
            mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
            ax.text(mid_x, mid_y + 0.2, label, ha='center',
                   fontsize=6, style='italic', color='#34495E',
                   bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))
        
        plt.title('Data Flow Diagram - Level 1 (Detailed Process)', 
                 fontsize=14, fontweight='bold', pad=20)
        plt.tight_layout()
        plt.savefig(f'{self.report_dir}/dfd_level1.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ DFD Level 1 generated")
    
    def generate_api_architecture(self):
        """Generate API Architecture Diagram"""
        print("📊 Generating API Architecture...")
        fig, ax = plt.subplots(figsize=(12, 10))
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        # Title
        ax.text(6, 9.5, 'RESTful API Architecture', ha='center',
               fontsize=16, fontweight='bold')
        
        # Client Layer
        ax.text(6, 8.7, 'Client Layer', ha='center',
               fontsize=12, fontweight='bold', color='#2C3E50')
        clients = [
            (2, 8, "Web App\n(React)", '#3498DB'),
            (6, 8, "Mobile App\n(Flutter)", '#3498DB'),
            (10, 8, "Admin\nPanel", '#3498DB')
        ]
        
        for x, y, text, color in clients:
            rect = patches.FancyBboxPatch((x-0.8, y-0.4), 1.6, 0.8,
                                         boxstyle="round,pad=0.1",
                                         edgecolor='black', facecolor=color, linewidth=2)
            ax.add_patch(rect)
            ax.text(x, y, text, ha='center', va='center',
                   fontsize=8, fontweight='bold', color='white')
        
        # API Gateway
        ax.text(6, 6.7, 'API Gateway Layer', ha='center',
               fontsize=12, fontweight='bold', color='#2C3E50')
        gateway = patches.FancyBboxPatch((3.5, 6), 5, 0.6,
                                        boxstyle="round,pad=0.1",
                                        edgecolor='black', facecolor='#E74C3C', linewidth=2)
        ax.add_patch(gateway)
        ax.text(6, 6.3, 'NGINX API Gateway\n(Load Balancer + Rate Limiting)', ha='center', va='center',
               fontsize=9, fontweight='bold', color='white')
        
        # API Endpoints
        ax.text(6, 5.2, 'REST API Endpoints', ha='center',
               fontsize=12, fontweight='bold', color='#2C3E50')
        
        endpoints = [
            (1.5, 4, "/auth", '#27AE60'),
            (3.5, 4, "/destinations", '#9B59B6'),
            (5.5, 4, "/predict", '#E67E22'),
            (7.5, 4, "/advisory", '#F39C12'),
            (9.5, 4, "/rag-query", '#1ABC9C'),
            (11, 4, "/admin", '#34495E')
        ]
        
        for x, y, text, color in endpoints:
            rect = patches.FancyBboxPatch((x-0.6, y-0.3), 1.2, 0.6,
                                         boxstyle="round,pad=0.05",
                                         edgecolor='black', facecolor=color, linewidth=1.5)
            ax.add_patch(rect)
            ax.text(x, y, text, ha='center', va='center',
                   fontsize=7, fontweight='bold', color='white')
        
        # Business Logic Layer
        ax.text(6, 2.9, 'Business Logic Layer', ha='center',
               fontsize=12, fontweight='bold', color='#2C3E50')
        
        services = [
            (2, 2.2, "Auth\nService", '#16A085'),
            (4, 2.2, "Data\nService", '#8E44AD'),
            (6, 2.2, "ML\nService", '#D35400'),
            (8, 2.2, "RAG AI\nService", '#C0392B'),
            (10, 2.2, "Report\nService", '#2980B9')
        ]
        
        for x, y, text, color in services:
            ellipse = patches.Ellipse((x, y), 1.2, 0.8,
                                     edgecolor='black', facecolor=color, linewidth=1.5)
            ax.add_patch(ellipse)
            ax.text(x, y, text, ha='center', va='center',
                   fontsize=7, fontweight='bold', color='white')
        
        # Data Layer
        ax.text(6, 1, 'Data Layer', ha='center',
               fontsize=12, fontweight='bold', color='#2C3E50')
        
        databases = [
            (3, 0.3, "PostgreSQL\n(Primary DB)", '#34495E'),
            (6, 0.3, "MongoDB\n(Logs)", '#7F8C8D'),
            (9, 0.3, "Redis\n(Cache)", '#E74C3C')
        ]
        
        for x, y, text, color in databases:
            # Database cylinder
            ellipse_top = patches.Ellipse((x, y+0.15), 1.2, 0.2,
                                         edgecolor='black', facecolor=color, linewidth=1.5)
            rect = patches.Rectangle((x-0.6, y-0.3), 1.2, 0.45,
                                    edgecolor='black', facecolor=color, linewidth=1.5)
            ellipse_bottom = patches.Ellipse((x, y-0.3), 1.2, 0.2,
                                            edgecolor='black', facecolor=color, linewidth=1.5)
            ax.add_patch(rect)
            ax.add_patch(ellipse_top)
            ax.add_patch(ellipse_bottom)
            ax.text(x, y, text, ha='center', va='center',
                   fontsize=6, fontweight='bold', color='white')
        
        # Arrows connecting layers
        # Clients to Gateway
        for x, _, _, _ in clients:
            ax.annotate('', xy=(6, 6.6), xytext=(x, 7.6),
                       arrowprops=dict(arrowstyle='->', lw=1.5, color='#2C3E50'))
        
        # Gateway to Endpoints
        for x, _, _, _ in endpoints:
            ax.annotate('', xy=(x, 4.3), xytext=(x, 5.7),
                       arrowprops=dict(arrowstyle='->', lw=1.5, color='#2C3E50'))
        
        # Endpoints to Services (selective connections)
        connections = [(1.5, 2), (3.5, 4), (5.5, 6), (7.5, 6), (9.5, 8), (11, 10)]
        for (ep_x, srv_x) in connections:
            ax.annotate('', xy=(srv_x, 2.6), xytext=(ep_x, 3.7),
                       arrowprops=dict(arrowstyle='->', lw=1, color='#7F8C8D'))
        
        # Services to Databases
        for srv_x, _, _, _ in services:
            db_x = 3 if srv_x < 5 else (6 if srv_x < 8 else 9)
            ax.annotate('', xy=(db_x, 0.65), xytext=(srv_x, 1.8),
                       arrowprops=dict(arrowstyle='<->', lw=1, color='#7F8C8D'))
        
        plt.tight_layout()
        plt.savefig(f'{self.complete_dir}/api_architecture.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ API Architecture generated")
    
    def generate_rag_system_architecture(self):
        """Generate RAG AI System Architecture"""
        print("📊 Generating RAG System Architecture...")
        fig, ax = plt.subplots(figsize=(12, 9))
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 9)
        ax.axis('off')
        
        # Title
        ax.text(6, 8.5, 'RAG AI System Architecture', ha='center',
               fontsize=16, fontweight='bold')
        
        # User Query Input
        rect = patches.FancyBboxPatch((4.5, 7.5), 3, 0.6,
                                     boxstyle="round,pad=0.1",
                                     edgecolor='black', facecolor='#3498DB', linewidth=2)
        ax.add_patch(rect)
        ax.text(6, 7.8, 'User Query\n"Health advice for Thailand trip"', ha='center', va='center',
               fontsize=9, fontweight='bold', color='white')
        
        # Query Processing
        ax.text(6, 6.9, 'Query Processing', ha='center',
               fontsize=11, fontweight='bold', color='#2C3E50')
        
        process_steps = [
            (2, 6.2, "1. Query\nEmbedding", '#9B59B6'),
            (6, 6.2, "2. Vector\nSearch", '#E74C3C'),
            (10, 6.2, "3. Context\nRetrieval", '#27AE60')
        ]
        
        for x, y, text, color in process_steps:
            rect = patches.FancyBboxPatch((x-0.8, y-0.35), 1.6, 0.7,
                                         boxstyle="round,pad=0.1",
                                         edgecolor='black', facecolor=color, linewidth=2)
            ax.add_patch(rect)
            ax.text(x, y, text, ha='center', va='center',
                   fontsize=8, fontweight='bold', color='white')
        
        # Knowledge Base
        ax.text(6, 4.9, 'Knowledge Base', ha='center',
               fontsize=11, fontweight='bold', color='#2C3E50')
        
        kb_components = [
            (1.5, 4.2, "Medical\nGuidelines", '#1ABC9C'),
            (4, 4.2, "Travel\nAdvisories", '#F39C12'),
            (6.5, 4.2, "Disease\nData", '#E67E22'),
            (9, 4.2, "Vaccination\nInfo", '#3498DB'),
            (11, 4.2, "Country\nData", '#9B59B6')
        ]
        
        for x, y, text, color in kb_components:
            # Document icon
            rect = patches.FancyBboxPatch((x-0.55, y-0.3), 1.1, 0.6,
                                         boxstyle="round,pad=0.05",
                                         edgecolor='black', facecolor=color, linewidth=1.5)
            ax.add_patch(rect)
            ax.text(x, y, text, ha='center', va='center',
                   fontsize=7, fontweight='bold', color='white')
        
        # Vector Database
        rect = patches.FancyBboxPatch((4, 3), 4, 0.7,
                                     boxstyle="round,pad=0.1",
                                     edgecolor='black', facecolor='#34495E', linewidth=2)
        ax.add_patch(rect)
        ax.text(6, 3.35, 'Pinecone Vector Database\n(Embeddings Storage)', ha='center', va='center',
               fontsize=9, fontweight='bold', color='white')
        
        # LLM Processing
        ax.text(6, 2.1, 'LLM Processing', ha='center',
               fontsize=11, fontweight='bold', color='#2C3E50')
        
        llm_box = patches.FancyBboxPatch((3.5, 1.2), 5, 0.7,
                                        boxstyle="round,pad=0.1",
                                        edgecolor='black', facecolor='#E74C3C', linewidth=2)
        ax.add_patch(llm_box)
        ax.text(6, 1.55, 'GPT-4 LLM\n(Context + Query → Response)', ha='center', va='center',
               fontsize=9, fontweight='bold', color='white')
        
        # Output Response
        rect = patches.FancyBboxPatch((4, 0.2), 4, 0.6,
                                     boxstyle="round,pad=0.1",
                                     edgecolor='black', facecolor='#27AE60', linewidth=2)
        ax.add_patch(rect)
        ax.text(6, 0.5, 'Personalized Health Advisory Response', ha='center', va='center',
               fontsize=9, fontweight='bold', color='white')
        
        # Arrows showing flow
        arrows = [
            ((6, 7.5), (2, 6.55)),
            ((2, 5.85), (2, 4.5)),
            ((6, 7.5), (6, 6.55)),
            ((6, 5.85), (6, 4)),
            ((6, 7.5), (10, 6.55)),
            ((10, 5.85), (10, 4.5)),
            ((6, 3.7), (6, 3)),
            ((6, 2.65), (6, 1.9)),
            ((6, 1.2), (6, 0.8))
        ]
        
        for (x1, y1), (x2, y2) in arrows:
            ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                       arrowprops=dict(arrowstyle='->', lw=2, color='#2C3E50'))
        
        # Add side annotations
        ax.text(0.5, 6.2, 'Sentence\nTransformers', ha='left', va='center',
               fontsize=7, style='italic', color='#7F8C8D')
        ax.text(11.5, 6.2, 'Top-K\nMatches', ha='right', va='center',
               fontsize=7, style='italic', color='#7F8C8D')
        
        plt.tight_layout()
        plt.savefig(f'{self.complete_dir}/rag_system_architecture.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ RAG System Architecture generated")
    
    def generate_ml_training_process(self):
        """Generate ML Model Training Process Flowchart"""
        print("📊 Generating ML Training Process...")
        fig, ax = plt.subplots(figsize=(10, 12))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 14)
        ax.axis('off')
        
        # Title
        ax.text(5, 13.5, 'Machine Learning Model Training Pipeline', ha='center',
               fontsize=14, fontweight='bold')
        
        # Steps
        steps = [
            (5, 12.5, "START", '#4CAF50', 'ellipse'),
            (5, 11.5, "Data Collection\n(CDC, WHO, Travel APIs)", '#3498DB', 'rect'),
            (5, 10.3, "Data Preprocessing\n(Cleaning, Normalization)", '#3498DB', 'rect'),
            (5, 9.1, "Feature Engineering\n(Extract 25+ features)", '#9B59B6', 'rect'),
            (5, 7.9, "Train-Test Split\n(80:20)", '#9B59B6', 'rect'),
            (5, 6.7, "Model Training\n(Random Forest, SVM, XGBoost)", '#E74C3C', 'rect'),
            (5, 5.5, "Hyperparameter Tuning\n(GridSearchCV)", '#E74C3C', 'rect'),
            (5, 4.3, "Model Evaluation\n(Accuracy, Precision, Recall, F1)", '#F39C12', 'rect'),
            (2, 3.1, "Performance\nAcceptable?", '#F39C12', 'diamond'),
            (8, 3.1, "Model Validation\n(Cross-Validation)", '#27AE60', 'rect'),
            (8, 1.9, "Model Serialization\n(Save as .pkl)", '#27AE60', 'rect'),
            (8, 0.7, "Deployment\n(Flask API)", '#1ABC9C', 'rect'),
            (5, 0.3, "END", '#4CAF50', 'ellipse')
        ]
        
        for x, y, text, color, shape in steps:
            if shape == 'ellipse':
                ellipse = patches.Ellipse((x, y), 2, 0.5,
                                         edgecolor='black', facecolor=color, linewidth=2)
                ax.add_patch(ellipse)
            elif shape == 'diamond':
                diamond = patches.FancyBboxPatch((x-0.7, y-0.4), 1.4, 0.8,
                                                boxstyle="round,pad=0.05",
                                                edgecolor='black', facecolor=color, linewidth=2)
                ax.add_patch(diamond)
            else:
                rect = patches.FancyBboxPatch((x-1.2, y-0.35), 2.4, 0.7,
                                             boxstyle="round,pad=0.05",
                                             edgecolor='black', facecolor=color, linewidth=2)
                ax.add_patch(rect)
            
            ax.text(x, y, text, ha='center', va='center',
                   fontsize=8, fontweight='bold', color='white')
        
        # Arrows
        arrows = [
            ((5, 12.25), (5, 11.85)),
            ((5, 11.15), (5, 10.65)),
            ((5, 9.95), (5, 9.45)),
            ((5, 8.75), (5, 8.25)),
            ((5, 7.55), (5, 7.05)),
            ((5, 6.35), (5, 5.85)),
            ((5, 5.15), (5, 4.65)),
            ((5, 3.95), (2.7, 3.5)),
            ((2, 2.7), (2, 1)),
            ((2, 1), (5, 0.6)),
            ((2.7, 3.1), (7.3, 3.1)),
            ((8, 2.75), (8, 2.25)),
            ((8, 1.55), (8, 1.05)),
            ((8, 0.7), (6, 0.5))
        ]
        
        for (x1, y1), (x2, y2) in arrows:
            ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                       arrowprops=dict(arrowstyle='->', lw=2, color='#2C3E50'))
        
        # Labels on arrows
        ax.text(1.5, 1.9, 'NO\nRetrain', ha='center', va='center',
               fontsize=7, fontweight='bold', color='#E74C3C',
               bbox=dict(boxstyle='round,pad=0.3', facecolor='white'))
        
        ax.text(5, 3.3, 'YES', ha='center', va='center',
               fontsize=7, fontweight='bold', color='#27AE60',
               bbox=dict(boxstyle='round,pad=0.3', facecolor='white'))
        
        # Side annotations with metrics
        ax.text(0.3, 11.5, 'Sources:\n• 10K+ records\n• 200+ countries\n• 50+ diseases', 
               ha='left', va='center', fontsize=7, style='italic',
               bbox=dict(boxstyle='round,pad=0.4', facecolor='#ECF0F1'))
        
        ax.text(9.7, 9.1, 'Features:\n• Country risk\n• Disease prevalence\n• Season\n• Medical history',
               ha='right', va='center', fontsize=7, style='italic',
               bbox=dict(boxstyle='round,pad=0.4', facecolor='#ECF0F1'))
        
        ax.text(0.3, 6.7, 'Algorithms:\n• Random Forest\n• SVM (RBF)\n• XGBoost\n• Logistic Reg',
               ha='left', va='center', fontsize=7, style='italic',
               bbox=dict(boxstyle='round,pad=0.4', facecolor='#ECF0F1'))
        
        ax.text(9.7, 4.3, 'Metrics:\n• Accuracy: 94%\n• Precision: 92%\n• Recall: 91%\n• F1: 91.5%',
               ha='right', va='center', fontsize=7, style='italic',
               bbox=dict(boxstyle='round,pad=0.4', facecolor='#ECF0F1'))
        
        plt.tight_layout()
        plt.savefig(f'{self.complete_dir}/ml_training_process.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ ML Training Process generated")
    
    def generate_database_schema(self):
        """Generate Detailed Database Schema Diagram"""
        print("📊 Generating Database Schema...")
        fig, ax = plt.subplots(figsize=(14, 10))
        ax.set_xlim(0, 14)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        # Title
        ax.text(7, 9.5, 'Database Schema Design', ha='center',
               fontsize=16, fontweight='bold')
        
        # Tables with fields
        tables = [
            (2, 7.5, "users", ['id (PK)', 'email', 'password_hash', 'name', 
                               'age', 'medical_history', 'created_at'], '#3498DB'),
            
            (6, 7.5, "destinations", ['id (PK)', 'country', 'city', 'risk_level',
                                      'disease_alerts', 'vaccination_req', 'last_updated'], '#9B59B6'),
            
            (10, 7.5, "predictions", ['id (PK)', 'user_id (FK)', 'destination_id (FK)',
                                      'risk_score', 'ml_model_used', 'prediction_date', 'confidence'], '#E74C3C'),
            
            (2, 4.5, "health_advisories", ['id (PK)', 'user_id (FK)', 'destination_id (FK)',
                                           'vaccinations', 'medications', 'precautions', 
                                           'emergency_contacts', 'created_at'], '#27AE60'),
            
            (6, 4.5, "diseases", ['id (PK)', 'name', 'symptoms', 'transmission',
                                  'prevention', 'treatment', 'severity', 'regions_affected'], '#F39C12'),
            
            (10, 4.5, "rag_queries", ['id (PK)', 'user_id (FK)', 'query_text',
                                      'response', 'context_used', 'timestamp', 'feedback'], '#1ABC9C'),
            
            (2, 1.5, "admin_logs", ['id (PK)', 'admin_id (FK)', 'action',
                                    'resource', 'timestamp', 'ip_address'], '#34495E'),
            
            (6, 1.5, "api_logs", ['id (PK)', 'endpoint', 'method', 'status_code',
                                  'response_time', 'timestamp', 'user_id (FK)'], '#7F8C8D'),
            
            (10, 1.5, "ml_models", ['id (PK)', 'name', 'version', 'accuracy',
                                    'trained_date', 'file_path', 'is_active'], '#E67E22')
        ]
        
        for x, y, name, fields, color in tables:
            # Table header
            header = patches.FancyBboxPatch((x-1.2, y-0.2), 2.4, 0.4,
                                           boxstyle="round,pad=0.05",
                                           edgecolor='black', facecolor=color, linewidth=2)
            ax.add_patch(header)
            ax.text(x, y, name.upper(), ha='center', va='center',
                   fontsize=9, fontweight='bold', color='white')
            
            # Table body
            body_height = len(fields) * 0.25 + 0.2
            body = patches.Rectangle((x-1.2, y-0.4-body_height), 2.4, body_height,
                                    edgecolor='black', facecolor='white', linewidth=1.5)
            ax.add_patch(body)
            
            # Fields
            for i, field in enumerate(fields):
                field_y = y - 0.5 - (i * 0.25)
                ax.text(x-1.1, field_y, field, ha='left', va='center',
                       fontsize=6, color='#2C3E50')
        
        # Relationships (arrows)
        relationships = [
            # users -> predictions
            ((2.8, 6.8), (9.2, 7.2), '1:N'),
            # destinations -> predictions
            ((6.8, 7.2), (9.2, 7.4), '1:N'),
            # users -> health_advisories
            ((2, 6.8), (2, 5.3), '1:N'),
            # destinations -> health_advisories
            ((6, 7), (4, 5.3), '1:N'),
            # users -> rag_queries
            ((3, 6.8), (9, 5.2), '1:N'),
            # users -> api_logs
            ((3, 6.5), (6, 2.3), '1:N'),
            # diseases -> destinations (many-to-many)
            ((6, 5.3), (6, 6.7), 'M:N')
        ]
        
        for (x1, y1), (x2, y2), rel_type in relationships:
            ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                       arrowprops=dict(arrowstyle='->', lw=1.5, color='#E74C3C'))
            mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
            ax.text(mid_x, mid_y, rel_type, ha='center', va='center',
                   fontsize=7, fontweight='bold', color='#E74C3C',
                   bbox=dict(boxstyle='round,pad=0.2', facecolor='white'))
        
        # Legend
        ax.text(7, 0.3, 'PK = Primary Key  |  FK = Foreign Key  |  1:N = One-to-Many  |  M:N = Many-to-Many',
               ha='center', va='center', fontsize=8, style='italic',
               bbox=dict(boxstyle='round,pad=0.3', facecolor='#ECF0F1'))
        
        plt.tight_layout()
        plt.savefig(f'{self.complete_dir}/database_schema.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ Database Schema generated")
    
    def generate_ui_wireframe(self):
        """Generate UI/UX Wireframe"""
        print("📊 Generating UI Wireframe...")
        fig, ax = plt.subplots(figsize=(12, 10))
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        # Title
        ax.text(6, 9.5, 'Dashboard UI Wireframe', ha='center',
               fontsize=16, fontweight='bold')
        
        # Header
        header = patches.Rectangle((0.5, 8.5), 11, 0.8,
                                   edgecolor='black', facecolor='#2C3E50', linewidth=2)
        ax.add_patch(header)
        ax.text(1.5, 8.9, 'Travel Health Mate', ha='left', va='center',
               fontsize=11, fontweight='bold', color='white')
        ax.text(10.5, 8.9, 'Profile | Logout', ha='right', va='center',
               fontsize=9, color='white')
        
        # Sidebar Navigation
        sidebar = patches.Rectangle((0.5, 1), 2, 7,
                                    edgecolor='black', facecolor='#34495E', linewidth=2)
        ax.add_patch(sidebar)
        
        nav_items = ['Dashboard', 'New Trip', 'My Trips', 'Health Records', 
                     'Advisories', 'RAG AI Chat', 'Settings']
        for i, item in enumerate(nav_items):
            y = 7.3 - (i * 0.8)
            nav_btn = patches.Rectangle((0.7, y-0.25), 1.6, 0.5,
                                       edgecolor='white', facecolor='#2C3E50' if i == 0 else '#34495E',
                                       linewidth=1)
            ax.add_patch(nav_btn)
            ax.text(1.5, y, item, ha='center', va='center',
                   fontsize=8, fontweight='bold', color='white')
        
        # Main Content Area
        main_area = patches.Rectangle((2.8, 1), 8.7, 7,
                                      edgecolor='black', facecolor='#ECF0F1', linewidth=2)
        ax.add_patch(main_area)
        
        # Search Bar
        search_bar = patches.FancyBboxPatch((3.2, 7.3), 4, 0.5,
                                           boxstyle="round,pad=0.05",
                                           edgecolor='#95A5A6', facecolor='white', linewidth=2)
        ax.add_patch(search_bar)
        ax.text(3.5, 7.55, 'Search destination...', ha='left', va='center',
               fontsize=9, color='#7F8C8D', style='italic')
        
        # Cards
        cards = [
            (3.5, 6, 'Upcoming Trip\nThailand - Dec 15', '#3498DB'),
            (6.5, 6, 'Vaccination Status\n3/5 Completed', '#27AE60'),
            (9.5, 6, 'Health Score\n85/100', '#F39C12')
        ]
        
        for x, y, text, color in cards:
            card = patches.FancyBboxPatch((x-0.9, y-0.6), 1.8, 1.2,
                                         boxstyle="round,pad=0.1",
                                         edgecolor='#BDC3C7', facecolor=color, linewidth=2)
            ax.add_patch(card)
            ax.text(x, y, text, ha='center', va='center',
                   fontsize=8, fontweight='bold', color='white')
        
        # Recent Advisories List
        ax.text(3.2, 4.5, 'Recent Health Advisories', ha='left', va='center',
               fontsize=10, fontweight='bold', color='#2C3E50')
        
        advisories = [
            'Malaria risk - High in rural areas',
            'Dengue alert - Rainy season precautions',
            'COVID-19 - Vaccination required'
        ]
        
        for i, advisory in enumerate(advisories):
            y = 3.8 - (i * 0.6)
            item_box = patches.Rectangle((3.2, y-0.2), 7.8, 0.4,
                                        edgecolor='#BDC3C7', facecolor='white', linewidth=1)
            ax.add_patch(item_box)
            ax.text(3.4, y, f'• {advisory}', ha='left', va='center',
                   fontsize=8, color='#2C3E50')
        
        # Chart placeholder
        chart_area = patches.Rectangle((3.2, 1.3), 3.5, 1.5,
                                      edgecolor='#95A5A6', facecolor='white', linewidth=2)
        ax.add_patch(chart_area)
        ax.text(5, 2.05, 'Health Trend Chart', ha='center', va='center',
               fontsize=9, fontweight='bold', color='#7F8C8D')
        
        # Action Button
        btn = patches.FancyBboxPatch((7.5, 1.5), 3.5, 0.7,
                                    boxstyle="round,pad=0.1",
                                    edgecolor='black', facecolor='#E74C3C', linewidth=2)
        ax.add_patch(btn)
        ax.text(9.25, 1.85, 'Get Travel Advisory', ha='center', va='center',
               fontsize=10, fontweight='bold', color='white')
        
        plt.tight_layout()
        plt.savefig(f'{self.complete_dir}/ui_wireframe.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ UI Wireframe generated")
    
    def generate_all_diagrams(self):
        """Generate all missing chapter diagrams"""
        print("\n🎨 GENERATING ADDITIONAL DIAGRAMS FOR CHAPTERS 3, 4, 5...\n")
        
        self.generate_dfd_level1()
        self.generate_api_architecture()
        self.generate_rag_system_architecture()
        self.generate_ml_training_process()
        self.generate_database_schema()
        self.generate_ui_wireframe()
        
        print("\n✅ ALL ADDITIONAL DIAGRAMS GENERATED SUCCESSFULLY!")
        print(f"📁 Saved in: {self.report_dir}/ and {self.complete_dir}/")
        
        # List all diagrams
        print("\n📊 COMPLETE DIAGRAM LIST:")
        all_files = []
        for dir_name in [self.report_dir, self.complete_dir]:
            if os.path.exists(dir_name):
                files = [f for f in os.listdir(dir_name) if f.endswith('.png')]
                all_files.extend(files)
        
        for i, file in enumerate(sorted(set(all_files)), 1):
            print(f"  {i}. {file}")
        
        print(f"\n📈 Total Diagrams: {len(set(all_files))}")

if __name__ == "__main__":
    generator = ChapterDiagramGenerator()
    generator.generate_all_diagrams()
