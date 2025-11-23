# AI PDF Agent with Gemini & Streamlit

This project is a complete, self-contained AI agent that analyzes PDF documents. It's built with Streamlit for the user interface, PyPDF2 for text extraction, and Google's Gemini 1.5 Flash model for summarization and quiz generation. The backend logic is structured to follow the patterns of the OpenAgents SDK.

## Features

- **Modern UI**: A clean, responsive, and simple user interface powered by Streamlit.
- **PDF Upload**: Users can easily upload PDF files.
- **Automatic Summarization**: The agent extracts text from the PDF and generates a concise, structured summary.
- **Quiz Generation**: With a click of a button, the agent creates a multiple-choice quiz based on the PDF's content to test understanding.
- **Agent-based Architecture**: The code is organized using an agent-centric design, with clear separation of tools (PDF processing) and AI capabilities (Gemini model), mimicking frameworks like OpenAgents.

---

## Project Structure

The final folder structure for this project is as follows:

```
/
├── .env
├── app.py
├── requirements.txt
└── README.md
```

- **`.env`**: Stores the necessary API key for the Gemini service.
- **`app.py`**: The main application file containing the Streamlit UI, agent logic, and all functionalities.
- **`requirements.txt`**: Lists all the Python dependencies required to run the project.
- **`README.md`**: This file, providing project information and setup instructions.

---

## How to Run the Application

Follow these steps to get the application running on your local machine.

### Step 1: Prerequisites

Ensure you have Python 3.8+ installed on your system.

### Step 2: Set up the Project

1.  **Clone or download the project files** into a directory of your choice.
2.  **Create the `.env` file** in the root of the project directory and add your Gemini API key:
    ```
    OPENAI_API_KEY="YOUR_GEMINI_API_KEY"
    ```
    Replace `YOUR_GEMINI_API_KEY` with your actual key from Google AI Studio.

### Step 3: Install Dependencies

1.  **Create a virtual environment**. This is highly recommended to avoid conflicts with other projects.
    ```sh
    python -m venv venv
    ```

2.  **Activate the virtual environment**.
    - On Windows:
      ```sh
      .\venv\Scripts\activate
      ```
    - On macOS/Linux:
      ```sh
      source venv/bin/activate
      ```

3.  **Install the required packages** using the `requirements.txt` file.
    ```sh
    pip install -r requirements.txt
    ```

### Step 4: Run the Streamlit App

Once the dependencies are installed, you can run the application with the following command:

```sh
streamlit run app.py
```

Your web browser should automatically open with the application running. You can now upload a PDF to start using the agent.
