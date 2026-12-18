# Evidence Desk • Multimodal Agentic RAG

**Author** · Harsh Yadav

Ask one question across documents, photos, audio and short video clips. Evidence Desk ranks the files, asks Gemini to answer from the strongest matches, and shows the search scores alongside numbered references.

## Try a small investigation

1. Create a text file containing “Training room B closes at 6 PM.” Add a second file containing “Training room A closes at 5 PM.”
2. Upload both files and choose **Replace index**. Optionally add a photo of a sample room schedule.
3. Ask “When does room B close?” Check that the cited ID matches the room B source.
4. Ask about a room absent from the schedule. Inspect whether the app declines to answer. Verify any cited claim against the original file.

## Run locally

Use Python 3.11 or later and a Google API key with access to Gemini embeddings and generation. In Windows PowerShell, run the following from the project folder.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:GOOGLE_API_KEY = [System.Net.NetworkCredential]::new('', (Read-Host 'Google API key' -AsSecureString)).Password
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

On macOS or Linux, create the environment with `python3 -m venv .venv`, activate it with `source .venv/bin/activate`, and run `python -m pip install -r requirements.txt`. Set GOOGLE_API_KEY in your shell and run `python -m streamlit run app.py --server.address 127.0.0.1`.

The default answer model is `gemini-2.5-flash`. Set ANSWER_MODEL to a compatible multimodal model available to your account if needed. Embeddings use `gemini-embedding-2`. API charges and provider limits may apply.

## How it works

- The app embeds each file once and keeps it in session memory. Replacing the index discards the previous set after all new files succeed.
- The retrieval engine ranks files by cosine similarity to the question. It passes up to three matches above the adjustable threshold to the answer model.
- If retrieval finds no match or the answer lacks valid source IDs, the app requests one query rewrite and searches again. It keeps the original question for answer generation.
- If both attempts fail, the app reports insufficient evidence. Each search shows its query and scores.

## Limits and privacy

Upload up to eight short TXT, PDF, PNG, JPEG, WAV, MP3 or MP4 files, each at most 4 MB. Provider page, duration and token limits also apply. Use UTF-8 text and short samples. Each citation identifies a file, not a specific page or timestamp. Valid source IDs cannot establish factual accuracy.

Google receives files for embedding, plus queries and selected evidence for generation. Use only material you have permission to share. Clearing the index removes local search entries. It does not delete data already sent to the provider. Keep credentials out of Git.

## Verification

Run `python -m unittest -v` from the project folder. Four offline tests exercise cosine similarity, ranking, retry behavior and rejection of missing or invalid citations. They use deterministic substitutes for the models. Live API behavior and the Streamlit interface still require a smoke test with valid credentials.
