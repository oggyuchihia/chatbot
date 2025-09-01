import nltk 
from nltk.chat.util import Chat,reflections

reflections={
"i am" : "you are",
"i was" : "you were",
"i" : "you",
"i'm" : "you are",
"i'd" : "you would",
"i've" : "you have",
"i'll" : "you will",
"my" : "your",
"you are" : "I am",
"you were" : "I was",
"you've" : "I have",
"you'll" : "I will",
"your" : "my",
"yours" : "mine",
"you" : "me",
"me" : "you"
}

pairs=[
    [
        r"How are you?",
        ["i am fine wht about you"]
    ],
    [
        r"What is your name",
        ["My name is jarvis,nice to meet u"] 
    ],
    [
        r"Where are u from?",
        ["i m from your software machine"]
    ],
    [
        r"What is your favourite food",
        ["My favourite food is noodles"]
    ]
]

def mychat():
    print("hi i m a chatbot at your service")
    chatbot=Chat(pairs,reflections)
    chatbot.converse()

if __name__=="__main__":
    mychat()