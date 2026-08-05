import os
import time

menu = {
    "USD": 1.0,
    "EUR": 0.85,
    "EGP": 50.0,  # تحديث تقريبي لسعر الصرف الحالي ليكون واقعياً
    "RMB": 6.5
}

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def convert_currency(currency_from, currency_to):
    division = menu[currency_to] / menu[currency_from]
    print(f"1 {currency_from} = {round(division, 4)} {currency_to}")
    return division

def calculate_total(amount, currency_from, currency_to):
    # استدعاء الدالة وتخزين القيمة في متغير لمنع التكرار والحساب مرتين
    rate = convert_currency(currency_from, currency_to)
    total = amount * rate
    print(f"The total {amount} from {currency_from} = {round(total, 2)} {currency_to}")

while True:
    clear()
    print("Welcome to Currency Converter")
    print("""   ||====================================================================||
       ||//$\\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\//$\\||
       ||(100)==================| YOUSSEF RESERVE NOTE |================(100)||
       ||\\$//        ~         '------========--------'                \\$//||
       ||<< /        /$\              // ____ \\                         \ >>||
       ||>>|  12    //L\\            // ///..) \\         L38036133B   12 |<<||
       ||<<|        \\ //           || <||  >\  ||                        |>>||
       ||>>|         \$/            ||  $$ --/  ||        One Hundred     |<<||
    ||====================================================================||>||
    ||//$\\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\//$\\||<||
    ||(100)==================| YOUSSEF RESERVE NOTE |================(100)||>||
    ||\\$//        ~         '------========--------'                \\$//||\||
    ||<< /        /$\              // ____ \\                         \ >>||)||
    ||>>|  12    //L\\            // ///..) \\         L38036133B   12 |<<||/||
    ||<<|        \\ //           || <||  >\  ||                        |>>||=||
    ||>>|         \$/            ||  $$ --/  ||        One Hundred     |<<||
    ||<<|      L38036133B        *\\  |\_/  //* series                 |>>||
    ||>>|  12                     *\\/___\_//*   1989                  |<<||
    ||<<\      Treasurer     ______/Franklin\________     Secretary 12 />>||
    ||//$\                 ~|UNITED STATES OF AMERICA|~               /$\\||
    ||(100)===================  ONE HUNDRED DOLLARS =================(100)||
    ||\\$//\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\\$//||
    ||====================================================================||
    """)
    
    print("Available currencies:", list(menu.keys()))
    
    currency_from = input("Enter currency name to convert from: ").upper().strip()
    if currency_from not in menu:
        print(f"\n[Error] {currency_from} is not available. Please try again.")
        time.sleep(2)
        continue

    while True:
        try:
            # استخدام float للسماح بالكسور وحمايته بـ try-except لمنع الكراش
            count = float(input("Enter amount to convert: "))
            confirm = input(f"You entered {count} {currency_from}, do you confirm? (y/n): ").lower().strip()
            if confirm == "y":
                break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    currency_to = input("Enter currency name to convert to: ").upper().strip()
    if currency_to not in menu:
        print(f"\n[Error] {currency_to} is not available.")
        time.sleep(2)
        continue

    clear()
    print("Analyzing your process....please wait")
    time.sleep(1)
    print("Fetching the best rates.... please wait")
    time.sleep(1)
    print("Final calculations in progress...please wait")
    time.sleep(1)
    clear()

    calculate_total(count, currency_from, currency_to)
    
    confirm_total = input("\nDo you agree to this deal? (y/n): ").lower().strip()
    if confirm_total == "y":
        print("✔ Successful deal!")
    else:
        print("❌ Canceled deal.")
        
    choice = input("\nDo you want to convert another currency? (y/n): ").lower().strip()
    if choice != "y":
        print("\nThank you for using Youssef Bank! Exiting...")
        time.sleep(1.5)
        break
