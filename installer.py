import os
command = 'pyinstaller --icon="logo.ico" --name="Rock, paper and Scissors" --onefile --add-data "img;img" --add-data "logo.ico;." --noconsole game.py'
os.system(command)