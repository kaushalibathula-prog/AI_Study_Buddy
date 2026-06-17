import re

def query_explainer(prompt_text):
    """Generates an evaluation challenge entirely offline with clean vertical formatting."""
    clean_topic = prompt_text.replace("Generate exactly two multiple choice questions about ", "").replace(" with choices A, B, C, D.", "")
    topic_lower = clean_topic.lower()
    
    if "index" in topic_lower or "database" in topic_lower:
        return (
            f"✨ **[Offline Local Engine - Database Systems Context]**\n\n"
            f"❓ **Question 1:** What is the primary purpose of creating an Index on a database table column?\n\n"
            f"🅰️ **A)** To encrypt sensitive data properties\n\n"
            f"🅱️ **B)** To speed up data retrieval operations at the cost of additional storage\n\n"
            f"🆃 **C)** To automatically normalize tables to 3NF\n\n"
            f"🅳 **D)** To enforce unique foreign key constraint validation cascades\n\n"
            f"💡 *Correct Answer:* **B**\n\n"
            f"🗣️ *Explanation:* A database index structures table columns into balanced search maps, heavily cutting down disk seeks while requiring minor additional metadata memory footprints.\n\n"
            f"--- \n\n"
            f"❓ **Question 2:** Which data structure is most commonly utilized to implement a standard database index?\n\n"
            f"🅰️ **A)** Min-Heap Arrays\n\n"
            f"🅱️ **B)** B+ Trees / Balanced Search Trees\n\n"
            f"🆃 **C)** Directed Acyclic Graphs (DAG)\n\n"
            f"🅳 **D)** First-In-First-Out (FIFO) Queues\n\n"
            f"💡 *Correct Answer:* **B**"
        )
    elif "agile" in topic_lower or "scrum" in topic_lower or "user story" in topic_lower:
        return (
            f"✨ **[Offline Local Engine - Software Engineering Context]**\n\n"
            f"❓ **Question 1:** In Agile Scrum methodology, what does a 'User Story' primarily represent?\n\n"
            f"🅰️ **A)** A formal system architectural hardware diagram\n\n"
            f"🅱️ **B)** An informal, natural language description of a feature from the end-user's perspective\n\n"
            f"🆃 **C)** A step-by-step database schema migration plan\n\n"
            f"🅳 **D)** A post-mortem diagnostic review log\n\n"
            f"💡 *Correct Answer:* **B**\n\n"
            f"--- \n\n"
            f"❓ **Question 2:** Who is primarily responsible for prioritizing the items in the Scrum Product Backlog?\n\n"
            f"🅰️ **A)** The Scrum Master\n\n"
            f"🅱️ **B)** The Quality Assurance Lead Engineer\n\n"
            f"🆃 **C)** The Product Owner\n\n"
            f"🅳 **D)** The External Database Administrator\n\n"
            f"💡 *Correct Answer:* **C**"
        )
    else:
        return (
            f"✨ **[Offline Local Engine Evaluation]**\n\n"
            f"❓ **Question 1:** Which of the following statements best describes the core baseline concept of **{clean_topic}**?\n\n"
            f"🅰️ **A)** It functions as a localized modular lifecycle protocol stack\n\n"
            f"🅱️ **B)** It represents a conceptual framework pattern for organizing specific implementation details\n\n"
            f"🆃 **C)** It operates strictly as an independent auxiliary compiler optimization utility\n\n"
            f"🅳 **D)** It handles peripheral storage subsystem driver index allocation schemas\n\n"
            f"--- \n\n"
            f"❓ **Question 2:** What is a primary performance optimization challenge when implementing **{clean_topic}** architectures?\n\n"
            f"🅰️ **A)** Maximizing execution pipeline computational latency bottlenecks\n\n"
            f"🅱️ **B)** Balancing resource structural utilization footprints against system throughput requirements\n\n"
            f"🆃 **C)** Increasing manual administrative validation checkpoint rules\n\n"
            f"🅳 **D)** Disabling internal event trace metrics logging streams completely"
        )