AI CHATBOT USING RASA AND FLASK:

⦁	Project overview:
                       This project is an AI-powered chatbot developed using Rasa for Natural Language Understanding (NLU) and Flask for backend and UI integration.
			The chatbot is capable of understanding user intents and generating appropriate responses through a web-based interface.This project was built as a hands-on learning implementation, focusing on real-world challenges such as environment setup, server communication, and UI-to-bot integration.

⦁	Objectives:
->To understand how Rasa NLU and Core work internally

->To integrate a Rasa chatbot with a Flask web application

->To design a simple chatbot UI

->To handle real-time user queries using REST APIs
   
⦁	Technologies used:
->Python 3.9

->Rasa Framework

->Flask

->HTML, CSS, JavaScript

->Git & GitHub

->VS Code

⦁	project structure:


  my_chatbot/
│
├── actions/              
├── data/                 
├── models/               
├── static/               
├── templates/            
├── app.py                
├── domain.yml            
├── config.yml            
├── endpoints.yml         
├── credentials.yml       
├── README.md             


⦁	Working:
 ->User sends a message through the web UI

 ->Flask captures the input and sends it to the Rasa REST API

 ->Rasa processes the intent and predicts a response

 ->Flask receives the response and displays it on the UI

⦁	Steps:
 ->Activate Virtual Environment: chatbot_env\Scripts\activate
 ->Start RASA Server: rasa run --enable-api --cors "*"
 ->Start Flask Application: python app.py
 -> Open Browser: http://127.0.0.1:5000

⦁	Author: Shridhar
           AI Chatbot project using Rasa and Flask 
              					    