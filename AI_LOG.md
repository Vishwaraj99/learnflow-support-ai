# AI Development Log

This document records how AI tools were used during the development of this project.

## AI Tools Used

- ChatGPT (OpenAI)

## Development Log

- Used ChatGPT to design the overall project architecture.
- Used ChatGPT to build the FastAPI backend.
- Used ChatGPT to implement Retrieval-Augmented Generation (RAG) using TF-IDF.
- Used ChatGPT to integrate the React frontend with the FastAPI backend.
- Used ChatGPT to improve the chat interface and UI styling.
- Used ChatGPT to implement escalation logic for refund, billing, security, account deletion, and abusive messages.
- Used ChatGPT to improve error handling and edge-case handling.
- Used ChatGPT to prepare project documentation and README.
- Manually tested all API endpoints using Swagger UI.
- Manually verified the frontend and backend integration.
- Adjusted the retrieval threshold after testing to improve FAQ matching accuracy.

## Manual Decisions

- Selected TF-IDF retrieval for simplicity and reliability.
- Kept the knowledge base as the single source of truth to prevent hallucinations.
- Added greeting handling to improve user experience.
- Implemented automatic escalation for sensitive requests instead of allowing the AI to answer them.

## Future Improvements

- Replace TF-IDF with semantic vector embeddings.
- Add conversation memory.
- Support multilingual conversations.
- Improve retrieval with hybrid search.
- Deploy using Docker and cloud infrastructure.