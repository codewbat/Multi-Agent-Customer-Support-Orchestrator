import os
import sys
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
from custom_support import create_handoff_tool, create_orchestrator

# Load environment variables
load_dotenv()

def check_env():
    if not os.environ.get("OPENAI_API_KEY"):
        print("⚠️  Warning: OPENAI_API_KEY environment variable is not set.")
        print("Please set it in your environment or create a '.env' file in this directory.")
        print("Example contents of .env:")
        print("OPENAI_API_KEY=sk-proj-...")
        print("\nExiting since API key is required to run the agents.")
        sys.exit(1)

def run_interactive_system():
    check_env()

    print("Initializing Customer Support System agents...")
    model = ChatOpenAI(model="gpt-4o", temperature=0.7)

    # Define tools for Refund Agent
    def process_refund(order_id: str, reason: str) -> str:
        """Process a refund request for a given order."""
        return f"Refund processed successfully for order {order_id}. Reason: {reason}"

    def check_refund_status(order_id: str) -> str:
        """Check the status of a refund request."""
        return f"Refund for order {order_id} is in status: APPROVED & IN_PROGRESS."

    # Define tools for Technical Support Agent
    def diagnose_issue(error_message: str, system_info: str = "Unknown") -> str:
        """Diagnose a technical issue based on the error message."""
        return f"Diagnostics completed: The error '{error_message}' on {system_info} is likely due to out-of-date cache. Suggesting cache clear."

    def reset_troubleshooting(session_id: str) -> str:
        """Reset a troubleshooting session."""
        return f"Troubleshooting session {session_id} has been reset."

    # Create Handoff tools
    transfer_to_triage = create_handoff_tool(
        agent_name="Triage_Agent",
        description="Transfer the user back to the Triage Agent if their issue is resolved or they have general inquiries.",
    )
    transfer_to_refund = create_handoff_tool(
        agent_name="Refund_Agent",
        description="Transfer the user to the Refund Agent for billing, returns, and payment queries.",
    )
    transfer_to_tech = create_handoff_tool(
        agent_name="Technical_Support_Agent",
        description="Transfer the user to the Technical Support Agent for bugs, crashes, error diagnostics, and system settings.",
    )

    # 1. Triage Agent
    triage_agent = create_agent(
        model,
        tools=[transfer_to_refund, transfer_to_tech],
        system_prompt=(
            "You are a friendly triage agent for customer support. "
            "Welcome the user and listen to their request. "
            "Route the query to the correct specialist agent immediately:\n"
            "- Refund_Agent: For any refund, billing, return, or payment query.\n"
            "- Technical_Support_Agent: For any technical issue, crash, error message, or troubleshooting.\n"
            "If the request is simple and doesn't fit either, answer it yourself."
        ),
        name="Triage_Agent",
    )

    # 2. Refund Agent
    refund_agent = create_agent(
        model,
        tools=[process_refund, check_refund_status, transfer_to_triage, transfer_to_tech],
        system_prompt=(
            "You are a billing and refund specialist. "
            "Help the user with refunds, returns, or transaction status. "
            "Use the provided tools if needed. "
            "If the user asks about technical problems, hand off to Technical_Support_Agent. "
            "If their query is resolved, transfer back to Triage_Agent."
        ),
        name="Refund_Agent",
    )

    # 3. Technical Support Agent
    technical_agent = create_agent(
        model,
        tools=[diagnose_issue, reset_troubleshooting, transfer_to_triage, transfer_to_refund],
        system_prompt=(
            "You are a technical support engineer. "
            "Troubleshoot, diagnose and guide the user through software and device issues. "
            "Use the diagnostic tools if needed. "
            "If the user asks about billing or refunds, hand off to Refund_Agent. "
            "If their query is resolved, transfer back to Triage_Agent."
        ),
        name="Technical_Support_Agent",
    )

    # Compile the system workflow
    workflow = create_orchestrator(
        [triage_agent, refund_agent, technical_agent],
        default_active_agent="Triage_Agent"
    )
    app = workflow.compile(checkpointer=InMemorySaver())

    # Start chat loop
    config = {"configurable": {"thread_id": "customer_session_1"}}
    print("\n==============================================")
    print("🧠 Customer Support System is online!")
    print("Ask any question. Type 'exit' or 'quit' to stop.")
    print("==============================================\n")

    # Initial greeting from Triage Agent
    response = app.invoke(
        {"messages": [{"role": "user", "content": "hello"}]},
        config,
    )
    print(f"Assistant: {response['messages'][-1].content}\n")

    while True:
        try:
            user_input = input("You: ")
            if user_input.strip().lower() in ["exit", "quit"]:
                print("Goodbye!")
                break
            if not user_input.strip():
                continue

            response = app.invoke(
                {"messages": [{"role": "user", "content": user_input}]},
                config,
            )
            # Find last assistant message
            last_message = response["messages"][-1]
            active_agent = response.get("active_agent", "Unknown")
            print(f"\n[Active Agent: {active_agent}]")
            print(f"Assistant: {last_message.content}\n")
            print("-" * 50)
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}\n")

if __name__ == "__main__":
    run_interactive_system()
