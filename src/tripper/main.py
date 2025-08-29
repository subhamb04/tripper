#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from tripper.crew import Tripper

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

user_preference = """
    I am a lazy person, who seldom likes to travel. I always think of how vast the universe is. I gaze at the sky sometimes thinking
    about astrophysics a lot. I like science and staffs and also historical stories. I am not much of an admirer of creativity and art.
    I want to travel somewhere which would give me a true sense of eho I am and what I am in this vast universe.
"""

home_town = "Kolkata, West Bengal, India"



def run():
    """
    Run the crew.
    """
    inputs = {
        'user_preference': user_preference,
        'home_town': home_town
    }
    
    try:
        Tripper().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

if __name__ == "__main__":
    run()