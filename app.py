from flask import Flask, jsonify        #we import Flask and jsonify from flask library
import json			         #Import jason from standard python library

app = Flask(__name__)	        #create a Flask object and store it in variable “app” 

@app.route("/")		       #flask function for route /
def home():			       #we define a function to return something
    return "Hello, Flask!"

@app.route("/api")
def api():			     		#another function for route /api
    with open("data.json", "r") as file:		#open json file, give it variable named “file” 
        data = json.load(file)			#loads json & convert to python data in variable
    return jsonify(data)				#jsonify again converts python data to json

if __name__=="__main__":		#execute when run directly, python considers it main
    app.run()				#flask function for running the flask server
