import FreeSimpleGUI as sg
from logic import Category
from datetime import date
from persistance import save_categories, save_transactions
def validate_transaction_form(values):
    title = (values.get("-TITLE-") or "").strip()
    raw_amount = values.get("-AMOUNT-")

    if not title:
        return "Please enter a title."

    try:
        amount = float(raw_amount)
    except (ValueError, TypeError):
        return "Amount must be a valid number."

    if amount <= 0:
        return "Amount must be greater than zero."

    if not values.get("-CATEGORY-"):
        return "Please select a category."

    if not values.get("-WALLET-"):
        return "Please select a wallet."

    values["-TITLE-"] = title
    values["-AMOUNT-"] = amount

    return None

def show_income_form(categories, wallets):
    layout = [
        [sg.Text("Add New Income", font=("Arial", 14, "bold"))],
        [sg.Text("Title")],
        [sg.Input(key="-TITLE-")],
        [sg.Text("Amount")],
        [sg.Input(key="-AMOUNT-")],
        [sg.Text("Category")],
        [sg.Combo(values=categories, key="-CATEGORY-", readonly=True)],
        [sg.Text("Wallet")],
        [sg.Combo(values=wallets, key="-WALLET-", readonly=True)],
        [sg.Button("Save"), sg.Button("Cancel")]
    ]

    window = sg.Window("Add Income", layout, modal=True)

    result = None

    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Cancel":
            break

        elif event == "Save":
            error = validate_transaction_form(values)
            if error:
                sg.popup_error(error)
                continue
            
            result = values
            break

    window.close()
    return result


def show_expense_form(categories, wallets):
    layout = [
        [sg.Text("Add New Expense", font=("Arial", 14, "bold"))],

        [sg.Text("Title")],
        [sg.Input(key="-TITLE-")],

        [sg.Text("Amount")],
        [sg.Input(key="-AMOUNT-")],

        [sg.Text("Category")],
        [sg.Combo(values=categories, key="-CATEGORY-", readonly=True)],

        [sg.Text("Wallet")],
        [sg.Combo(values=wallets, key="-WALLET-", readonly=True)],

        [sg.Button("Save"), sg.Button("Cancel")]
    ]

    window = sg.Window("Add Expense", layout, modal=True)

    result = None

    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Cancel":
            break

        elif event == "Save":
            error = validate_transaction_form(values)
            if error:
                sg.popup_error(error)
                continue
            result = values
            break

    window.close()
    return result


def show_category_form():
    layout = [
        [sg.Text("Add New Category", font=("Arial", 14, "bold"))],

        [sg.Text("Category Name")],
        [sg.Input(key="-CATEGORY-NAME-")],

        [sg.Text("Allowed Type")],
        [
            sg.Combo(
                values=["expense", "income"],
                default_value="expense",
                readonly=True,
                key="-ALLOWED-TYPE-"
            )
        ],

        [sg.Text("Color")],
        [sg.Input(default_text="blue", key="-COLOR-")],

        [sg.Button("Save"), sg.Button("Cancel")]
    ]

    window = sg.Window("Add Category", layout, modal=True)

    result = None

    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Cancel":
            break

        elif event == "Save":
            category_name = (values["-CATEGORY-NAME-"] or "").strip()

            if not category_name:
                sg.popup_error("Please enter a category name.")
                continue

            values["-CATEGORY-NAME-"] = category_name
            result = values
            break

    window.close()
    return result

def get_transactions_table_data(finance_manager):
    table_data = []

    for transaction in finance_manager.transactions:
        row = [
            transaction.date,
            transaction.title,
            transaction.transaction_type.capitalize(),
            transaction.category.name,
            transaction.amount
        ]

        table_data.append(row)

    return table_data

def get_wallets_summary(finance_manager):
    summaries = []

    for wallet in finance_manager.wallets:
        balance = wallet.calculate_balance()

        summaries.append(
            f"{wallet.name}: {wallet.currency} {balance:.2f}"
        )

    return " | ".join(summaries)


def run_app(finance_manager):

    table_data = get_transactions_table_data(finance_manager)

    layout = [
        [sg.Text("Personal Finance Manager", font=("Arial", 18, "bold"))],

        [sg.Text(
            get_wallets_summary(finance_manager),
            key="-WALLETS-SUMMARY-",
            font=("Arial", 12, "bold")
        )],

        [sg.Text("Your transactions")],

        [
            sg.Table(
                values=table_data,
                headings=["Date", "Title", "Type", "Category", "Amount"],
                auto_size_columns=True,
                num_rows=10,
                justification="left",
                key="-TRANSACTIONS-"
            )
        ],

        [
            sg.Button("Add Income"),
            sg.Button("Add Expense"),
            sg.Button("Add Category"),
            sg.Button("Close")
        ]
    ]

    window = sg.Window(
        "Personal Finance Manager",
        layout,
        size=(750, 400),
        resizable=True
    )

    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Close":
            break

        elif event == "Add Income":
            income_categories = finance_manager.get_categories_by_type("income")
            category_names = [category.name for category in income_categories]
            wallet_names = [wallet.name for wallet in finance_manager.wallets]

            income_data = show_income_form(category_names, wallet_names)

            if income_data:
                selected_category = None
                selected_wallet = None

                for category in finance_manager.categories:
                    if category.name == income_data["-CATEGORY-"]:
                        selected_category = category

                for wallet in finance_manager.wallets:
                    if wallet.name == income_data["-WALLET-"]:
                        selected_wallet = wallet

                finance_manager.register_income(
                    title=income_data["-TITLE-"],
                    amount=float(income_data["-AMOUNT-"]),
                    date=date.today().isoformat(),
                    category=selected_category,
                    wallet=selected_wallet
                )

                save_transactions(finance_manager.get_transactions_data())

                window["-TRANSACTIONS-"].update(
                    values=get_transactions_table_data(finance_manager)
                )

                window["-WALLETS-SUMMARY-"].update(
                    get_wallets_summary(finance_manager)
                )

        elif event == "Add Expense":
            expense_categories = finance_manager.get_categories_by_type("expense")
            category_names = [category.name for category in expense_categories]
            wallet_names = [wallet.name for wallet in finance_manager.wallets]

            expense_data = show_expense_form(category_names, wallet_names)

            if expense_data:
                selected_category = None
                selected_wallet = None

                for category in finance_manager.categories:
                    if category.name == expense_data["-CATEGORY-"]:
                        selected_category = category

                for wallet in finance_manager.wallets:
                    if wallet.name == expense_data["-WALLET-"]:
                        selected_wallet = wallet

                finance_manager.register_expense(
                    title=expense_data["-TITLE-"],
                    amount=float(expense_data["-AMOUNT-"]),
                    date=date.today().isoformat(),
                    category=selected_category,
                    wallet=selected_wallet
                )

                save_transactions(finance_manager.get_transactions_data())

                window["-TRANSACTIONS-"].update(
                    values=get_transactions_table_data(finance_manager)
                )

                window["-WALLETS-SUMMARY-"].update(
                    get_wallets_summary(finance_manager)
                )

        elif event == "Add Category":
            category_data = show_category_form()

            if category_data:
                category_id = max(
                    (category.category_id for category in finance_manager.categories),
                    default=0
                ) + 1

                new_category = Category(
                    category_id=category_id,
                    name=category_data["-CATEGORY-NAME-"],
                    allowed_type=category_data["-ALLOWED-TYPE-"],
                    color=category_data["-COLOR-"]
                )

                finance_manager.add_category(new_category)
                save_categories(finance_manager.get_categories_data())

    window.close()