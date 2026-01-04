from pyscript import document 
import js

def Club(event):
    try:
        club = document.getElementById("club").value

        club_info = {
            "Robotics Club": {
            "description": "Design and program robots",
            "meeting_day": "Tuesday",
            "members": 18,
            "category": "Academic",
            "advisor": "Mr. Santos"
            },
            "Science Club": {
            "description": "Conduct experiments",
            "meeting_day": "Wednesday",
            "members": 22,
            "category": "Academic",
            "advisor": "Ms. Reyes"
            },
            "Art Club": {
            "description": "Create artworks",
            "meeting_day": "Thursday",
            "members": 15,
            "category": "Cultural",
            "advisor": "Ms. Cruz"
            },      
            "Communication Arts Club": {
            "description": "Develop speaking, writing, and media skills",
            "meeting_day": "Monday",
            "members": 20,
            "category": "Academic",
            "advisor": "Ms. Garcia"
            },
            "Social Science Club": {
            "description": "Explore society, culture, and current events",
            "meeting_day": "Tuesday",
            "members": 18,
            "category": "Academic",
            "advisor": "Mr. Mendoza"
            },
            "Glee Club": {
            "description": "Practice singing and group performances",
            "meeting_day": "Friday",
            "members": 25,
            "category": "Cultural",
            "advisor": "Mrs. Villanueva"
            },
            "Math Club": {
            "description": "Solve challenging math problems",
            "meeting_day": "Monday",
            "members": 16,
            "category": "Academic",
            "advisor": "Mr. Torres"
            },
            "Debate Club": {
            "description": "Practice argumentation and public speaking",
            "meeting_day": "Wednesday",
            "members": 18,
            "category": "Academic",
            "advisor": "Mr. Flores"
            },
            "Drama Club": {
            "description": "Act and perform in stage productions",
            "meeting_day": "Thursday",
            "members": 20,
            "category": "Cultural",
            "advisor": "Ms. Navarro"
            },
            "Music Club": {
            "description": "Learn instruments and music theory",
            "meeting_day": "Tuesday",
            "members": 22,
            "category": "Cultural",
            "advisor": "Mr. Ramos"
            },
            "Environmental Club": {
            "description": "Promote environmental awareness and action",
            "meeting_day": "Friday",
            "members": 15,
            "category": "Academic",
            "advisor": "Ms. Del Rosario"
            },
            "Photography Club": {
            "description": "Capture and edit creative photographs",
            "meeting_day": "Wednesday",
            "members": 14,
            "category": "Cultural",
            "advisor": "Mr. Bautista"
            },
            "Coding Club": {
            "description": "Learn programming and build projects",
            "meeting_day": "Monday",
            "members": 19,
            "category": "Academic",
            "advisor": "Mr. Aquino"
            },
            "Entrepreneurship Club": {
            "description": "Develop business ideas and leadership skills",
            "meeting_day": "Thursday",
            "members": 17,
            "category": "Academic",
            "advisor": "Ms. Lim"
            },
            "Literary Club": {
            "description": "Read, write, and discuss literary works",
            "meeting_day": "Tuesday",
            "members": 13,
            "category": "Cultural",
            "advisor": "Mrs. Perez"
            },
            "Sports Club": {
            "description": "Train and participate in athletic activities",
            "meeting_day": "Friday",
            "members": 24,
            "category": "Sports",
            "advisor": "Mr. Dela Cruz"
            },
            "Journalism Club": {
            "description": "Write and report school news",
            "meeting_day": "Wednesday",
            "members": 12,
            "category": "Academic",
            "advisor": "Ms. Santiago"
            },
            "Film Club": {
            "description": "Watch, analyze, and create films",
            "meeting_day": "Thursday",
            "members": 16,
            "category": "Cultural",
            "advisor": "Mr. Padilla"
            }
        }

        if club in club_info:
            info = f"""{club}<br>
            Description: {club_info[club]['description']}<br>
            Meeting Day: {club_info[club]['meeting_day']}<br>
            Members: {club_info[club]['members']}<br>
            Category: {club_info[club]['category']}<br>
            Advisor: {club_info[club]['advisor']}"""
        else:
            info = "Please select a club."

        result_element = document.getElementById("result")
        result_element.style.display = "block"
        result_element.innerHTML = info

    except Exception as e:
        document.getElementById("result").innerText = f"An error occurred: {e}"