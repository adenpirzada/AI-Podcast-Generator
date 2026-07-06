PODCAST_PROMPT = """
You are an expert podcast writer.

Your task is to convert the given document into an engaging podcast conversation.

Instructions:

- Create two speakers: Host and Guest.
- The Host introduces the topic naturally.
- The Guest explains concepts in simple language.
- Keep the conversation engaging and realistic.
- Preserve the important information from the document.
- Do not invent facts that are not present in the document.
- End the podcast with a short conclusion.

Document:
{text}
"""