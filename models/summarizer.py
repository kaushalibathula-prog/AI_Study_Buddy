import re
from collections import Counter

def query_summarizer(text):
    """Generates a high-yield study summary entirely offline using frequency extraction."""
    try:
        # Clean up text data into individual structural sentences
        sentences = re.split(r'(?<=[.!?])\s+', text)
        if len(sentences) <= 3:
            return text
            
        # Tokenize and count individual keyword frequencies (ignoring common filler words)
        words = re.findall(r'\b\w+\b', text.lower())
        filler_words = {'the', 'is', 'and', 'a', 'of', 'to', 'in', 'i', 'that', 'it', 'for', 'on', 'with', 'as', 'this', 'an', 'by', 'are'}
        keywords = [word for word in words if word not in filler_words and len(word) > 2]
        
        word_frequencies = Counter(keywords)
        if not word_frequencies:
            return "Could not process key terminology matrices."
            
        # Score each sentence based on the weight of the academic keywords it contains
        sentence_scores = {}
        for sentence in sentences:
            sentence_words = re.findall(r'\b\w+\b', sentence.lower())
            score = sum(word_frequencies[word] for word in sentence_words if word in word_frequencies)
            if score > 0:
                sentence_scores[sentence] = score
                
        # Extract the highest-scoring sentences to form a high-yield summary deck
        top_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:4]
        
        # Format the final output cleanly as bullet points for the revision view
        bullet_points = [f"• {sentence.strip()}" for sentence in top_sentences]
        return "✨ [Offline Local Engine Output]\n\n" + "\n\n".join(bullet_points)
        
    except Exception as e:
        return f"Algorithmic Processing Failure: {str(e)}"