# Smart System Cleaner


A cross-platform desktop application designed to optimize system performance by cleaning unnecessary files, monitoring storage and memory usage, and providing secure data deletion. Built with a modern, macOS-inspired UI, it offers an intuitive experience for both technical and non-technical users. The project lays the foundation for an AI-powered file system, planned for future iterations.

## Table of Contents
- [Project Overview](#project-overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [Future Scope](#future-scope)
- [License](#license)
- [Contact](#contact)

## Project Overview
Modern computing devices often accumulate redundant files and inefficiently managed storage, leading to degraded performance. The Smart System Cleaner addresses this by providing tools to clean temporary and duplicate files, monitor system resources, and securely delete sensitive data. The application is cross-platform, running seamlessly on Windows and macOS, with a user-friendly interface inspired by Apple's clean design aesthetic. While the current implementation focuses on memory management, the project is designed to evolve into an AI-driven file organization system.

## Features
- **Temporary File Cleanup**: Scans and safely deletes temporary files from system directories (`C:\Windows\Temp` on Windows, `/tmp` on macOS) to free up storage.
- **Duplicate File Detection**: Identifies duplicate files in user-selected directories using MD5 hashing, with options to safely delete them to the recycle bin/trash.
- **Storage Monitoring**: Displays real-time disk usage (total, used, free) with a breakdown by category (System, Users, Apps, Other) and a bar graph visualization.
- **Memory Monitoring**: Shows real-time RAM and swap memory usage, along with a list of the top 5 memory-consuming processes and a pie chart.
- **Deep Cleaning**: Securely deletes files or folders by overwriting them multiple times with random data, ensuring unrecoverable erasure.
- **Modern UI**: Apple-inspired interface with a clean, minimalistic design, featuring smooth interactions, progress indicators, and responsive graphs.
- **Performance Optimized**: Uses multithreading for heavy operations and caching for efficient resource monitoring, ensuring a lag-free experience.
- **Cross-Platform**: Compatible with Windows and macOS, with platform-specific paths and behaviors.

## Installation
### Prerequisites
- Python 3.8 or higher
- Required Python libraries: `psutil`, `send2trash`, `matplotlib`, `Pillow`

### Steps
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/smart-system-cleaner.git
   cd smart-system-cleaner
   ```
2. Install dependencies:
   ```bash
   pip install psutil send2trash matplotlib Pillow
   ```
3. Run the application:
   ```bash
   python main.py
   ```

**Note**: On macOS, ensure Tkinter is installed (usually included with Python). On Windows, some temporary file deletions may require administrative privileges.

## Usage
1. Launch the application with `python main.py`.
2. Navigate through the tabs:
   - **Cleanup Tab**: 
     - Click "Scan" to check temporary file sizes, then "Delete" to move them to the recycle bin/trash.
     - Use "Browse" to select a directory, "Scan" to find duplicates, and "Delete Selected" to remove them.
   - **Storage Tab**: View real-time disk usage and a categorized breakdown (System, Users, Apps, Other) with a bar graph.
   - **Memory Tab**: Monitor RAM and swap usage, view top memory-consuming processes, and see a pie chart of memory distribution.
   - **Deep Clean Tab**: Select a file or folder, then click "Start Deep Clean" to securely erase it with multiple overwrites.
3. Follow on-screen prompts for confirmations and progress updates.

## Project Structure
The project is modular, split into multiple files for maintainability:

```
smart-system-cleaner/
├── main.py           # Entry point to launch the application
├── ui.py             # Main window and Apple-inspired UI setup
├── cleanup.py        # Temporary and duplicate file management
├── storage.py        # Storage monitoring and category visualization
├── memory.py         # Memory usage and process monitoring
├── deep_clean.py     # Secure file/folder deletion
├── utils.py          # Utility functions (e.g., secure deletion)
└── README.md         # Project documentation
```

## Contributing
We welcome contributions to enhance the Smart System Cleaner! To contribute:
1. Fork the repository.
2. Create a new branch (`git checkout -b feature/your-feature`).
3. Make your changes and commit (`git commit -m "Add your feature"`).
4. Push to your branch (`git push origin feature/your-feature`).
5. Open a pull request with a detailed description of your changes.

Please ensure your code follows the project's style (PEP 8) and includes appropriate tests.

## Future Scope
- **AI-Powered File Assistant**: Integrate AI for intelligent file categorization, summarization, and contextual search.
- **On-Device Indexing**: Implement lightweight models for natural language-based file queries.
- **Voice and Text Search**: Add seamless interaction for file retrieval.
- **Predictive Organization**: Analyze user behavior to suggest file organization strategies.
- **Enhanced Visualizations**: Add more detailed graphs and real-time analytics.
- **Cross-Platform Expansion**: Support additional operating systems like Linux.


---

Thank you for exploring the Smart System Cleaner! We hope it helps keep your system optimized and sets the stage for smarter file management in the future.