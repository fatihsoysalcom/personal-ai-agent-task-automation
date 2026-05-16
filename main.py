import datetime

class HermesAgent:
    def __init__(self, name="Hermes"):
        self.name = name
        # Agent's internal state for user preferences and context
        self.preferences = {
            "work_start_time": "09:00",
            "work_end_time": "17:00",
            "break_interval_hours": 2,
            "preferred_learning_topic": "AI Ethics",
            "meeting_duration_minutes": 30
        }
        self.last_break_time = None
        print(f"{self.name} Agent initialized. Ready to assist.")

    # Simulates the agent learning or being configured with user preferences
    # This illustrates the 'learning routines, preferences, and goals' aspect.
    def learn_preference(self, key, value):
        if key in self.preferences:
            self.preferences[key] = value
            print(f"  > Learned/Updated preference: {key} = {value}")
        else:
            print(f"  > Cannot learn unknown preference: {key}")

    # Simulates the agent proactively performing tasks based on context (simulated time)
    # This demonstrates 'proactive decisions' and 'autonomous task execution'.
    def perform_daily_check(self, current_time_str):
        print(f"\n[{current_time_str}] {self.name} Agent performing daily check...")
        current_time = datetime.datetime.strptime(current_time_str, "%H:%M").time()
        work_start = datetime.datetime.strptime(self.preferences["work_start_time"], "%H:%M").time()
        work_end = datetime.datetime.strptime(self.preferences["work_end_time"], "%H:%M").time()

        if not (work_start <= current_time <= work_end):
            print("  > Outside working hours. Resting.")
            return

        # Proactive decision making based on time and learned preferences
        if current_time == work_start:
            self._check_emails() # Automated task
            self.last_break_time = datetime.datetime.strptime(current_time_str, "%H:%M")
        elif current_time.hour % self.preferences["break_interval_hours"] == 0 and self.last_break_time:
            # Check if enough time has passed since last break based on preference
            time_since_last_break = datetime.datetime.strptime(current_time_str, "%H:%M") - self.last_break_time
            if time_since_last_break.total_seconds() / 3600 >= self.preferences["break_interval_hours"]:
                self._suggest_break() # Automated task
                self.last_break_time = datetime.datetime.strptime(current_time_str, "%H:%M")
        elif current_time.hour == 11: # Example: A fixed time for a specific task
            self._schedule_meeting("Project Sync", "11:30") # Automated task
        elif current_time.hour == 15: # Example: Another fixed time for a different task
            self._suggest_learning() # Automated task
        else:
            print("  > No specific proactive task identified for this time.")

    # --- Simulated Tasks (representing 'complex tasks autonomously executed') ---
    def _check_emails(self):
        print("  > Task: Checking for urgent emails...")
        print("    - Found 2 new emails. Flagging one from 'Manager' for immediate review.")

    def _schedule_meeting(self, topic, time_str):
        print(f"  > Task: Scheduling a {self.preferences['meeting_duration_minutes']} min meeting for '{topic}' at {time_str}...")
        print(f"    - Meeting scheduled with relevant team members for {time_str}.")

    def _suggest_break(self):
        print("  > Task: It's been a while. Suggesting a short break to recharge.")
        print("    - Perhaps a 15-minute walk or some stretching?")

    def _suggest_learning(self):
        print(f"  > Task: Suggesting learning content based on preference: '{self.preferences['preferred_learning_topic']}'.")
        print(f"    - Found an article: 'The Future of {self.preferences['preferred_learning_topic']} in Enterprise'.")

# --- Main execution --- 
if __name__ == "__main__":
    my_hermes = HermesAgent("MyPersonalAI")

    # Simulate the agent learning/setting preferences from the user
    my_hermes.learn_preference("preferred_learning_topic", "Quantum Computing")
    my_hermes.learn_preference("break_interval_hours", 3)
    my_hermes.learn_preference("work_end_time", "18:00")

    # Simulate the agent's proactive checks throughout a day at different times
    print("\n--- Simulating a day with Hermes Agent ---")
    my_hermes.perform_daily_check("08:30") # Before work hours
    my_hermes.perform_daily_check("09:00") # Start of work day - checks emails
    my_hermes.perform_daily_check("11:00") # Mid-morning - schedules meeting
    my_hermes.perform_daily_check("12:00") # Lunch time (within work hours, no specific task defined for this time)
    my_hermes.perform_daily_check("14:00") # After lunch - suggests break based on new interval
    my_hermes.perform_daily_check("15:00") # Afternoon - suggests learning content
    my_hermes.perform_daily_check("17:00") # Original end of work day, but extended by preference
    my_hermes.perform_daily_check("18:00") # New end of work day
    my_hermes.perform_daily_check("19:00") # After work hours