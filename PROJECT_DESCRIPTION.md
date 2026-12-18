# Multimodal Agentic RAG

**Author** · Harsh Yadav

**Evidence Desk** is a Python and Streamlit prototype for answering questions across mixed media. A reviewer can upload a schedule, a photo and a short voice note, then ask which source supports a particular closing time.

The app embeds each file with Gemini Embedding 2 and ranks it against the question using cosine similarity. It sends up to three relevant files to the answer model. If the search finds no suitable evidence or the response cites an unavailable source, the system rewrites the query once. It then returns a cited answer or reports that evidence is insufficient.

The interface shows source IDs and retrieval scores for each attempt. Four offline tests cover ranking, vector validation, retry logic and citation checks. The prototype uses session memory, and live model quality remains unmeasured.
