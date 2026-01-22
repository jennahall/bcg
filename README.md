# ChatGPT Article Writer

This project uses the ChatGPT API and premade data files to write content marketing articles

Please add your Open AI organization ID and API key to the .env.example file and rename it to .env before running this program


Checklist:

1. Check model
    
    Go to chat_gpt tab, line 83, and make sure you’re using the correct model. Code should either be:
   ```
   "model": "gpt-3.5-turbo-1106",
   "model": "gpt-4-0125-preview",
   ```
2. Check post_author

    Go to constants tab, line 67. If you want to use authors, keep the line the same. If you don’t want to assign authors, change the line to an empty string:

   ```
   post_author = assign_agent_author('')
   ```


3. Prompts

    Go to constants tab and comment out/ add any prompts you need


4. Sources

   Make sure you have cities/data either in:
    
   guide_sources folder 
   
   sources folder
    
   CITIES variable (constants tab, line 20)
