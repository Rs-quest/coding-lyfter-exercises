from persistance import load_categories, load_transactions, load_wallets
from logic import FinancialManager
from interface import run_app

finance_manager = FinancialManager()

# Restore categories
loaded_categories = load_categories()
finance_manager.restore_categories(loaded_categories)

# Restore wallets
loaded_wallets = load_wallets()
finance_manager.restore_wallets(loaded_wallets)

# Restore transactions
loaded_transactions = load_transactions()
finance_manager.restore_transactions(loaded_transactions)

# Start the application
run_app(finance_manager)