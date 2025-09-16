import torch
from transformers import pipeline

# Define a function for abstractive summarization with context retention
def abstractive_summarization(text, max_length=150, min_length=30):
    """
    Generates an abstractive summary of the input text using a pre-trained transformer model.

    Args:
        text (str): The input text to be summarized.
        max_length (int): The maximum length of the generated summary.
        min_length (int): The minimum length of the generated summary.

    Returns:
        str: The generated abstractive summary.
    """
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    summary = summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
    return summary[0]['summary_text']

# Example usage with a synthetic document
if __name__ == '__main__':
    document = """
    The advancement of artificial intelligence (AI) has revolutionized various aspects of modern life. 
    From automating mundane tasks to enabling complex decision-making processes, AI's impact is undeniable. 
    However, the rapid development of AI also raises ethical concerns regarding job displacement, algorithmic bias, and data privacy. 
    It is crucial to address these challenges proactively to ensure that AI benefits society as a whole. 
    Furthermore, the integration of AI into critical infrastructure necessitates robust security measures to prevent malicious attacks and system failures. 
    The future of AI hinges on responsible development and deployment, guided by ethical principles and societal values.
    Continued research and collaboration are essential to unlock the full potential of AI while mitigating its potential risks.
    """

    # Generate the abstractive summary
    summary = abstractive_summarization(document)

    # Print the original document and the summary
    print("Original Document:")
    print(document)
    print("\nAbstractive Summary:")
    print(summary)