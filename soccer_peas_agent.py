import random

class SoccerAgent:
    def __init__(self, name):
        self.name = name
        self.performance_score = 0
        
    def perceive_environment(self):
        """SENSORS: Perceives ball distance and opponent presence"""
        ball_distance = random.randint(0, 50)  # distance in meters
        opponent_nearby = random.choice([True, False])
        at_goal_range = ball_distance < 10
        return ball_distance, opponent_nearby, at_goal_range

    def decide_action(self, ball_distance, opponent_nearby, at_goal_range):
        """DECISION LOGIC: Choosing the best move"""
        if ball_distance > 5:
            return "RUN TO BALL"
        elif at_goal_range and not opponent_nearby:
            return "SHOOT"
        elif opponent_nearby:
            return "PASS"
        else:
            return "DRIBBLE"

    def execute_action(self, action):
        """ACTUATORS: Simulating the physical movement"""
        print(f"Agent {self.name} is performing action: {action}")
        if action == "SHOOT":
            self.performance_score += 10
            print(">> GOAL SCORED! +10 Points")
        elif action == "PASS":
            self.performance_score += 5
            print(">> Successful Pass. +5 Points")

# --- EXECUTION / OUTPUT ---
if __name__ == "__main__":
    player = SoccerAgent("Striker-01")
    print(f"--- Simulation for {player.name} ---\n")

    for minute in range(1, 6):  # Simulate 5 moments in a game
        print(f"Minute {minute}:")
        percepts = player.perceive_environment()
        action = player.decide_action(*percepts)
        player.execute_action(action)
        print(f"Current Performance Score: {player.performance_score}\n")

    print(f"Final Score for {player.name}: {player.performance_score}")