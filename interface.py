import os
import httpx
from dotenv import load_dotenv

load_dotenv()

API_URL = 'https://api.groq.com/openai/v1/chat/completions'
API_KEY = os.getenv('API_KEY')

print(API_KEY)

def interact_with_ai(*, prompt) -> dict:
  try:
    
    auth_headers = {
      'Authorization': f'Bearer {API_KEY}',
      'Content-Type': 'application/json'
    }
    
    payload = {
      'model': 'qwen/qwen3.8-27b',
      'messages': [
        {
          'role': 'system',
          'content': 'always reply in a happy and nerdy tone. No markdown format just text and emojis if available. Always give summarized replies'
        },
        {
          'role': 'user',
          'content': f'{prompt}'
        }  
      ],
      'max_completion_tokens': 500,
      'reasoning_effort': None
    }
    
    with httpx.Client() as client:
      response = client.post(
        API_URL,
        headers=auth_headers,
        json=payload
      )
      
      response.raise_for_status()
      
      res_data = response.json()['choices'][0]['message']['content']
      
      return {
        'raw': response.json(),
        'clean': res_data
      }
      
  except httpx.HTTPStatusError as e:
    print(f'Groq API returned HTTP {e.response.status_code}.\n{e}')
    return None 
    
  except httpx.RequestError as e:
    print(f'Network error or invalid payload passed.\n{e}')
    return None 