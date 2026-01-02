# Quizzler

A GUI-based quiz application built with Python that fetches trivia questions and tests your knowledge.

## Features

- Interactive quiz interface with GUI
- Multiple-choice questions
- Real-time score tracking
- HTML-decoded question formatting

## Project Structure

```
quizzler/
├── main.py              # Entry point for the application
├── question_model.py    # Question data model
├── quiz_brain.py        # Core quiz logic and scoring
├── data.py              # Question data source
├── ui.py                # GUI interface
└── images/              # Image assets for the UI
```

## Requirements

- Python 3.7+
- tkinter (usually included with Python)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd quizzler
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate the virtual environment:
   - **Windows:**
     ```bash
     .venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. Install dependencies (if needed):
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python main.py
```

The quiz will launch a GUI window where you can:
- View trivia questions
- Select your answer (True/False)
- Track your score in real-time
- Complete the quiz to see your final score

## How It Works

1. **QuizBrain** - Manages quiz logic, question progression, and score tracking
2. **Question** - Represents individual quiz questions with text and correct answers
3. **QuizInterface** - Provides the graphical interface for user interaction
4. **Data** - Supplies the question bank for the quiz
