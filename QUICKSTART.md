# Quick Start Guide

Get the Medical Note Formatter running in 5 minutes!

## Step 1: Backend Setup (2 minutes)

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Edit .env and add at least one API key
# For example, add your Anthropic API key:
# ANTHROPIC_API_KEY=sk-ant-your-key-here

# Start the backend server
uvicorn app.main:app --reload --port 8000
```

Keep this terminal window open. The backend should now be running at `http://localhost:8000`

## Step 2: Frontend Setup (2 minutes)

Open a **new terminal window**:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

Keep this terminal window open. The frontend should now be running at `http://localhost:5173`

## Step 3: Configure Provider (1 minute)

1. Open your browser to `http://localhost:5173`
2. Click on **Settings** in the navigation
3. Find the provider you have an API key for (e.g., Anthropic)
4. Enter your API key
5. Click **Test Connection** to verify
6. Click **Save Configuration**
7. Check the **Enable this provider** checkbox
8. Click **Set as default** checkbox
9. Click **Save Configuration** again

## Step 4: Generate Your First Note!

1. Click **Generate Note** in the navigation
2. The default template should be pre-selected
3. Your configured provider should be selected
4. Paste some sample medical documentation in the **Current Visit Documentation** field
5. Click **Generate Note**
6. Watch the magic happen!

## Sample Test Data

Here's some sample text you can use to test the system:

```
Patient is a 45-year-old male presenting with complaints of persistent sadness,
loss of interest in activities, and difficulty sleeping for the past 3 months.
He reports decreased appetite and concentration difficulties. Patient has tried
sertraline 50mg daily for 6 weeks with minimal improvement. No history of mania
or psychosis. Denies suicidal ideation. Family history significant for depression
in mother. Patient works as an accountant and reports increased stress at work.
Previously tried cognitive behavioral therapy with moderate benefit. Currently
seeking consultation for treatment-resistant depression options.
```

## Troubleshooting

### Backend won't start
- Make sure you're in the virtual environment (`source venv/bin/activate`)
- Check that all dependencies installed without errors
- Verify Python version is 3.11 or higher: `python --version`

### Frontend won't start
- Make sure you ran `npm install` successfully
- Check Node.js version is 18 or higher: `node --version`
- Try deleting `node_modules` and running `npm install` again

### Can't generate notes
- Verify at least one provider is configured in Settings
- Check that the provider is enabled
- Verify your API key is correct
- Check the browser console (F12) for error messages
- Check the backend terminal for error logs

### Ollama not working
- Make sure Ollama is installed and running: `ollama serve`
- Pull a model: `ollama pull llama2`
- Verify the URL is correct (default: `http://localhost:11434`)

## Next Steps

- Explore the **Templates** page to create custom formatting templates
- Try different providers and models to compare results
- Add historical documentation to provide more context
- Download generated notes for your records

## Getting Help

- Check the main [README.md](README.md) for detailed documentation
- Review API documentation at `http://localhost:8000/docs`
- Look for error messages in browser console (F12) and backend terminal
