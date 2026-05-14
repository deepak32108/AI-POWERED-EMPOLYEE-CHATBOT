"""
Simple Employee Search Chatbot - No Heavy Dependencies
Works with basic Python libraries only
"""

import csv
import os
import sys
from difflib import get_close_matches

# Fix encoding for Windows console
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')


class SimpleEmployeeChatbot:
    def __init__(self, data_path="data/employees.csv"):
        """Initialize with employee data"""
        print("🤖 Loading employee data...")
        self.employees = []
        self.load_data(data_path)
        print(f"✅ Loaded {len(self.employees)} employee records\n")
    
    def load_data(self, data_path):
        """Load employee data from CSV"""
        try:
            with open(data_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.employees = list(reader)
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            raise
    
    def search_by_name(self, name):
        """Search employees by name"""
        name_lower = name.lower()
        results = []
        for emp in self.employees:
            full_name = f"{emp['first_name']} {emp['last_name']}".lower()
            if name_lower in full_name:
                results.append(emp)
        return results
    
    def search_by_department(self, dept):
        """Search employees by department"""
        dept_lower = dept.lower()
        results = []
        for emp in self.employees:
            if dept_lower in emp['department'].lower():
                results.append(emp)
        return results
    
    def search_by_position(self, position):
        """Search employees by position"""
        pos_lower = position.lower()
        results = []
        for emp in self.employees:
            if pos_lower in emp['position'].lower():
                results.append(emp)
        return results
    
    def search_by_skill(self, skill):
        """Search employees by skill"""
        skill_lower = skill.lower()
        results = []
        for emp in self.employees:
            if skill_lower in emp['skills'].lower():
                results.append(emp)
        return results
    
    def search_by_id(self, emp_id):
        """Search employee by ID"""
        for emp in self.employees:
            if emp['employee_id'] == str(emp_id):
                return [emp]
        return []
    
    def get_all_departments(self):
        """Get list of all departments"""
        depts = set(emp['department'] for emp in self.employees)
        return sorted(list(depts))
    
    def get_all_positions(self):
        """Get list of all positions"""
        positions = set(emp['position'] for emp in self.employees)
        return sorted(list(positions))
    
    def format_employee(self, emp):
        """Format employee data for display"""
        return f"""
📋 Employee Information:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
👤 Name:        {emp['first_name']} {emp['last_name']}
🆔 ID:          {emp['employee_id']}
📧 Email:       {emp['email']}
📞 Phone:       {emp['phone']}
🏢 Department:  {emp['department']}
💼 Position:    {emp['position']}
💰 Salary:      ${emp['salary']}
📅 Hire Date:   {emp['hire_date']}
👨‍💼 Manager:     {emp['manager'] if emp['manager'] else 'N/A'}
🛠️  Skills:      {emp['skills']}
📍 Location:    {emp['location']}
✅ Status:      {emp['status']}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    
    def query(self, question):
        """Process user query and return results"""
        question_lower = question.lower()
        results = []
        
        # Detect query type and search
        if 'email' in question_lower:
            # Extract name from question
            words = question.split()
            for i, word in enumerate(words):
                if word.lower() in ['email', 'address', 'of']:
                    continue
                # Try to find employee by name
                potential_results = self.search_by_name(word)
                if potential_results:
                    results.extend(potential_results)
        
        elif 'department' in question_lower or 'dept' in question_lower:
            # Search by department
            for dept in self.get_all_departments():
                if dept.lower() in question_lower:
                    results = self.search_by_department(dept)
                    break
        
        elif 'manager' in question_lower or 'managers' in question_lower:
            # Find all managers
            for emp in self.employees:
                if 'manager' in emp['position'].lower():
                    results.append(emp)
        
        elif 'id' in question_lower or 'employee id' in question_lower:
            # Extract ID from question
            words = question.split()
            for word in words:
                if word.isdigit():
                    results = self.search_by_id(word)
                    break
        
        elif 'skill' in question_lower or 'skills' in question_lower:
            # Search by skill
            for word in question.split():
                potential_results = self.search_by_skill(word)
                if potential_results:
                    results.extend(potential_results)
                    break
        
        elif 'remote' in question_lower or 'remotely' in question_lower:
            # Find remote employees
            for emp in self.employees:
                if 'remote' in emp['location'].lower():
                    results.append(emp)
        
        elif 'salary' in question_lower:
            # Search for employee and show salary
            words = question.split()
            for word in words:
                potential_results = self.search_by_name(word)
                if potential_results:
                    results.extend(potential_results)
                    break
        
        else:
            # Try general name search
            words = question.split()
            for word in words:
                if len(word) > 2:  # Skip short words
                    potential_results = self.search_by_name(word)
                    if potential_results:
                        results.extend(potential_results)
                        break
        
        # Remove duplicates
        seen = set()
        unique_results = []
        for emp in results:
            emp_id = emp['employee_id']
            if emp_id not in seen:
                seen.add(emp_id)
                unique_results.append(emp)
        
        return unique_results
    
    def answer_question(self, question):
        """Answer a question about employees"""
        results = self.query(question)
        
        if not results:
            return "\n❌ No employees found matching your query.\n\n💡 Try asking:\n  • What is [name]'s email?\n  • Who works in [department]?\n  • List all managers\n  • What skills does [name] have?"
        
        response = f"\n✅ Found {len(results)} result(s):\n"
        
        for emp in results[:5]:  # Limit to first 5 results
            response += self.format_employee(emp)
        
        if len(results) > 5:
            response += f"\n... and {len(results) - 5} more results\n"
        
        return response


def main():
    """Main function to run the chatbot"""
    print("=" * 70)
    print(" " * 15 + "🤖 EMPLOYEE INFORMATION CHATBOT")
    print("=" * 70)
    print("\n📌 Simple version - Works with basic Python only!")
    print("   No heavy dependencies required!\n")
    
    # Initialize chatbot
    try:
        chatbot = SimpleEmployeeChatbot()
    except Exception as e:
        print(f"\n❌ Failed to initialize: {e}")
        return
    
    print("=" * 70)
    print("💡 EXAMPLE QUESTIONS:")
    print("=" * 70)
    print("  • What is John Smith's email address?")
    print("  • Who works in the Engineering department?")
    print("  • List all managers")
    print("  • What are the skills of Sarah Johnson?")
    print("  • What is the salary of employee ID 105?")
    print("  • Who works remotely?")
    print("=" * 70)
    print("\nType 'departments' to see all departments")
    print("Type 'positions' to see all positions")
    print("Type 'quit' or 'exit' to end\n")
    
    # Chat loop
    while True:
        try:
            question = input("👤 You: ").strip()
            
            if not question:
                continue
            
            if question.lower() in ['quit', 'exit', 'q', 'bye']:
                print("\n👋 Goodbye! Have a great day!\n")
                break
            
            if question.lower() == 'departments':
                depts = chatbot.get_all_departments()
                print("\n📂 Departments:")
                for dept in depts:
                    count = len(chatbot.search_by_department(dept))
                    print(f"  • {dept} ({count} employees)")
                print()
                continue
            
            if question.lower() == 'positions':
                positions = chatbot.get_all_positions()
                print("\n💼 Positions:")
                for pos in positions:
                    count = len(chatbot.search_by_position(pos))
                    print(f"  • {pos} ({count})")
                print()
                continue
            
            # Get answer
            answer = chatbot.answer_question(question)
            print(answer)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Have a great day!\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()
