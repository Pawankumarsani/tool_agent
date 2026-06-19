import requests

def calculate(expression):
    try:
        result = eval(expression)
        return result
    except Exception as e:
        return f"error: {e}"

def weather(keyword):
    url=f"https://wttr.in/{keyword}?format=3"
    
    response = requests.get(url)
    return response.text

