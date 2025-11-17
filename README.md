# Quick README template @"
# ShopLens AI Service

AI-powered product recognition using Google Gemini API.

## Quick Start

1. Install dependencies:
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

2. Configure environment:
   \`\`\`bash
   cp .env.example .env
   # Edit .env and add your GEMINI_API_KEY
   \`\`\`

3. Run server:
   \`\`\`bash
   python app.py
   \`\`\`

## API Endpoint

POST /api/search
- Upload image
- Returns products + shops as JSON

See INTEGRATION.md for full documentation.
"@ | Out-File -FilePath README.md -Encoding utf8
