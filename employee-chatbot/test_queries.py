"""
Test script to validate the Employee Chatbot functionality
"""

from app import EmployeeChatbot
import os


def test_chatbot():
    """Test the chatbot with sample queries"""
    
    print("=" * 60)
    print("Employee Chatbot - Test Suite")
    print("=" * 60)
    print()
    
    # Initialize chatbot
    print("Initializing chatbot...")
    try:
        chatbot = EmployeeChatbot()
        print("✅ Chatbot initialized successfully!\n")
    except Exception as e:
        print(f"❌ Error initializing chatbot: {e}")
        return
    
    # Test queries
    test_queries = [
        "What is John Smith's email address?",
        "Who is the Engineering Manager?",
        "List employees in the Sales department",
        "What are the skills of the DevOps Engineer?",
        "Who is the CTO?",
        "What is the salary of employee ID 105?",
        "Which employees work remotely?",
    ]
    
    print("Running test queries...\n")
    print("=" * 60)
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n📝 Query {i}: {query}")
        print("-" * 60)
        
        try:
            response = chatbot.query(query)
            print(f"🤖 Response:\n{response}")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("=" * 60)
    
    print("\n✅ Test suite completed!")


if __name__ == "__main__":
    test_chatbot()
