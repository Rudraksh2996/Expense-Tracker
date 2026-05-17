import json
import os
import datetime
from collections import defaultdict


class Colors:
    RED     = '\033[91m'
    GREEN   = '\033[92m'
    YELLOW  = '\033[93m'
    BLUE    = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN    = '\033[96m'
    WHITE   = '\033[97m'
    BOLD    = '\033[1m'
    RESET   = '\033[0m'


def color_text(text, color):
    return f"{color}{text}{Colors.RESET}"


def print_banner():
    banner = f"""
{Colors.MAGENTA}{Colors.BOLD}
╔══════════════════════════════════════════════════╗
║   💸  MY EXPENSE TRACKER  💸                     ║
║   Track it. Analyze it. Master your money! 🚀    ║
╚══════════════════════════════════════════════════╝
{Colors.RESET}"""
    print(banner)


def print_separator(char="─", length=52, color=Colors.CYAN):
    print(color_text(char * length, color))


def get_today():
    return datetime.date.today().strftime("%Y-%m-%d")


DATA_FILE = "expenses.json"


def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


CATEGORIES = [
    "🍔 Food", "🚗 Transport", "🛍️ Shopping", "🎬 Entertainment",
    "💊 Health", "📚 Education", "🏠 Rent/Bills", "✈️ Travel", "💡 Other"
]


def add_expense(expenses):
    print_separator()
    print(color_text("  ➕ ADD NEW EXPENSE", Colors.GREEN + Colors.BOLD))
    print_separator()

    while True:
        try:
            amount_str = input(color_text("  💰 Amount (₹): ", Colors.YELLOW))
            amount = float(amount_str)
            if amount <= 0:
                print(color_text("  ⚠️  Amount must be greater than 0!", Colors.RED))
                continue
            break
        except ValueError:
            print(color_text("  ⚠️  Please enter a valid number!", Colors.RED))

    print(color_text("\n  📂 Choose a Category:", Colors.CYAN))
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"  {Colors.BOLD}{i}{Colors.RESET}. {cat}")

    while True:
        try:
            choice = int(input(color_text(f"\n  Enter number (1-{len(CATEGORIES)}): ", Colors.YELLOW)))
            if 1 <= choice <= len(CATEGORIES):
                category = CATEGORIES[choice - 1]
                break
            else:
                print(color_text("  ⚠️  Invalid choice! Try again.", Colors.RED))
        except ValueError:
            print(color_text("  ⚠️  Please enter a number!", Colors.RED))

    description = input(color_text("  📝 Description (optional): ", Colors.YELLOW)).strip()

    if not description:
        description = "No description"

    date_input = input(color_text(f"  📅 Date (YYYY-MM-DD) or press Enter for today: ", Colors.YELLOW)).strip()
    if not date_input:
        date = get_today()
    else:
        date = date_input

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    expenses.append(expense)
    save_expenses(expenses)

    print(color_text(f"\n  ✅ Expense of ₹{amount:.2f} added successfully!", Colors.GREEN))


def view_expenses(expenses):
    print_separator()
    print(color_text("  📋 ALL EXPENSES", Colors.BLUE + Colors.BOLD))
    print_separator()

    if not expenses:
        print(color_text("  🤷 No expenses recorded yet! Add some first.", Colors.YELLOW))
        return

    print(f"  {Colors.BOLD}{'#':<4} {'Date':<12} {'Category':<22} {'Amount':>10}  {'Description'}{Colors.RESET}")
    print_separator("·", 52, Colors.CYAN)

    total = 0

    for i, exp in enumerate(expenses, 1):
        total += exp["amount"]
        amount_str = color_text(f"₹{exp['amount']:>8.2f}", Colors.RED)
        row_color = Colors.WHITE if i % 2 == 0 else Colors.CYAN

        print(f"  {color_text(str(i), row_color):<4} "
              f"{exp['date']:<12} "
              f"{exp['category']:<22} "
              f"{amount_str}  "
              f"{exp['description'][:30]}")

    print_separator("─", 52, Colors.CYAN)
    print(f"  {Colors.BOLD}{'TOTAL':<36} {color_text(f'₹{total:>8.2f}', Colors.YELLOW + Colors.BOLD)}{Colors.RESET}")


def show_analytics(expenses):
    print_separator()
    print(color_text("  📊 ANALYTICS DASHBOARD", Colors.MAGENTA + Colors.BOLD))
    print_separator()

    if not expenses:
        print(color_text("  🤷 No data to analyze yet!", Colors.YELLOW))
        return

    category_totals = defaultdict(float)

    for exp in expenses:
        category_totals[exp["category"]] += exp["amount"]

    grand_total = sum(category_totals.values())

    sorted_cats = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)

    print(color_text("\n  🏆 SPENDING BY CATEGORY", Colors.YELLOW + Colors.BOLD))
    print()

    bar_colors = [Colors.RED, Colors.GREEN, Colors.BLUE, Colors.CYAN,
                  Colors.MAGENTA, Colors.YELLOW, Colors.WHITE]

    max_bar_width = 25

    for idx, (cat, amount) in enumerate(sorted_cats):
        percentage = (amount / grand_total) * 100
        bar_length = int((amount / grand_total) * max_bar_width)
        bar = "█" * bar_length + "░" * (max_bar_width - bar_length)
        bar_color = bar_colors[idx % len(bar_colors)]
        print(f"  {cat:<22} {color_text(bar, bar_color)} {color_text(f'₹{amount:.0f}', Colors.WHITE)} ({percentage:.1f}%)")

    print_separator("·", 52, Colors.CYAN)
    avg = grand_total / len(expenses)
    max_exp = max(expenses, key=lambda x: x["amount"])
    min_exp = min(expenses, key=lambda x: x["amount"])

    biggest_str  = color_text(f"₹{max_exp['amount']:.2f}", Colors.RED)
    smallest_str = color_text(f"₹{min_exp['amount']:.2f}", Colors.GREEN)
    print(f"\n  {Colors.BOLD}💰 Grand Total:   {color_text(f'₹{grand_total:.2f}', Colors.RED + Colors.BOLD)}")
    print(f"  📈 Average:       {color_text(f'₹{avg:.2f}', Colors.YELLOW)}")
    print(f"  🔺 Biggest:       {biggest_str} ({max_exp['description']})")
    print(f"  🔻 Smallest:      {smallest_str} ({min_exp['description']})")
    print(f"  🔢 Total entries: {color_text(str(len(expenses)), Colors.CYAN)}{Colors.RESET}")

    print(color_text("\n  📅 MONTHLY BREAKDOWN", Colors.YELLOW + Colors.BOLD))
    monthly = defaultdict(float)
    for exp in expenses:
        month = exp["date"][:7]
        monthly[month] += exp["amount"]

    for month, total in sorted(monthly.items()):
        bar_len = int((total / grand_total) * 20)
        bar = color_text("▓" * bar_len, Colors.MAGENTA)
        print(f"  {month}   {bar}  {color_text(f'₹{total:.2f}', Colors.WHITE)}")


def delete_expense(expenses):
    if not expenses:
        print(color_text("  🤷 Nothing to delete!", Colors.YELLOW))
        return

    view_expenses(expenses)

    print()
    try:
        num = int(input(color_text("  Enter expense number to delete (0 to cancel): ", Colors.YELLOW)))
        if num == 0:
            return
        if 1 <= num <= len(expenses):
            removed = expenses.pop(num - 1)
            save_expenses(expenses)
            print(color_text(f"  ✅ Deleted: {removed['description']} (₹{removed['amount']:.2f})", Colors.GREEN))
        else:
            print(color_text("  ⚠️  Invalid number!", Colors.RED))
    except ValueError:
        print(color_text("  ⚠️  Please enter a number!", Colors.RED))


def search_expenses(expenses):
    print_separator()
    print(color_text("  🔍 SEARCH EXPENSES", Colors.CYAN + Colors.BOLD))
    print_separator()

    keyword = input(color_text("  Enter keyword to search: ", Colors.YELLOW)).lower()

    results = [
        exp for exp in expenses
        if keyword in exp["description"].lower() or keyword in exp["category"].lower()
    ]

    if results:
        print(color_text(f"\n  Found {len(results)} result(s):\n", Colors.GREEN))
        for exp in results:
            amt = color_text(f"₹{exp['amount']:.2f}", Colors.RED)
            print(f"  {color_text(exp['date'], Colors.CYAN)} | {exp['category']} | {amt} | {exp['description']}")
    else:
        print(color_text(f"  🤷 No expenses found matching '{keyword}'", Colors.YELLOW))


def main():
    print_banner()
    expenses = load_expenses()
    print(color_text(f"  📂 Loaded {len(expenses)} existing expense(s).\n", Colors.CYAN))

    menu = {
        "1": "➕  Add Expense",
        "2": "📋  View All Expenses",
        "3": "📊  Show Analytics",
        "4": "🔍  Search Expenses",
        "5": "🗑️   Delete an Expense",
        "6": "👋  Exit"
    }

    while True:
        print_separator()
        print(color_text("  🎯 MAIN MENU", Colors.MAGENTA + Colors.BOLD))
        print_separator()

        for key, label in menu.items():
            print(f"  {Colors.BOLD}{Colors.YELLOW}{key}{Colors.RESET}. {label}")

        print()
        choice = input(color_text("  👉 Enter your choice (1-6): ", Colors.CYAN)).strip()

        print()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_analytics(expenses)
        elif choice == "4":
            search_expenses(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print(color_text("  👋 Thanks for using Expense Tracker! Keep saving! 💚\n", Colors.GREEN + Colors.BOLD))
            break
        else:
            print(color_text("  ⚠️  Invalid choice! Please enter 1 to 6.", Colors.RED))

        print()
        input(color_text("  Press Enter to continue...", Colors.CYAN))
        print()


if __name__ == "__main__":
    main()