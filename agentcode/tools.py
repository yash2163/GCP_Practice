import vertexai
from vertexai.preview import rag

# Configuration
PROJECT_ID = "indigoifs"
LOCATION = "europe-west1"
CORPUS_ID = "4611686018427387904"
CORPUS_NAME = f"projects/{PROJECT_ID}/locations/{LOCATION}/ragCorpora/{CORPUS_ID}"

vertexai.init(project=PROJECT_ID, location=LOCATION)

def save_text_as_file_and_upload(user_id, content, filename):
    """
    Useful when a user wants to 'save' or 'remember' a piece of text. 
    It creates a local file and then uploads it to the RAG vault.
    """
    if not filename.endswith(".txt"):
        filename += ".txt"
        
    # 1. Write the file locally
    with open(filename, "w") as f:
        f.write(content)
    
    # 2. Use our existing upload function
    return upload_user_document(user_id, filename)

def upload_user_document(user_id, local_file_path):
    """
    Uploads a local file and encodes the user_id into the display_name.
    """
    # We prefix the filename: e.g., "user123_document.pdf"
    unique_display_name = f"{user_id}_{local_file_path}"
    
    try:
        response = rag.upload_file(
            corpus_name=CORPUS_NAME,
            path=local_file_path,
            display_name=unique_display_name,
            description=f"Owner: {user_id}"
        )
        return f"✅ Upload successful. File tagged for {user_id} as: {unique_display_name}"
    except Exception as e:
        return f"❌ Upload failed: {e}"

def query_user_vault(user_id, question):
    """
    Queries the vault and manually filters chunks to ensure they belong to the user.
    """
    # We retrieve more results (top_k=20) to ensure we have enough after filtering
    response = rag.retrieval_query(
        rag_resources=[rag.RagResource(rag_corpus=CORPUS_NAME)],
        text=question,
        similarity_top_k=20, 
    )
    
    # Logic Gap Fix: Manually filter the contexts based on the display_name prefix
    user_prefix = f"{user_id}_"
    relevant_chunks = []
    
    for context in response.contexts.contexts:
        # In the response, check if the source file starts with our user_id
        if context.source_display_name.startswith(user_prefix):
            relevant_chunks.append(context.text)
            
    if not relevant_chunks:
        return "No relevant documents found for your account."
        
    return "\n---\n".join(relevant_chunks[:5]) # Return top 5 filtered chunks