# Undo-Redo-Text-Editor
DSA Mini Project - Undo Redo Text Editor Using Stack
# Undo-Redo Text Editor Using Stack

## DSA Mini Project

**Project Title:** Simulate an Undo-Redo Feature for Text Editor Using Stack

**Programming Language:** Python

**GUI Library:** Tkinter

**Data Structure Used:** Stack

## About the Project
This project is a simple text editor developed using Python and Tkinter. It demonstrates the working of Undo and Redo operations using the Stack data structure.

The Undo operation reverses the last action, while the Redo operation restores the previously undone action.

## Features
- Write and edit text.
- Undo the last action.
- Redo the undone action.
- Save text files.
- Open existing text files.
- Clear all text.
- Display Undo and Redo stack history.

## Data Structure Used
**Stack (LIFO – Last In, First Out)**

Two stacks are used:
1. **Undo Stack:** Stores previous text states.
2. **Redo Stack:** Stores undone text states.

## Algorithm
1. Start the application.
2. Enter text in the editor.
3. Save the current state in the Undo Stack.
4. When Undo is clicked, restore the previous state.
5. Store the undone state in the Redo Stack.
6. When Redo is clicked, restore the undone state.
7. Continue editing and performing operations.
8. Stop.

## How to Run the Project
1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run the following command:

```bash
python main.py
```

## Technologies Used
- Python
- Tkinter
- Stack Data Structure

## Project Team
**Group Members:** 4

**Subject:** Data Structures and Algorithms (DSA)

**Subject Code:** PCC-CS301

**Teacher:** Mrs. Sudipta Maity Sahu

## Conclusion
This project demonstrates the practical implementation of the Stack data structure through Undo and Redo operations in a text editor.
