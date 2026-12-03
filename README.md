# Beginner-Level Chatbot for Software Business

A beginner-friendly, rule-based FAQ chatbot written in Python. It answers common questions from visitors and potential clients of a software business using a small JSON knowledge base.

## Features

- Answers questions about services, pricing, project timelines, technologies, maintenance, industries, NDAs, and contact details.
- Stores FAQ content separately in `faq.json`.
- Uses simple keyword matching and a fallback response.
- Runs locally in the terminal; no external packages or API keys are required.

## Tech stack

- Python 3
- JSON
- Python standard library

## Project structure

```text
beginner-level-chatbot-for-software-business/
├── chatbot.py
├── faq.json
├── README.md
├── LICENSE
└── .gitignore
```

## Run locally

```bash
git clone https://github.com/umershahid8901-sup/beginner-level-chatbot-for-software-business.git
cd beginner-level-chatbot-for-software-business
python chatbot.py
```

Ask a question such as `What services do you offer?` or `How long does a project take?`. Type `exit` to end the conversation.

## How it works

1. Loads question-and-answer pairs from `faq.json`.
2. Converts the user's message to lowercase.
3. Checks whether words from a stored FAQ question appear in the message.
4. Returns the associated answer or a fallback message.

## Customize

Add or edit question-and-answer pairs in `faq.json`. Keep the JSON syntax valid.

## Limitations

This is an educational keyword-matching chatbot, not a machine-learning or generative-AI system. It does not understand context or remember previous messages, and a keyword match may not always reflect the user's intent. The contact details in the sample FAQ are project data and should be updated before real-world use.

## License

Distributed under the MIT License. See [LICENSE](LICENSE).
