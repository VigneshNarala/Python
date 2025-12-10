import random

# --- 1. Data Structure (Question Bank) ---
# NOTE: You will replace this static data with a call to your database
# where you store the questions for C, C++, Java, etc.
# The 'topic' and 'difficulty' fields are CRITICAL for the adaptive logic.

QUESTION_BANK = [
    # PYTHON QUESTIONS
    {'id': 101, 'topic': 'Python', 'level': 'Basic', 'text': 'Which method adds an element to the end of a list?', 'answer': 'append()', 'options': ['insert()', 'extend()', 'add()', 'append()']},
    {'id': 102, 'topic': 'Python', 'level': 'Basic', 'text': 'What is the output of print(type(10/2))?', 'answer': 'float', 'options': ['int', 'str', 'float', 'decimal']},
    {'id': 103, 'topic': 'Python', 'level': 'Advanced', 'text': 'Explain the purpose of the __init__ method in a class.', 'answer': 'Constructor for object initialization.', 'options': ['A destructor', 'A static method', 'Constructor for object initialization.', 'A generator']},
    
    # DSA QUESTIONS
    {'id': 201, 'topic': 'DSA', 'level': 'Intermediate', 'text': 'What is the time complexity of a successful Binary Search?', 'answer': 'O(log n)', 'options': ['O(n)', 'O(n^2)', 'O(log n)', 'O(1)']},
    {'id': 202, 'topic': 'DSA', 'level': 'Basic', 'text': 'Which data structure uses LIFO principle?', 'answer': 'Stack', 'options': ['Queue', 'List', 'Stack', 'Tree']},
    
    # C++ QUESTIONS
    {'id': 301, 'topic': 'C++', 'level': 'Basic', 'text': 'Which keyword is used for inheritance in C++?', 'answer': 'public/private/protected', 'options': ['inherits', 'extends', 'uses', 'public/private/protected']},
]

class AdaptiveQuizModel:
    def __init__(self, user_id):
        self.user_id = user_id
        # Tracks user performance. Key: (topic, level), Value: (correct_count, total_count)
        self.performance = {}
        # Tracks questions already served in the current session
        self.served_q_ids = set()

    # --- 2. Adaptive Logic ---
    def get_next_question(self, requested_topic):
        """
        Selects a question based on a mix of challenge and user weakness.
        
        Selection Priority:
        1. Weakest sub-topic (low score in a specific topic/level).
        2. Random question from a slightly higher difficulty than the user's average performance.
        3. A random question from the requested topic.
        """
        
        # 2.1 Determine weak areas within the requested topic
        weakest_level = 'Basic'
        lowest_score = 1.1 # Greater than 1.0 to ensure a selection is made
        
        for (topic, level), (correct, total) in self.performance.items():
            if topic == requested_topic and total > 0:
                score = correct / total
                if score < lowest_score:
                    lowest_score = score
                    weakest_level = level

        # 2.2 Define the target difficulty for the next question
        if lowest_score < 0.5: # User is struggling, keep it easy or repeat the weak level
            target_level = weakest_level
        elif lowest_score < 0.8: # User is doing okay, challenge them with a higher level
            # Simple up-leveling logic
            if weakest_level == 'Basic':
                target_level = 'Intermediate'
            elif weakest_level == 'Intermediate':
                target_level = 'Advanced'
            else:
                target_level = 'Intermediate' # Keep advanced users challenged
        else: # User is mastering, keep advancing
            target_level = 'Advanced'

        # 2.3 Filter and Select
        available_questions = [
            q for q in QUESTION_BANK 
            if q['topic'] == requested_topic 
            and q['level'] == target_level
            and q['id'] not in self.served_q_ids
        ]
        
        # Fallback to any unserved question in the topic if target level has no questions left
        if not available_questions:
            available_questions = [
                q for q in QUESTION_BANK 
                if q['topic'] == requested_topic
                and q['id'] not in self.served_q_ids
            ]

        if available_questions:
            selected_question = random.choice(available_questions)
            self.served_q_ids.add(selected_question['id'])
            return selected_question
        else:
            return None # Quiz complete for this topic/level

    # --- 3. Feedback and Update Logic ---
    def submit_answer(self, question_id, is_correct):
        """Updates the user's performance record based on the answer."""
        
        question = next((q for q in QUESTION_BANK if q['id'] == question_id), None)
        if not question:
            return "Question not found."

        topic = question['topic']
        level = question['level']
        key = (topic, level)
        
        # Initialize if the key doesn't exist
        if key not in self.performance:
            self.performance[key] = [0, 0] # (correct, total)

        # Update total count
        self.performance[key][1] += 1 
        
        # Update correct count if the answer was correct
        if is_correct:
            self.performance[key][0] += 1
            return "Correct! Performance updated."
        else:
            return "Incorrect. Performance updated."
            
    def get_performance_summary(self):
        """Calculates the overall score and mastery level for the user."""
        total_correct = sum(v[0] for v in self.performance.values())
        total_served = sum(v[1] for v in self.performance.values())
        
        if total_served == 0:
            return "No quiz attempts yet."
            
        overall_score = round((total_correct / total_served) * 100, 2)
        
        # A simple model for "mastery" - you can make this much more complex
        mastery = {}
        for (topic, level), (correct, total) in self.performance.items():
            if total > 0:
                score = round((correct / total) * 100, 2)
                mastery[f'{topic} ({level})'] = f'{score}%'
                
        return {
            'Overall Score': f'{overall_score}%',
            'Mastery by Level': mastery,
            'Total Questions Attempted': total_served
        }


# --- 4. Example Usage (How your website backend would use it) ---

if __name__ == '__main__':
    # Simulating a user session
    user_session = AdaptiveQuizModel(user_id=1)
    print("--- Starting Python Basic Quiz ---")
    
    # 1. Start with Python topic
    topic = 'Python'
    
    for i in range(5):
        next_q = user_session.get_next_question(topic)
        if next_q:
            print(f"\nQ{i+1} ({next_q['level']}): {next_q['text']}")
            
            # Simulate a student answering (e.g., student answers question 102 correctly, 101 incorrectly)
            if next_q['id'] == 102:
                is_correct = True
            else:
                is_correct = False
                
            feedback = user_session.submit_answer(next_q['id'], is_correct)
            print(f"-> Answer: {is_correct}. {feedback}")
        else:
            print("\nQuiz complete for this topic/level!")
            break

    print("\n--- Summary ---")
    print(user_session.get_performance_summary())