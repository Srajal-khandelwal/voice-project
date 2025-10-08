import webbrowser;
import base64;



import pyttsx3;
engine = pyttsx3.init();



music = {"skyfall" : "https://www.youtube.com/watch?v=DeumyOzKqgI",
          "fairytale" : "https://www.youtube.com/watch?v=1rVY08gRGmA",                   # music dictionary
          "lonely" : "https://www.youtube.com/watch?v=JISlh7et1w4",
          "another love" : "https://www.youtube.com/watch?v=Jkj36B1YuDU"
         };

# open Api
from openai import OpenAI
def apiprocess(command) :
    client = OpenAI(
        api_key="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"  # your key here
    )

    completion = client.chat.completions.create(
        model="gpt-4o-mini",  # Free-tier supported model
        messages=[
            {"role": "user", "content": command}
        ]
    )

    return completion.choices[0].message.content;





def speak(command):
    engine.say(command);
    engine.runAndWait();





# password encoded
encoded_password = "YXNzaXN0YW50";
actual_password = base64.b64decode(encoded_password).decode();



print("enter your password : ");
speak("enter your password : ");

password = input();


while(not actual_password in password):
    print("wrong password !  \n      try again ");
    speak("wrong password !  \n      try again ");
    password = input();



print("you are now login to assistant : ");
speak("you are now login to assistant : ");

print();
print();


while(True):
   
    print("enter your command :    ");
    speak("enter your command :    ");
    command = input();


    if ('youtube'  in command.lower()):
        webbrowser.open("https://youtube.com");
        speak("directing you to youtube");
        
    elif('google' in command.lower()):
        webbrowser.open("https://google.com");
        speak("directing you to google");
        
    elif('chatgpt' in command.lower()):
        webbrowser.open("https://chatgpt.com");
        speak("directing you to chatgpt");
        
    elif('linkedin' in command.lower()):
        webbrowser.open("https://linkedin.com");
        speak("directing you to linkedin");
        
    elif('facebook' in command.lower()) :
        webbrowser.open("https://facebook.com");
        speak("directing you to facebook");
        
    elif('leetcode' in command.lower()):
        webbrowser.open("https://leetcode.com");
        speak("directing you to leetcode");
        
    elif('play' in command.lower()):
        print("enter songs among : skyfall , fairytale , another love , lonely ");
        speak("enter songs among : skyfall , fairytale , another love , lonely ");
        song = input();
        link = music[song];
        webbrowser.open(link);
        speak(f"directing you to {song}");
        
    else:
        print(apiprocess(command));
        speak(apiprocess(command));