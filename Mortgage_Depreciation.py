# Funzione per acquisizione input
def input_collection():
    financing_amount = input("Insert the amount of financing >>> ")
    financing_duration = input("Insert the duration (in Years) >>> ")
    installments = input ("Number of yearly installments >>> ")
    interest = input("Interest rate (insert just the number Ex 5 for 5%) >>> ")
    return [financing_amount, financing_duration, installments, interest]

# Funzione per conversione sicura degli input utente
def input_conversion(input_list):
    if all(input.isnumeric() for input in input_list):
        input_converted = [int(input)for input in input_list]
        return input_converted
    else:
        return None
    
# Funzione per conversione sicura degli input utente senza costrutti specifici
def conversion_standard_input(input_list):
    input_converted = []
    for input in input_list:
        if not input.isnumeric():
            return None
        else:
            input_converted.append(int(input))
    return input_converted

# Funzione per calcolo piano di ammortamento (lista bidimensionale)
def depreciation_calculation(values):
    financing_amount, years, installments, interest = values # Unpacaging lista per riferimenti specifici
    # dati necessari per i calcoli
    tot_installments = years * installments
    act_interest = interest / 100
    financed_installment = financing_amount / tot_installments
    # definizione tabella e riga di intestazione
    depreciation =[
        ["Number of installment", "Instalment Value", "Interests", "Financed Instalment", "Amount to payback"]
    ]
# Popolamento tabella
    for installment_number in range(1, tot_installments + 1):
        interest_in_installment = ((financing_amount * act_interest) * years) / tot_installments
        tot_installment = financed_installment + interest_in_installment
        amount_to_payback = financing_amount - financed_installment
        installment_row = [
            f"installment number{installment_number}",
            f"{tot_installment:.2f}",
            f"{interest_in_installment:.2f}",
            f"{financed_installment:.2f}",
            f"{amount_to_payback:.2f}"
        ]
        depreciation.append(installment_row)
        financing_amount = amount_to_payback
    return depreciation
# Funzione per stampa piano di ammortamento in formato tabellare
def print_depreciation(depreciation):
    for row in depreciation:
        for column in row:
            print("{:^20}".format(column), end= " ")
        print()


# Funzione per avvio programma
def start():
    user_input = input_collection()
    input_converted = input_conversion(user_input)
    if input_converted:
        depreciation = depreciation_calculation(input_converted)
        print_depreciation(depreciation)
    else:
        print("You messed with data. Try again")
        start()

# ESEGUIBILE - Invocazione Funzione di avvio
start()
