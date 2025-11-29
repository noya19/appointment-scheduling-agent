# Medical Appointment Scheduling Agent

## 1. Setup Instructions

Follow these steps to set up and run the backend locally.

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd appointment-scheduling-agent
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv .venv
    ```

3.  **Activate the virtual environment:**
    * **Windows:** `.venv\Scripts\activate`
    * **Mac/Linux:** `source .venv/bin/activate`

4.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

5.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

6.  **Run the application:**
    ```bash
    fastapi dev main.py
    ```

7.  **Test the API:**
    * Open your browser and navigate to `http://localhost:8000/docs`.
    * Use the Swagger UI to test the endpoints:
        * `GET /calendly/availability`: Fetch available slots based on date and appointment type.
        * `POST /calendly/book`: Create a new appointment booking.

---

## 2. System Design

The system follows a **Hub-and-Spoke architecture**, where the LLM Agent acts as the central orchestrator managing interactions between the user, the knowledge base, and external tools.

### Architecture Components

The system is built on a modular architecture designed to separate concerns between the conversational logic, knowledge retrieval, and external tool execution.

#### 1. Frontend Layer (User Interface)
* **Tech Stack:** React (Vite)
* **Role:** Provides a clean Chat Interface for the patient to interact with the agent.
* **Key Responsibilities:**
    * Maintains the chat history state (User & Agent messages).
    * Sends user inputs to the backend `/chat` endpoint.
    * Renders Markdown responses (bolding, lists) from the Agent.

#### 2. Backend API (Orchestration Layer)
* **Tech Stack:** FastAPI (Python 3.10+)
* **Role:** Acts as the entry point for all requests and manages the Agent's lifecycle.
* **Key Responsibilities:**
    * **Session Management:** Handles conversation history to maintain context (e.g., remembering the patient's name).
    * **Routing:** Directs specific API calls to the Calendly Mock or the RAG system.
    * **Error Handling:** Catches API failures or invalid inputs and returns graceful error messages.

#### 3. The Intelligent Agent (The "Brain")
* **Tech Stack:** OpenAI GPT-4 / LangChain (or equivalent)
* **Role:** Determines the *intent* of the user's message and executes the appropriate strategy.
* **Logic Flow:**
    * **Intent Recognition:** Decides if the user wants to *schedule* (Tool Call) or *ask a question* (RAG Retrieval).
    * **Context Switching:** Handles interruptions gracefully (e.g., stopping the booking flow to answer an insurance question, then resuming).
    * **System Prompting:** Enforces empathy, verifies appointment details (Name, Phone, Email), and ensures valid slot selection.

#### 4. RAG Pipeline (Knowledge Base)
* **Tech Stack:** Vector Database (ChromaDB/FAISS) + OpenAI Embeddings
* **Role:** Retrieves static clinic information that the LLM was not trained on.
* **Data Sources:** `clinic_info.json` (Policies, Insurance, Address, Parking).
* **Process:**
    1.  User query is embedded into a vector.
    2.  System searches the Vector DB for the most similar text chunks.
    3.  Retrieved chunks are injected into the LLM's context window to generate an accurate answer.

#### 5. Tools & Integration Layer
* **Availability Tool:**
    * Connects to the **Mock Calendly API**.
    * **Smart Filtering:** Filters slots based on the specific `appointment_type` duration (e.g., 30m vs 60m).
* **Booking Tool:**
    * Validates that all required fields (Name, Phone, Email, Reason) are present.
    * Writes the appointment to the mock database/JSON file.
    * Returns a confirmation code to the user.