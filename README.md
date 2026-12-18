# 🚀 Awesome Python Automation

**A curated collection of production-ready Python scripts to automate your daily tasks**

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

## 📋 Table of Contents

- [What's Inside](#whats-inside)
- [Quick Start](#quick-start)
- [Scripts Categories](#scripts-categories)
- [Installation](#installation)
- [Usage Examples](#usage-examples)
- [Advanced Tools](#advanced-tools)
- [Contributing](#contributing)
- [License](#license)

## ✨ What's Inside

This repository contains **20+ battle-tested Python scripts** that solve real-world automation problems:

✅ **File Management** - Organize, rename, and backup files automatically  
✅ **Web Automation** - Scrape websites, extract data, monitor changes  
✅ **Data Processing** - Clean CSV files, process data, generate reports  
✅ **Email Automation** - Send bulk emails with templates  
✅ **System Tools** - Monitor CPU, RAM, disk usage  
✅ **PDF Tools** - Merge, split, rotate, watermark PDFs  

**All scripts are:**
- 🎯 Production-ready (not just demos)
- 📖 Well-documented with examples
- 🧪 Tested on real use cases
- 🔧 Easy to customize
- 🚀 Ready to use in 5 minutes

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/awesome-python-automation.git
cd awesome-python-automation

# Install dependencies
pip install -r requirements.txt

# Try your first script
python scripts/file_management/auto_organizer.py ~/Downloads
```

That's it! You're ready to automate. 🎉

## 📁 Scripts Categories

### 📂 File Management
| Script | Description | Use Case |
|--------|-------------|----------|
| `auto_organizer.py` | Organize files by type | Clean up Downloads folder |
| `batch_renamer.py` | Rename files with patterns | Standardize file naming |
| `smart_backup.py` | Automated backup with compression | Daily backups |

### 🌐 Web Automation
| Script | Description | Use Case |
|--------|-------------|----------|
| `simple_scraper.py` | Extract data from websites | Price monitoring, data collection |
| `link_checker.py` | Check for broken links | Website maintenance |
| `screenshot_bot.py` | Take automated screenshots | Visual monitoring |

### 📊 Data Processing
| Script | Description | Use Case |
|--------|-------------|----------|
| `csv_cleaner.py` | Clean and preprocess CSV data | Data preparation |
| `excel_reports.py` | Generate Excel reports from data | Business reporting |
| `data_validator.py` | Validate data against rules | Quality assurance |

### 📧 Email Automation
| Script | Description | Use Case |
|--------|-------------|----------|
| `email_sender.py` | Send bulk emails with templates | Marketing campaigns |
| `email_parser.py` | Parse and extract email data | Lead generation |

### 💻 System Tools
| Script | Description | Use Case |
|--------|-------------|----------|
| `system_monitor.py` | Monitor CPU, RAM, disk usage | Server monitoring |
| `log_analyzer.py` | Analyze log files for patterns | Troubleshooting |
| `process_manager.py` | Manage running processes | System administration |

### 📄 PDF Tools
| Script | Description | Use Case |
|--------|-------------|----------|
| `pdf_toolkit.py` | Merge, split, rotate PDFs | Document management |
| `pdf_to_text.py` | Extract text from PDFs | Data extraction |

## 🔧 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Install Dependencies

```bash
# Clone the repository
git clone https://github.com/yourusername/awesome-python-automation.git
cd awesome-python-automation

# Install all dependencies
pip install -r requirements.txt

# Or install specific dependencies for a script
pip install requests beautifulsoup4  # For web scraping
pip install pandas numpy              # For data processing
pip install psutil                    # For system monitoring
```

### Verify Installation

```bash
python -c "import requests; import pandas; import psutil; print('✓ All dependencies installed')"
```

## 💡 Usage Examples

### Example 1: Organize Your Downloads Folder

```python
from scripts.file_management.auto_organizer import FileOrganizer

# Organize files in Downloads folder
organizer = FileOrganizer('~/Downloads')
count = organizer.organize()
print(f"Organized {count} files!")
```

**Result:**
```
Downloads/
├── Images/
│   ├── photo1.jpg
│   └── screenshot.png
├── Documents/
│   ├── report.pdf
│   └── notes.txt
├── Videos/
│   └── tutorial.mp4
└── Archives/
    └── backup.zip
```

### Example 2: Scrape a Website

```python
from scripts.web_automation.simple_scraper import SimpleScraper

# Scrape a website
scraper = SimpleScraper('https://example.com')
data = scraper.scrape_page('https://example.com')

# Save results
scraper.save_to_json(data, 'results.json')
scraper.save_to_csv(data, 'links.csv', 'links')
```

### Example 3: Clean CSV Data

```python
from scripts.data_processing.csv_cleaner import CSV Cleaner

# Clean messy CSV data
cleaner = CSV Cleaner('messy_data.csv')
cleaner.load()
cleaner.remove_duplicates()
cleaner.handle_missing_values(strategy='mean')
cleaner.clean_column_names()
cleaner.save('clean_data.csv')
```

### Example 4: Monitor System Resources

```python
from scripts.system_tools.system_monitor import SystemMonitor

# Monitor system for 1 hour
monitor = SystemMonitor(log_file='system_log.json')
monitor.monitor(interval=5, duration=3600)

# Generate report
report = monitor.generate_report()
print(f"Average CPU: {report['cpu']['avg']:.1f}%")
```

### Example 5: Send Bulk Emails

```python
from scripts.email_automation.email_sender import EmailSender

# Connect to SMTP
sender = EmailSender('smtp.gmail.com', 587, 'your@email.com', 'password')
sender.connect()

# Send personalized emails
sender.send_bulk(
    from_email='your@email.com',
    recipients_file='recipients.csv',
    subject_template='Hello {name}',
    body_template='Dear {name}, welcome to our service!',
    delay=1  # 1 second between emails
)

sender.disconnect()
```

## 🎓 Advanced Tools

Looking for more advanced automation tools? Check out our **Premium Python Automation Masterclass**:

### 📦 What You Get

✅ **50+ Advanced Scripts** - Production-ready scripts for complex tasks  
✅ **Video Tutorials** - Step-by-step walkthroughs  
✅ **Complete Documentation** - Detailed guides and examples  
✅ **Priority Support** - Get help when you need it  
✅ **Lifetime Updates** - New scripts added regularly  

### 🎯 Advanced Scripts Include

- **Multi-threaded Web Scraper** - Scrape 10x faster
- **Database Automation** - Auto-backup, migration, optimization
- **API Integration Toolkit** - Connect to 50+ popular APIs
- **Image Processing Suite** - Batch resize, compress, convert
- **Social Media Automation** - Post, schedule, analyze
- **E-commerce Tools** - Price tracking, inventory management
- **DevOps Automation** - Deployment, monitoring, alerts
- **And much more...**

### 💰 Get the Masterclass

**Special Launch Price: €99** (Regular €199)

👉 [Get Instant Access](https://gilmend.gumroad.com/l/python-masterclass)

*30-day money-back guarantee. No questions asked.*

## 🤝 Contributing

We welcome contributions! Here's how:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Contribution Guidelines

- Follow PEP 8 style guide
- Add docstrings to all functions
- Include usage examples
- Test your code before submitting
- Update documentation if needed

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Inspired by the awesome-list community
- Built with love by Python developers
- Special thanks to all contributors

## 📧 Contact

Have questions? Need help?

- 📧 Email: gilmend97@gmail.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/awesome-python-automation/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/yourusername/awesome-python-automation/discussions)

## ⭐ Star History

If you find this project useful, please consider giving it a star! It helps others discover the project.

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/awesome-python-automation&type=Date)](https://star-history.com/#yourusername/awesome-python-automation)

---

**Made with ❤️ by the Python community**

*P.S. - Don't forget to check out our [Premium Masterclass](https://gilmend.gumroad.com/l/python-masterclass) for 50+ advanced scripts!*
