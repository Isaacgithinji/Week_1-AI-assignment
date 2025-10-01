"""
Cryptocurrency Advisor Chatbot
Week 1 Assignment - AI-Powered Financial Sidekick
"""

# Sample cryptocurrency dataset
crypto_data = {
    "Bitcoin": {
        "symbol": "BTC",
        "current_price": 45000,
        "price_7d_ago": 42000,
        "price_30d_ago": 40000,
        "energy_efficiency": "Low",  # High energy consumption
        "market_cap": "Very High",
        "project_viability": "Excellent",
        "volatility": "Medium"
    },
    "Ethereum": {
        "symbol": "ETH",
        "current_price": 3000,
        "price_7d_ago": 2850,
        "price_30d_ago": 2700,
        "energy_efficiency": "Medium",  # Improved after merge
        "market_cap": "Very High",
        "project_viability": "Excellent",
        "volatility": "Medium"
    },
    "Cardano": {
        "symbol": "ADA",
        "current_price": 0.50,
        "price_7d_ago": 0.48,
        "price_30d_ago": 0.45,
        "energy_efficiency": "High",  # Proof of Stake
        "market_cap": "High",
        "project_viability": "Good",
        "volatility": "High"
    },
    "Solana": {
        "symbol": "SOL",
        "current_price": 100,
        "price_7d_ago": 95,
        "price_30d_ago": 85,
        "energy_efficiency": "High",
        "market_cap": "High",
        "project_viability": "Good",
        "volatility": "Very High"
    },
    "Dogecoin": {
        "symbol": "DOGE",
        "current_price": 0.08,
        "price_7d_ago": 0.09,
        "price_30d_ago": 0.10,
        "energy_efficiency": "Low",
        "market_cap": "Medium",
        "project_viability": "Poor",
        "volatility": "Very High"
    }
}


class CryptoAdvisorBot:
    def __init__(self):
        self.crypto_data = crypto_data
        self.user_name = None
        
    def greet(self):
        """Welcome message"""
        print("=" * 60)
        print("🤖 CRYPTOCURRENCY ADVISOR CHATBOT")
        print("=" * 60)
        print("\nHello! I'm your AI-powered financial sidekick! 💼")
        print("I can help you analyze cryptocurrencies and provide")
        print("investment advice based on profitability and sustainability.\n")
        
        self.user_name = input("What's your name? ")
        print(f"\nNice to meet you, {self.user_name}! 👋\n")
    
    def calculate_profitability(self, crypto_name):
        """Calculate profitability metrics"""
        data = self.crypto_data[crypto_name]
        
        # 7-day price change
        change_7d = ((data["current_price"] - data["price_7d_ago"]) / 
                     data["price_7d_ago"]) * 100
        
        # 30-day price change
        change_30d = ((data["current_price"] - data["price_30d_ago"]) / 
                      data["price_30d_ago"]) * 100
        
        return change_7d, change_30d
    
    def analyze_sustainability(self, crypto_name):
        """Analyze sustainability factors"""
        data = self.crypto_data[crypto_name]
        
        score = 0
        factors = []
        
        # Energy efficiency scoring
        if data["energy_efficiency"] == "High":
            score += 3
            factors.append("✅ High energy efficiency")
        elif data["energy_efficiency"] == "Medium":
            score += 2
            factors.append("⚠️ Medium energy efficiency")
        else:
            score += 1
            factors.append("❌ Low energy efficiency")
        
        # Project viability scoring
        if data["project_viability"] == "Excellent":
            score += 3
            factors.append("✅ Excellent project viability")
        elif data["project_viability"] == "Good":
            score += 2
            factors.append("✅ Good project viability")
        else:
            score += 1
            factors.append("⚠️ Weak project viability")
        
        # Market cap stability
        if data["market_cap"] == "Very High":
            score += 2
            factors.append("✅ Very high market cap (stable)")
        elif data["market_cap"] == "High":
            score += 1
            factors.append("✅ High market cap")
        
        return score, factors
    
    def get_recommendation(self, crypto_name):
        """Generate investment recommendation"""
        data = self.crypto_data[crypto_name]
        change_7d, change_30d = self.calculate_profitability(crypto_name)
        sustain_score, sustain_factors = self.analyze_sustainability(crypto_name)
        
        print("\n" + "=" * 60)
        print(f"📊 ANALYSIS: {crypto_name} ({data['symbol']})")
        print("=" * 60)
        
        # Display current stats
        print(f"\n💰 Current Price: ${data['current_price']:,.2f}")
        print(f"📈 7-Day Change: {change_7d:+.2f}%")
        print(f"📈 30-Day Change: {change_30d:+.2f}%")
        print(f"⚡ Volatility: {data['volatility']}")
        
        # Profitability analysis
        print("\n🎯 PROFITABILITY ANALYSIS:")
        if change_7d > 5 and change_30d > 10:
            print("   🟢 Strong upward trend - High profitability potential")
            profit_rating = "High"
        elif change_7d > 0 and change_30d > 0:
            print("   🟡 Moderate upward trend - Medium profitability")
            profit_rating = "Medium"
        elif change_7d < -5 or change_30d < -10:
            print("   🔴 Downward trend - Low profitability (risky)")
            profit_rating = "Low"
        else:
            print("   🟡 Stable/Mixed trend - Uncertain profitability")
            profit_rating = "Medium"
        
        # Sustainability analysis
        print(f"\n♻️ SUSTAINABILITY SCORE: {sustain_score}/8")
        for factor in sustain_factors:
            print(f"   {factor}")
        
        # Final recommendation
        print("\n💡 RECOMMENDATION:")
        
        if profit_rating == "High" and sustain_score >= 6:
            print("   ⭐⭐⭐ STRONG BUY")
            print("   This crypto shows excellent profitability and sustainability!")
        elif profit_rating == "High" or sustain_score >= 6:
            print("   ⭐⭐ MODERATE BUY")
            print("   Good potential but consider the trade-offs.")
        elif profit_rating == "Medium" and sustain_score >= 4:
            print("   ⭐ HOLD/WATCH")
            print("   Decent fundamentals. Monitor for better entry points.")
        else:
            print("   ⚠️ AVOID/SELL")
            print("   Weak indicators. Consider alternatives.")
        
        # Risk warning
        if data["volatility"] in ["High", "Very High"]:
            print("\n   ⚠️ HIGH VOLATILITY WARNING: This asset is very risky!")
        
        print("=" * 60 + "\n")
    
    def compare_cryptos(self):
        """Compare all available cryptocurrencies"""
        print("\n" + "=" * 60)
        print("📊 CRYPTOCURRENCY COMPARISON")
        print("=" * 60 + "\n")
        
        rankings = []
        
        for name in self.crypto_data.keys():
            change_7d, change_30d = self.calculate_profitability(name)
            sustain_score, _ = self.analyze_sustainability(name)
            
            # Combined score (weighted)
            total_score = (change_30d * 0.4) + (sustain_score * 5)
            rankings.append((name, total_score, change_30d, sustain_score))
        
        # Sort by total score
        rankings.sort(key=lambda x: x[1], reverse=True)
        
        print("Rank | Cryptocurrency | 30d Change | Sustainability | Score")
        print("-" * 60)
        
        for i, (name, score, change, sustain) in enumerate(rankings, 1):
            symbol = self.crypto_data[name]["symbol"]
            print(f"{i:4} | {name:14} | {change:+9.2f}% | {sustain:5}/8       | {score:.1f}")
        
        print("\n💡 Top Pick: " + rankings[0][0])
        print("=" * 60 + "\n")
    
    def show_menu(self):
        """Display main menu"""
        print("\nWhat would you like to do?")
        print("1. Analyze a specific cryptocurrency")
        print("2. Compare all cryptocurrencies")
        print("3. View available cryptocurrencies")
        print("4. Exit")
        print()
        
    def run(self):
        """Main chatbot loop"""
        self.greet()
        
        while True:
            self.show_menu()
            choice = input("Enter your choice (1-4): ").strip()
            
            if choice == "1":
                print("\nAvailable cryptocurrencies:")
                for i, name in enumerate(self.crypto_data.keys(), 1):
                    symbol = self.crypto_data[name]["symbol"]
                    print(f"{i}. {name} ({symbol})")
                
                crypto_input = input("\nEnter cryptocurrency name or number: ").strip()
                
                # Handle numeric input
                if crypto_input.isdigit():
                    idx = int(crypto_input) - 1
                    crypto_names = list(self.crypto_data.keys())
                    if 0 <= idx < len(crypto_names):
                        crypto_name = crypto_names[idx]
                    else:
                        print("❌ Invalid number!")
                        continue
                else:
                    # Handle name input
                    crypto_name = crypto_input.title()
                    if crypto_name not in self.crypto_data:
                        print(f"❌ Sorry, I don't have data for {crypto_name}")
                        continue
                
                self.get_recommendation(crypto_name)
                
            elif choice == "2":
                self.compare_cryptos()
                
            elif choice == "3":
                print("\n📋 Available Cryptocurrencies:")
                print("=" * 60)
                for name, data in self.crypto_data.items():
                    print(f"• {name} ({data['symbol']}) - ${data['current_price']:,.2f}")
                print("=" * 60 + "\n")
                
            elif choice == "4":
                print(f"\nThank you for using Crypto Advisor Bot, {self.user_name}! 👋")
                print("Remember: Always do your own research! 📚")
                print("This bot is for educational purposes only. 🎓\n")
                break
                
            else:
                print("❌ Invalid choice. Please enter 1-4.\n")


# Run the chatbot
if __name__ == "__main__":
    bot = CryptoAdvisorBot()
    bot.run()