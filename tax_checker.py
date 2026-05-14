print("Tax Workflow Automation Project")
print("Payroll Tax Onboarding Checker")
print("----------------------------")
errors = 0
client_name = input("Enter client name: ")
fein = input("Enter FEIN: ")
state_tax_id = input("Enter state tax ID: ")
tax_rate = input("Enter tax rate: ")

print("\nAudit Results:")
print("--------------------------------")

if client_name == "":
    print("Missing client name")
else:
    print("Client name entered")

if fein == "":
    print("Missing FEIN")
    errors += 1

elif len(fein) != 9:
    print("FEIN should be exactly 9 digits")
    errors += 1

elif not fein.isdigit():
    print("FEIN must contain only numbers")
    errors += 1

else:
    print("Valid FEIN entered")

if state_tax_id == "":
    print("Missing state tax ID")
else:
    print("State tax ID entered")

if tax_rate == "":
    print("Missing tax rate")
    errors += 1

elif float(tax_rate) <= 0:
    print("Invalid tax rate")
    errors += 1

else:
    print("Tax rate entered")

if errors == 0:
    print("STATUS: PASS")
else:
    print("STATUS: FAIL")
