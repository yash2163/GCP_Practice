import vertexai
from vertexai.preview import rag

PROJECT_ID = "indigoifs" 
LOCATION = "europe-west1" # High capacity region

# Initialize the SDK
vertexai.init(project=PROJECT_ID, location=LOCATION)

def create_shared_corpus():
    print(f"Creating corpus in {LOCATION}...")
    try:
        # This creates a corpus using the default RagManagedDb (KNN)
        # No need for complex vector_db_config here for a starter project
        corpus = rag.create_corpus(
            display_name="MultiTenant_Vault",
            description="Shared RAG corpus with metadata filtering"
        )
        print(f"✅ Success! Corpus Name: {corpus.name}")
        return corpus.name
    except Exception as e:
        print(f"❌ Failed to create corpus: {e}")

if __name__ == "__main__":
    create_shared_corpus()