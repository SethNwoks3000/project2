# Complete Git Workflow: From Zero to GitHub
Demo Python script for Git workflow demonstration
## Part 1: Setting Up Your Project Locally
"""
### Step 1: Create Project Folder
```bashtenv import load_dotenv
mkdir my_project
cd my_projectts
```
# Load environment variables
### Step 2: Create Virtual Environment
```bash
python -m venv env
``` # Get API key from .env file
    api_key = os.getenv('API_KEY')
### Step 3: Activate Virtual Environment
**Windows:**== Git Demo Project ===")
```bashnt(f"API Key loaded: {api_key}")
env\Scripts\activate
``` # Make a simple API request
**Mac/Linux:**aking API request to GitHub API...")
```bash = 'https://api.github.com'
source env/bin/activate
``` try:
*You should see `(env)` in your terminal*
        data = response.json()
### Step 4: Install Packages
```bash print(f"Status Code: {response.status_code}")
pip install requests python-dotenv{data.get('current_user_url')}")
```     print("\nAPI request successful!")
        
### Step 5: Save Your Dependencies
```bash print(f"Error making API request: {e}")
pip freeze > requirements.txt
```__name__ == "__main__":
    main()### Step 6: Create Your FilesCreate these files in your project:- `main.py` (your Python code)- `.env` (your secrets - API keys, passwords)- `.gitignore` (tells Git what NOT to upload)**Example .env:**```API_KEY=my_secret_key_123```**Example .gitignore:**```env/.env__pycache__/*.pyc```---## Part 2: Initialize Git (Make Your Folder a Git Repository)### Step 7: Initialize Git```bashgit init```*This creates a hidden `.git` folder - your project is now a repository*### Step 8: Check Status```bashgit status```*Shows you what files Git sees (untracked files in red)***IMPORTANT:** Notice `.env` should NOT appear if your `.gitignore` is working!---## Part 3: Your First Commit (Save a Snapshot)### Step 9: Stage Your Files```bashgit add .```*The dot (.) means "add everything"*Or add specific files:```bashgit add main.pygit add requirements.txt```### Step 10: Check What's Staged```bashgit status```*Files turn green - they're ready to commit*### Step 11: Commit (Save the Snapshot)```bashgit commit -m "Initial commit - added main.py and requirements"```*The message describes what you did*---## Part 4: Connect to GitHub### Step 12: Create a Repository on GitHub1. Go to https://github.com2. Click the `+` button (top right)3. Click "New repository"4. Name it: `my_project`5. **DO NOT** initialize with README (your local repo already exists)6. Click "Create repository"### Step 13: Link Your Local Repo to GitHub```bashgit remote add origin https://github.com/YOUR_USERNAME/my_project.git```*Replace `YOUR_USERNAME` with your actual GitHub username*### Step 14: Rename Branch to Main (if needed)```bashgit branch -M main```### Step 15: Push to GitHub (Upload Your Code)```bashgit push -u origin main```*The `-u` flag sets up tracking (you only need it the first time)*---## Part 5: Making Changes and Pushing Again### Step 16: Edit Your CodeMake changes to `main.py` or any file### Step 17: Check What Changed```bashgit status```*Modified files appear in red*### Step 18: Stage the Changes```bashgit add .```### Step 19: Commit the Changes```bashgit commit -m "Fixed bug in API request"```### Step 20: Push to GitHub```bashgit push```*No need for `-u origin main` anymore - it remembers*---## Part 6: Verify on GitHub### Step 21: Check GitHub1. Go to your repository on GitHub2. Verify your files are there3. **CRITICALLY IMPORTANT:** Verify `.env` is NOT there!---## Common Commands Reference| Command | What It Does ||---------|-------------|| `git status` | Shows what's changed || `git add .` | Stages all changes || `git commit -m "message"` | Saves a snapshot with a message || `git push` | Uploads to GitHub || `git log` | Shows commit history || `git diff` | Shows exact changes made |---## The Critical Rule**NEVER push `.env` files to GitHub!**Always create `.gitignore` BEFORE your first commit, and always include:```.envenv/```---## Summary: The Daily Workflow1. Make changes to your code2. `git add .`3. `git commit -m "description of changes"`4. `git push`That's it. Repeat forever.

# Demo: main.py + .env (not meant to run)

This notebook contains the demo script (main.py) and an example `.env`. You said you don't plan to run it — the cells are provided for reading / presentation only.

## .env (example)
Create a file named `.env` in the project root with the following contents (do not commit real secrets):

```text
API_KEY=test123
DB_PASS=abc123
```

## main.py (demo script)
Below is the script converted into a notebook code cell for reference.
```python
"""
Demo Python script for Git workflow demonstration
6th Contact Session - Git & GitHub
"""

from dotenv import load_dotenv
import os
import requests

# Load environment variables
load_dotenv()

def main():
    # Get API key from .env file
    api_key = os.getenv('API_KEY')
    
    print("--- Git Demo Project ---")
    print(f"API Key loaded: {api_key}")
    
    # Make a simple API request
    print("\nMaking API request to GitHub API...")
    url = 'https://api.github.com'
    
    try:
        response = requests.get(url)
        data = response.json()
        
        print(f"Status Code: {response.status_code}")
        print(f"Current User URL: {data.get('current_user_url')}")
        print("\nAPI request successful!")
        
    except Exception as e:
        print(f"Error making API request: {e}")

if __name__ == "__main__":
    main()
```

## Notes
- This notebook is for presentation/teaching only. If you later want to run code inside the notebook, install packages in the kernel's environment and switch the kernel to that venv.
- Reminder: never commit real secrets in `.env` to version control.