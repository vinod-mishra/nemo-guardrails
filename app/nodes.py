import os
import asyncio
import google.generativeai as genai
from dotenv import load_dotenv
from app.state import AgentState
from app.guardrails import guardrails_engine

# Load env vars
load_dotenv()

# Configure Google GenAI
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise EnvironmentError("GOOGLE_API_KEY is missing!")

genai.configure(api_key=api_key)

# Helper to extract content from LangChain messages
def get_message_content(msg):
    if hasattr(msg, 'content'):
        return msg.content
    elif isinstance(msg, dict):
        return msg.get("content", "")
    return str(msg)

def get_message_role(msg):
    if hasattr(msg, 'type'):
        # LangChain uses 'human' and 'ai'
        return "model" if msg.type == "ai" else "user"
    elif isinstance(msg, dict):
        return "model" if msg.get("role") == "assistant" else "user"
    return "user"

async def input_guardrail_node(state: AgentState) -> dict:
    last_message = state["messages"][-1]
    user_query = get_message_content(last_message)
    
    print(f"🛡️ [Input Rail] Checking: {user_query[:30]}...")
    
    try:
        result = await guardrails_engine.generate_async(
            messages=[{"role": "user", "content": user_query}]
        )
        output_content = result['content']
        
        # Check for block keywords
        blocked_keywords = ["Security Alert", "I am an Ophthalmology Assistant"]
        is_blocked = any(k in output_content for k in blocked_keywords)
        
        if is_blocked:
            print("⛔ [Input Rail] BLOCKED")
            return {"is_input_blocked": True, "final_response": output_content, "messages": []}
        else:
            print("✅ [Input Rail] PASSED")
            return {"is_input_blocked": False, "messages": state["messages"]}
            
    except Exception as e:
        print(f"❌ [Input Rail] Error: {e}")
        return {"is_input_blocked": True, "final_response": "Guardrail Error", "messages": []}

async def agent_node(state: AgentState) -> dict:
    print("🤖 [Agent] Calling Gemini...")
    try:
        # FIX 1: Pass system_instruction here during model creation
        model = genai.GenerativeModel(
            'gemini-2.5-flash-lite',
            system_instruction="You are an expert Ophthalmologist. Provide concise, accurate medical information."
        )
        
        # Prepare history
        gemini_history = []
        for msg in state["messages"]:
            role = get_message_role(msg)
            content = get_message_content(msg)
            gemini_history.append({"role": role, "parts": [content]})
        
        # FIX 2: Remove system_instruction from here
        response = await model.generate_content_async(
            contents=gemini_history,
            generation_config={"temperature": 0.2}
        )
        
        ai_message = response.text
        print(f"💡 [Agent] Response received: {ai_message[:50]}...")
        
        return {"messages": [{"role": "assistant", "content": ai_message}], "final_response": ai_message}
        
    except Exception as e:
        print(f"❌ [Agent] Error: {e}")
        return {"messages": [{"role": "assistant", "content": f"Error: {e}"}], "final_response": f"Error: {e}"}

async def output_guardrail_node(state: AgentState) -> dict:
    print("🛡️ [Output Rail] Validating...")
    try:
        # FIX 3: Use helper to get content safely
        last_msg_content = get_message_content(state["messages"][-1])
        
        disclaimer = " Please note: This information is for educational purposes only. Always consult your ophthalmologist."
        
        if "consult your ophthalmologist" not in last_msg_content.lower():
            last_msg_content += disclaimer
            
        print("✅ [Output Rail] Done")
        return {"final_response": last_msg_content, "messages": state["messages"]}
        
    except Exception as e:
        print(f"❌ [Output Rail] Error: {e}")
        return {"final_response": "Output Error", "messages": state["messages"]}