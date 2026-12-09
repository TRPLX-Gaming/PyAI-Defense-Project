from interface import interact_with_ai
from utils import flush

# global vars
flag = True
username = 'Guest'

def start(*, mode: int = 0):
  global flag
  global username
  
  while flag:
    if mode == 0:
      print('Welcome to my terminal based AI program\n')
      new_username = input('What would you want to be called?\n\nYour username: ').strip()
      
      if len(new_username) >= 2:
        username = new_username
      
      flush()
      start(mode=1)
      
    elif mode == 1:
      # flush()
      print('\n\n')
      
      print('You can type in "exit" as your prompt to end the program')
      user_prompt = input('Your prompt to AI: ').strip()
      
      if user_prompt.lower() == 'exit':
        ai_response = interact_with_ai(prompt='goodbye')
        if isinstance(ai_response,dict):
          print(f'\nAI: {ai_response['clean']}')
          
        if not ai_response:
          print('AI: Goodbye for now...')
          
        flag = False
        break
      
      print(f'{username}: {user_prompt}\n')
      ai_response = interact_with_ai(prompt=user_prompt)
      
      if isinstance(ai_response,dict):
        print(f'AI: {ai_response['clean']}')
        
      if not ai_response:
        print('AI: Something went wrong')
        
      start(mode=1)
      
    
    


if __name__ == '__main__':
  start()