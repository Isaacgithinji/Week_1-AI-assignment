# 🤖 Cryptocurrency Advisor Chatbot

> **Your First AI-Powered Financial Sidekick!** 💼

An intelligent rule-based chatbot that analyzes cryptocurrency data and provides investment recommendations based on profitability trends and sustainability factors.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Educational-yellow.svg)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Cryptocurrency Data](#cryptocurrency-data)
- [Analysis Methodology](#analysis-methodology)
- [Example Output](#example-output)
- [Extending the Project](#extending-the-project)
- [Educational Objectives](#educational-objectives)
- [Disclaimer](#disclaimer)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

This project is a **Week 1 assignment** for learning AI-driven decision-making and conversational logic. The chatbot analyzes five popular cryptocurrencies using predefined metrics and provides actionable investment advice.

### What Makes This Special?

- ✅ **Beginner-Friendly**: Pure Python with simple if-else logic
- ✅ **Educational Focus**: Learn AI concepts without complexity
- ✅ **Real-World Application**: Practical financial analysis
- ✅ **Interactive**: Conversational interface for better engagement

---

## 🚀 Features

### Core Functionality

- **📊 Individual Crypto Analysis**
  - Detailed profitability metrics (7-day and 30-day trends)
  - Sustainability scoring (energy efficiency, project viability)
  - Smart buy/sell/hold recommendations
  - Volatility warnings

- **🔍 Comparative Analysis**
  - Side-by-side comparison of all cryptocurrencies
  - Ranked by combined profitability and sustainability score
  - Quick identification of top picks

- **💬 Conversational Interface**
  - Personalized greetings
  - Easy-to-navigate menu system
  - User-friendly prompts
  - Clear, formatted output

- **📈 Data Visualization**
  - Tabular comparison view
  - Color-coded indicators
  - Emoji-enhanced readability

---

## 💻 Installation

### Prerequisites

- Python 3.7 or higher
- No external libraries required (uses only Python standard library)

### Setup

1. **Clone or Download the Repository**
   ```bash
   git clone https://github.com/yourusername/crypto-advisor-bot.git
   cd crypto-advisor-bot
   ```

2. **Run the Script**
   ```bash
   python crypto_advisor_bot.py
   ```

### Alternative Platforms

- **Google Colab**: Upload the `.py` file and run in a notebook
- **Jupyter Notebook**: Open and execute cell by cell
- **Replit**: Create a new Python repl and paste the code
- **VS Code**: Open the file and run with Python extension

---

## 🎮 Usage

### Starting the Bot

```bash
python crypto_advisor_bot.py
```

### Main Menu Options

After the welcome screen, you'll see four options:

1. **Analyze a Specific Cryptocurrency**
   - Enter the name or number of the crypto
   - Receive detailed analysis and recommendation

2. **Compare All Cryptocurrencies**
   - View ranked comparison table
   - See top pick highlighted

3. **View Available Cryptocurrencies**
   - Quick reference list with current prices
   - All supported cryptos at a glance

4. **Exit**
   - Graceful shutdown with goodbye message

### Sample Interaction

```
🤖 CRYPTOCURRENCY ADVISOR CHATBOT
==================================================

Hello! I'm your AI-powered financial sidekick! 💼

What's your name? Alex

Nice to meet you, Alex! 👋

What would you like to do?
1. Analyze a specific cryptocurrency
2. Compare all cryptocurrencies
3. View available cryptocurrencies
4. Exit

Enter your choice (1-4): 1

Available cryptocurrencies:
1. Bitcoin (BTC)
2. Ethereum (ETH)
3. Cardano (ADA)
4. Solana (SOL)
5. Dogecoin (DOGE)

Enter cryptocurrency name or number: 2
```

---

## 🧠 How It Works

### Architecture

The chatbot uses a **rule-based decision system** with three main components:

```
┌─────────────────────────────────────────┐
│         CryptoAdvisorBot Class          │
├─────────────────────────────────────────┤
│                                         │
│  ┌──────────────────────────────────┐  │
│  │   Profitability Calculator       │  │
│  │   - 7-day price change %         │  │
│  │   - 30-day price change %        │  │
│  └──────────────────────────────────┘  │
│                                         │
│  ┌──────────────────────────────────┐  │
│  │   Sustainability Analyzer        │  │
│  │   - Energy efficiency score      │  │
│  │   - Project viability score      │  │
│  │   - Market cap score             │  │
│  └──────────────────────────────────┘  │
│                                         │
│  ┌──────────────────────────────────┐  │
│  │   Recommendation Engine          │  │
│  │   - Combine metrics              │  │
│  │   - Apply decision rules         │  │
│  │   - Generate advice              │  │
│  └──────────────────────────────────┘  │
│                                         │
└─────────────────────────────────────────┘
```

---

## 💾 Cryptocurrency Data

The bot analyzes five cryptocurrencies with predefined data:

| Crypto    | Symbol | Current Price | Energy Efficiency | Project Viability | Volatility   |
|-----------|--------|---------------|-------------------|-------------------|--------------|
| Bitcoin   | BTC    | $45,000       | Low               | Excellent         | Medium       |
| Ethereum  | ETH    | $3,000        | Medium            | Excellent         | Medium       |
| Cardano   | ADA    | $0.50         | High              | Good              | High         |
| Solana    | SOL    | $100          | High              | Good              | Very High    |
| Dogecoin  | DOGE   | $0.08         | Low               | Poor              | Very High    |

### Data Structure

```python
{
    "Cryptocurrency_Name": {
        "symbol": "ABC",
        "current_price": 1000,
        "price_7d_ago": 950,
        "price_30d_ago": 900,
        "energy_efficiency": "High/Medium/Low",
        "market_cap": "Very High/High/Medium",
        "project_viability": "Excellent/Good/Poor",
        "volatility": "Very High/High/Medium/Low"
    }
}
```

---

## 📊 Analysis Methodology

### Profitability Calculation

**7-Day Change:**
```
Change% = ((Current Price - Price 7 Days Ago) / Price 7 Days Ago) × 100
```

**30-Day Change:**
```
Change% = ((Current Price - Price 30 Days Ago) / Price 30 Days Ago) × 100
```

**Profitability Rating:**
- 🟢 **HIGH**: 7-day change > 5% AND 30-day change > 10%
- 🟡 **MEDIUM**: Both changes are positive
- 🔴 **LOW**: 7-day change < -5% OR 30-day change < -10%

### Sustainability Scoring (Max: 8 points)

| Factor              | Excellent/High | Good/Medium | Poor/Low |
|---------------------|----------------|-------------|----------|
| Energy Efficiency   | 3 points       | 2 points    | 1 point  |
| Project Viability   | 3 points       | 2 points    | 1 point  |
| Market Cap          | 2 points       | 1 point     | 0 points |

### Recommendation Logic

```
IF profitability == HIGH AND sustainability >= 6:
    ⭐⭐⭐ STRONG BUY

ELSE IF profitability == HIGH OR sustainability >= 6:
    ⭐⭐ MODERATE BUY

ELSE IF profitability == MEDIUM AND sustainability >= 4:
    ⭐ HOLD/WATCH

ELSE:
    ⚠️ AVOID/SELL
```

### Comparison Score

```
Combined Score = (30-day change × 0.4) + (sustainability score × 5)
```

This weighs both short-term momentum and long-term sustainability.

---

## 📸 Example Output

### Individual Analysis

```
============================================================
📊 ANALYSIS: Ethereum (ETH)
============================================================

💰 Current Price: $3,000.00
📈 7-Day Change: +5.26%
📈 30-Day Change: +11.11%
⚡ Volatility: Medium

🎯 PROFITABILITY ANALYSIS:
   🟢 Strong upward trend - High profitability potential

♻️ SUSTAINABILITY SCORE: 7/8
   ⚠️ Medium energy efficiency
   ✅ Excellent project viability
   ✅ Very high market cap (stable)

💡 RECOMMENDATION:
   ⭐⭐⭐ STRONG BUY
   This crypto shows excellent profitability and sustainability!

============================================================
```

### Comparison Table

```
============================================================
📊 CRYPTOCURRENCY COMPARISON
============================================================

Rank | Cryptocurrency | 30d Change | Sustainability | Score
------------------------------------------------------------
   1 | Ethereum       |    +11.11% |     7/8       | 39.4
   2 | Solana         |    +17.65% |     6/8       | 37.1
   3 | Bitcoin        |    +12.50% |     6/8       | 35.0
   4 | Cardano        |    +11.11% |     6/8       | 34.4
   5 | Dogecoin       |    -20.00% |     3/8       | 7.0

💡 Top Pick: Ethereum
============================================================
```

---

## 🔧 Extending the Project

### Beginner Extensions

1. **Add More Cryptocurrencies**
   ```python
   crypto_data["Polkadot"] = {
       "symbol": "DOT",
       "current_price": 7.50,
       # ... add other fields
   }
   ```

2. **Customize Thresholds**
   - Adjust profitability percentages
   - Modify sustainability scoring weights

3. **Add User Preferences**
   - Risk tolerance questions
   - Investment timeline considerations

### Intermediate Extensions

4. **Historical Data Visualization**
   ```python
   import matplotlib.pyplot as plt
   # Plot price trends over time
   ```

5. **Save User Sessions**
   ```python
   import json
   # Save recommendations to file
   ```

6. **Add Technical Indicators**
   - Moving averages
   - RSI (Relative Strength Index)
   - Volume analysis

### Advanced Extensions

7. **Real-Time Data Integration**
   ```python
   import requests
   # Use CoinGecko or CoinMarketCap API
   ```

8. **Machine Learning Predictions**
   ```python
   from sklearn.linear_model import LinearRegression
   # Predict future prices
   ```

9. **Web Interface**
   ```python
   import streamlit as st
   # Create interactive web dashboard
   ```

10. **Portfolio Management**
    - Track virtual investments
    - Calculate returns
    - Rebalancing suggestions

---

## 🎓 Educational Objectives

This project teaches:

### AI Concepts
- ✅ Rule-based decision systems
- ✅ Multi-factor analysis
- ✅ Weighted scoring algorithms
- ✅ Conditional logic trees

### Programming Skills
- ✅ Object-oriented programming (OOP)
- ✅ Data structures (dictionaries, lists)
- ✅ User input handling
- ✅ String formatting and output design

### Financial Literacy
- ✅ Cryptocurrency basics
- ✅ Price trend analysis
- ✅ Risk assessment
- ✅ Sustainable investing principles

### Software Design
- ✅ Clean code organization
- ✅ Modular function design
- ✅ User experience (UX) considerations
- ✅ Error handling

---

## ⚠️ Disclaimer

**IMPORTANT: This project is for educational purposes only.**

- 🚫 NOT financial advice
- 🚫 NOT suitable for real trading decisions
- 🚫 Uses simplified, static data
- 🚫 Does not account for market complexity

**Real cryptocurrency investing involves:**
- Complex market dynamics
- Regulatory considerations
- Security risks
- Significant financial risk

**Always:**
- ✅ Do your own research (DYOR)
- ✅ Consult qualified financial advisors
- ✅ Never invest more than you can afford to lose
- ✅ Understand the technology and risks

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Reporting Issues
- Use the GitHub Issues tab
- Provide clear descriptions
- Include code samples if relevant

### Submitting Improvements
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Ideas for Contributions
- Additional cryptocurrencies
- More sophisticated analysis methods
- UI improvements
- Documentation enhancements
- Test cases
- Multilingual support

---

## 📚 Resources

### Learn More About:

**Cryptocurrencies:**
- [Bitcoin Whitepaper](https://bitcoin.org/bitcoin.pdf)
- [Ethereum.org](https://ethereum.org/en/what-is-ethereum/)
- [CoinMarketCap Learn](https://coinmarketcap.com/learn/)

**Python Programming:**
- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- [Real Python](https://realpython.com/)
- [Python for Everybody](https://www.py4e.com/)

**AI & Machine Learning:**
- [Google's Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [Fast.ai](https://www.fast.ai/)
- [Coursera AI Courses](https://www.coursera.org/courses?query=artificial%20intelligence)

---

## 📄 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2025 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 👨‍💻 Author

**[Your Name]**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)

---

## 🙏 Acknowledgments

- Assignment provided by [Course/Institution Name]
- Inspired by real-world crypto analysis tools
- Built as part of AI/ML learning journey
- Thanks to the Python community for excellent documentation

---

## 📊 Project Stats

![Lines of Code](https://img.shields.io/badge/Lines%20of%20Code-350+-brightgreen.svg)
![Functions](https://img.shields.io/badge/Functions-8-blue.svg)
![Cryptos Analyzed](https://img.shields.io/badge/Cryptos-5-orange.svg)

---

## 🗺️ Roadmap

- [x] Basic rule-based chatbot
- [x] Profitability analysis
- [x] Sustainability scoring
- [x] Comparison features
- [ ] Real-time API integration
- [ ] Web interface with Streamlit
- [ ] Historical data analysis
- [ ] Machine learning predictions
- [ ] Portfolio tracking
- [ ] Mobile app version

---

<div align="center">

**Made with ❤️ for learning and education**

⭐ Star this repo if you found it helpful!

[Report Bug](https://github.com/yourusername/crypto-advisor-bot/issues) · [Request Feature](https://github.com/yourusername/crypto-advisor-bot/issues)

</div>