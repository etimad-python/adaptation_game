An interactive educational Python game built with the 'turtle' module for **4th-grade Science students** (based on the Egyptian curriculum unit on animal adaptation)
The game helps students visually connect different habitats (desert, arctic, forest)with structural and behavioral adaptation of animal. for every correct answer, the background color changes to match the habitat, the score increase, and the character moves closer to safety.
##  Project Structure (OOP)
- 'main.py': Controls the main game loop, habitat questions (structured as a list of dictionaries) dynamic background colors, and user input validation.
- 'animal.py': Defines the 'Animal' class responsible for creating the turtle character and handling its movement
- 'scoreboard.py':Inherits from the 'Turtle' class ('super()')to display and update the player's score and final results.
