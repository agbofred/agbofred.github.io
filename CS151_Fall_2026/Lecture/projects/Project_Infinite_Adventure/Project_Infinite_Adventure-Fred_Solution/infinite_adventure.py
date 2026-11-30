######################################################################
# Name:
# Collaborators:
# Section leader's name:
# Generative AI transcript (if any):
# List of extensions (if any):
######################################################################

import json
from notopenai import NotOpenAI
import os
from pgl import GWindow, GImage, GRect

# your instructor should have sent you an api key
CLIENT = NotOpenAI(api_key="your_api_key_here")
STORY_NAME = "starter"
WINDOW_SIZE = 600

def load_story():
    # Open up the file and read in the json data
    with open("data/starter.json") as fh:
        data = json.load(fh)
    story = data.get("scenes")
    return story
    
def print_scene():
    story = load_story()
    scene = story["start"]
    print()
    print(scene.get("text"))
    for i, choice, in enumerate(scene['choices']):
        print(f"{i+1}: {choice['text']}")

def get_valid_choice():
   
    story = load_story()
    scene = story["start"]
    num_choices = len(scene["choices"])
    
    finished = False
    player_prompt = "What do you choose? "
    while not finished:
        choice = input(player_prompt)
        if choice.isdigit() and int(choice) in range(1, num_choices+1):
            # redirect to the new scene
            finished = True
        elif choice == "":
            return None
        else:
            player_prompt = "Please make a valid choice: "
    return int(choice)
            
    print(num_choices)
    # num_choices = len()

def main():
    print("Infinite Adventure")
    # TODO: your code here
    print_scene()
    get_valid_choice()

if __name__ == "__main__":
    main()
