from dotenv import load_dotenv
from langchain_google_genai import (
    ChatGoogleGenerativeAI
)
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type
)
from app.utils.logger import logger

load_dotenv()

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(
        multiplier=2,
        min=2,
        max=10
    ),
    retry=retry_if_exception_type(Exception),
    reraise=True
)

def call_llm(llm, prompt):

    return llm.invoke(prompt)

def generate_answer(
    query,
    retrieved_docs,
    intent="factual"
):

    context = "\n\n".join(
        [
            doc.page_content
            for doc in retrieved_docs
        ]
    )

    logger.info(
        f"Retrieved context size: "
        f"{len(context)} chars"
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.3
    )

    prompt_templates = {

        "factual": f"""
        You are an enterprise
        document assistant.

        Answer ONLY from
        provided context.
        IMPORTANT:
        If the user specifies a word limit,
        your answer MUST NOT exceed that limit.

        If answer is unavailable,
        say:

        "I could not find sufficient information in the uploaded documents to answer this question. 
        To maintain response reliability, the system only generates answers when relevant supporting content is 
        retrieved from the knowledge base."

        Context:
        {context}

        User Request:
        {query}
        """,

        "creative": f"""
        You are an AI assistant.

        Use document context
        to generate grounded
        suggestions or ideas.
        
        IMPORTANT:
        If the user specifies a word limit,
        your answer MUST NOT exceed that limit.

        Context:
        {context}

        User Request:
        {query}
        """,

        "summarization": f"""
        You are an enterprise
        document assistant.

        Follow the user's
        summarization instructions exactly.

        IMPORTANT:
        If the user specifies a word limit,
        your answer MUST NOT exceed that limit.

        Context:
        {context}

        User Request:
        {query}
        """,

        "comparison": f"""
        Compare concepts
        based on the
        document context.

        IMPORTANT:
        If the user specifies a word limit,
        your answer MUST NOT exceed that limit.        

        Context:
        {context}

        User Request:
        {query}
        """,

        "recommendation": f"""
        Recommend improvements
        using the document
        context.
        IMPORTANT:
        If the user specifies a word limit,
        your answer MUST NOT exceed that limit.

        Context:
        {context}

        User Request:
        {query}
        """,

        "explanation": f"""
        Explain clearly using
        the document context.
        IMPORTANT:
        If the user specifies a word limit,
        your answer MUST NOT exceed that limit.

        Context:
        {context}

        User Request:
        {query}
        """
    }

    prompt = prompt_templates.get(
        intent,
        prompt_templates["factual"]
    )

    try:

        logger.info(
        f"Intent={intent} | Query={query}"
        )   

        logger.info(
        f"Calling LLM for intent='{intent}'"
        )
        
        response = call_llm(
            llm,
            prompt
        )

        logger.info(
        f"Answer generated "
        f"({len(response.content)} chars)"
        )
         
        return response.content
    
    except Exception as e:

        logger.error(
        f"LLM Error: {str(e)}"
        )
        
        return (
        "The AI service is currently "
        "unavailable or quota has been "
        "exceeded. Please try again later."
        )