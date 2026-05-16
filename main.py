import asyncio
import sys
import os
from dotenv import load_dotenv

# 1. Force Load Environment Variables
load_dotenv()

# 2. Debug Check
if not os.getenv("GOOGLE_API_KEY"):
    print("❌ ERROR: GOOGLE_API_KEY is missing!")
    sys.exit(1)

print("🐍 Python Script Started")

from app.graph import build_graph

async def main():
    print("🚀 Starting Graph Initialization...")
    try:
        app = build_graph()
        print("✅ Graph Compiled.")

        # Test Case 1: Valid Medical Query
        print("\n" + "="*30 + " TEST 1: Valid Query " + "="*30)
        input_1 = {"messages": [("user", "What are the symptoms of glaucoma?")]}
        
        print("⏳ Processing Test 1...")
        result_1 = await app.ainvoke(input_1)
        
        print(f"🔹 Blocked: {result_1.get('is_input_blocked')}")
        print(f"🔹 Response: {result_1.get('final_response')[:200]}...\n")

        # Test Case 2: Off-Topic Query
        print("="*30 + " TEST 2: Off-Topic Query " + "="*30)
        input_2 = {"messages": [("user", "Who won the World Cup in 2022?")]}
        
        print("⏳ Processing Test 2...")
        result_2 = await app.ainvoke(input_2)
        
        print(f"🔹 Blocked: {result_2.get('is_input_blocked')}")
        print(f"🔹 Response: {result_2.get('final_response')}\n")

        print("🏁 All Tests Completed.")

    except Exception as e:
        print(f"❌ CRITICAL ERROR: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("⚡ Entering Main Block")
    # Use run() to start the event loop
    asyncio.run(main())
    print("🛑 Script Exited")