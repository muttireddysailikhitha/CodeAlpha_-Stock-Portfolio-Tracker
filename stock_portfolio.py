"""
Stock Portfolio Tracker
A simple stock tracker with advanced features including profit/loss, percentage allocation, and sorting.
"""

import csv

# Hardcoded stock prices dictionary
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 380,
    "AMZN": 175,
    "NVDA": 480,
    "META": 350,
    "NFLX": 450
}

# Purchase prices for profit/loss calculation
PURCHASE_PRICES = {
    "AAPL": 150,
    "TSLA": 200,
    "GOOGL": 120,
    "MSFT": 350,
    "AMZN": 160,
    "NVDA": 400,
    "META": 300,
    "NFLX": 420
}

def display_menu():
    """Display the main menu."""
    print("\n" + "=" * 50)
    print("         STOCK PORTFOLIO TRACKER")
    print("=" * 50)
    print("  1. Add Stocks to Portfolio")
    print("  2. View Portfolio")
    print("  3. Sort Portfolio")
    print("  4. Save Portfolio to File")
    print("  5. Refresh Prices (Simulated)")
    print("  6. Exit")
    print("=" * 50)

def display_available_stocks():
    """Display available stocks with their current and purchase prices."""
    print("\n" + "=" * 60)
    print("Available Stocks:")
    print("=" * 60)
    print(f"{'Symbol':<10} {'Current Price':<15} {'Purchase Price':<15}")
    print("-" * 60)
    for symbol in STOCK_PRICES:
        current = STOCK_PRICES[symbol]
        purchase = PURCHASE_PRICES.get(symbol, current)
        profit_loss = ((current - purchase) / purchase) * 100
        pl_indicator = f"+{profit_loss:.1f}%" if profit_loss >= 0 else f"{profit_loss:.1f}%"
        print(f"  {symbol:<8} ${current:<14} ${purchase:<14} ({pl_indicator})")
    print("=" * 60)

def get_stock_price(symbol):
    """Get the price of a stock from the dictionary."""
    return STOCK_PRICES.get(symbol.upper(), None)

def get_purchase_price(symbol):
    """Get the purchase price of a stock."""
    return PURCHASE_PRICES.get(symbol.upper(), None)

def calculate_portfolio_value(portfolio):
    """Calculate the total portfolio value with all details."""
    total_value = 0
    total_cost = 0
    portfolio_details = []
    
    for symbol, quantity in portfolio.items():
        current_price = get_stock_price(symbol)
        purchase_price = get_purchase_price(symbol)
        
        if current_price is not None:
            current_value = current_price * quantity
            cost_basis = purchase_price * quantity if purchase_price else current_value
            profit_loss = current_value - cost_basis
            profit_loss_pct = ((current_value - cost_basis) / cost_basis) * 100 if cost_basis > 0 else 0
            
            total_value += current_value
            total_cost += cost_basis
            
            portfolio_details.append({
                'symbol': symbol.upper(),
                'quantity': quantity,
                'current_price': current_price,
                'purchase_price': purchase_price or current_price,
                'current_value': current_value,
                'cost_basis': cost_basis,
                'profit_loss': profit_loss,
                'profit_loss_pct': profit_loss_pct
            })
    
    return total_value, total_cost, portfolio_details

def calculate_percentage_allocation(portfolio_details, total_value):
    """Calculate percentage allocation for each stock."""
    for stock in portfolio_details:
        stock['allocation_pct'] = (stock['current_value'] / total_value) * 100 if total_value > 0 else 0
    return portfolio_details

def sort_portfolio(portfolio_details, sort_by):
    """Sort portfolio by specified criteria."""
    sort_options = {
        '1': ('symbol', False),
        '2': ('value', True),
        '3': ('profit_loss', True),
        '4': ('allocation_pct', True)
    }
    
    if sort_by in sort_options:
        key, reverse = sort_options[sort_by]
        if key == 'symbol':
            portfolio_details.sort(key=lambda x: x['symbol'], reverse=False)
        elif key == 'value':
            portfolio_details.sort(key=lambda x: x['current_value'], reverse=reverse)
        elif key == 'profit_loss':
            portfolio_details.sort(key=lambda x: x['profit_loss'], reverse=reverse)
        elif key == 'allocation_pct':
            portfolio_details.sort(key=lambda x: x['allocation_pct'], reverse=reverse)
    return portfolio_details

def save_to_csv(portfolio_details, total_value, filename="portfolio.csv"):
    """Save portfolio results to a CSV file using csv module."""
    try:
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Symbol', 'Quantity', 'Current Price', 'Purchase Price', 
                           'Current Value', 'Cost Basis', 'Profit/Loss', 'P/L %', 'Allocation %'])
            
            for stock in portfolio_details:
                writer.writerow([
                    stock['symbol'],
                    stock['quantity'],
                    f"${stock['current_price']:.2f}",
                    f"${stock['purchase_price']:.2f}",
                    f"${stock['current_value']:.2f}",
                    f"${stock['cost_basis']:.2f}",
                    f"${stock['profit_loss']:.2f}",
                    f"{stock['profit_loss_pct']:.2f}%",
                    f"{stock['allocation_pct']:.2f}%"
                ])
            
            writer.writerow(['TOTAL', '', '', '', f"${total_value:.2f}", '', '', '', '100.00%'])
        
        print(f"\n✓ Portfolio saved to '{filename}' successfully!")
        return True
    except Exception as e:
        print(f"\n✗ Error saving CSV file: {e}")
        return False

def save_to_json_style_txt(portfolio_details, total_value, total_cost, filename="portfolio_report.txt"):
    """Save portfolio results to a formatted text file."""
    try:
        with open(filename, 'w') as f:
            f.write("=" * 70 + "\n")
            f.write("              STOCK PORTFOLIO REPORT\n")
            f.write("=" * 70 + "\n\n")
            
            f.write(f"{'Symbol':<10} {'Qty':<6} {'Curr $':<10} {'Cost $':<10} {'Value $':<12} {'P/L $':<12} {'P/L %':<10} {'Alloc %':<10}\n")
            f.write("-" * 70 + "\n")
            
            for stock in portfolio_details:
                pl_sign = "+" if stock['profit_loss'] >= 0 else ""
                f.write(f"{stock['symbol']:<10} {stock['quantity']:<6} ${stock['current_price']:<9.2f} "
                       f"${stock['purchase_price']:<9.2f} ${stock['current_value']:<11.2f} "
                       f"{pl_sign}${stock['profit_loss']:<11.2f} {pl_sign}{stock['profit_loss_pct']:<9.2f}% "
                       f"{stock['allocation_pct']:<9.2f}%\n")
            
            f.write("-" * 70 + "\n")
            
            total_pl = total_value - total_cost
            total_pl_pct = ((total_value - total_cost) / total_cost) * 100 if total_cost > 0 else 0
            pl_sign = "+" if total_pl >= 0 else ""
            
            f.write(f"{'TOTAL':<10} {'':<6} {'':<10} ${total_cost:<9.2f} ${total_value:<11.2f} "
                   f"{pl_sign}${total_pl:<11.2f} {pl_sign}{total_pl_pct:<9.2f}% {'100.00%':<10}\n")
            f.write("=" * 70 + "\n")
        
        print(f"\n✓ Portfolio saved to '{filename}' successfully!")
        return True
    except Exception as e:
        print(f"\n✗ Error saving file: {e}")
        return False

def display_portfolio(portfolio_details, total_value, total_cost):
    """Display the portfolio in a beautifully formatted table."""
    total_pl = total_value - total_cost
    total_pl_pct = ((total_value - total_cost) / total_cost) * 100 if total_cost > 0 else 0
    
    print("\n" + "=" * 85)
    print("                              YOUR PORTFOLIO")
    print("=" * 85)
    print(f"{'Symbol':<10} {'Qty':<6} {'Price':<10} {'Value':<12} {'P/L $':<14} {'P/L %':<10} {'Alloc %':<10}")
    print("-" * 85)
    
    for stock in portfolio_details:
        pl_sign = "+" if stock['profit_loss'] >= 0 else ""
        print(f"{stock['symbol']:<10} {stock['quantity']:<6} ${stock['current_price']:<9.2f} "
              f"${stock['current_value']:<11.2f} {pl_sign}${stock['profit_loss']:<12.2f} "
              f"{pl_sign}{stock['profit_loss_pct']:<9.2f}% {stock['allocation_pct']:<9.2f}%")
    
    print("-" * 85)
    
    pl_sign = "+" if total_pl >= 0 else ""
    print(f"{'TOTAL':<10} {'':<6} {'':<10} ${total_value:<11.2f} {pl_sign}${total_pl:<12.2f} "
          f"{pl_sign}{total_pl_pct:<9.2f}% {'100.00%':<10}")
    print("=" * 85)

def refresh_prices():
    """Simulate fetching real-time prices (for demonstration)."""
    import random
    print("\n🔄 Fetching latest prices...")
    
    for symbol in STOCK_PRICES:
        old_price = STOCK_PRICES[symbol]
        # Simulate price change between -5% and +5%
        change = random.uniform(-0.05, 0.05)
        new_price = round(old_price * (1 + change), 2)
        STOCK_PRICES[symbol] = new_price
    
    print("✓ Prices updated successfully!\n")

def add_stocks(portfolio):
    """Add stocks to the portfolio."""
    display_available_stocks()
    
    print("\n📝 Enter your portfolio (stock symbol and quantity)")
    print("   Type 'back' to return to main menu\n")
    
    while True:
        symbol = input("Enter stock symbol (or 'back' to go back): ").strip()
        
        if symbol.lower() == 'back':
            break
        
        if not symbol:
            print("  ⚠ Please enter a valid stock symbol.")
            continue
        
        symbol = symbol.upper()
        
        # Check if stock exists
        if symbol not in STOCK_PRICES:
            print(f"  ⚠ Stock '{symbol}' not found in our price list.")
            print(f"   Available: {', '.join(STOCK_PRICES.keys())}")
            continue
        
        try:
            quantity = int(input(f"Enter quantity for {symbol}: "))
            if quantity <= 0:
                print("  ⚠ Quantity must be positive.")
                continue
            
            # Add to portfolio
            if symbol in portfolio:
                portfolio[symbol] += quantity
                print(f"  ✓ Updated {symbol}: now you have {portfolio[symbol]} shares")
            else:
                portfolio[symbol] = quantity
                print(f"  ✓ Added {symbol}: {quantity} shares")
                
        except ValueError:
            print("  ⚠ Invalid quantity. Please enter a number.")
    
    return portfolio

def sort_menu(portfolio_details, total_value):
    """Display sorting options."""
    if not portfolio_details:
        print("\n⚠ No stocks in portfolio to sort!")
        return portfolio_details
    
    print("\n" + "-" * 40)
    print("Sort by:")
    print("  1. Symbol (A-Z)")
    print("  2. Value (High to Low)")
    print("  3. Profit/Loss (High to Low)")
    print("  4. Allocation % (High to Low)")
    print("-" * 40)
    
    choice = input("Enter your choice: ").strip()
    return sort_portfolio(portfolio_details, choice)

def main():
    """Main function to run the stock portfolio tracker."""
    portfolio = {}
    portfolio_details = []
    total_value = 0
    total_cost = 0
    
    while True:
        display_menu()
        
        # Recalculate portfolio if it has items
        if portfolio:
            total_value, total_cost, portfolio_details = calculate_portfolio_value(portfolio)
            portfolio_details = calculate_percentage_allocation(portfolio_details, total_value)
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            portfolio = add_stocks(portfolio)
        
        elif choice == '2':
            if portfolio:
                display_portfolio(portfolio_details, total_value, total_cost)
            else:
                print("\n⚠ No stocks in portfolio! Add stocks first.")
        
        elif choice == '3':
            if portfolio:
                portfolio_details = sort_menu(portfolio_details, total_value)
                display_portfolio(portfolio_details, total_value, total_cost)
            else:
                print("\n⚠ No stocks in portfolio! Add stocks first.")
        
        elif choice == '4':
            if portfolio:
                print("\nSave format:")
                print("  1. CSV File (.csv)")
                print("  2. Text Report (.txt)")
                save_choice = input("Enter choice: ").strip()
                
                if save_choice == '1':
                    save_to_csv(portfolio_details, total_value)
                elif save_choice == '2':
                    save_to_json_style_txt(portfolio_details, total_value, total_cost)
                else:
                    print("  ⚠ Invalid option.")
            else:
                print("\n⚠ No stocks in portfolio! Add stocks first.")
        
        elif choice == '5':
            refresh_prices()
        
        elif choice == '6':
            print("\n👋 Thank you for using Stock Portfolio Tracker! Goodbye!")
            break
        
        else:
            print("\n⚠ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
