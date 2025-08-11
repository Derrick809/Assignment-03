correctPassword = "secret"
userAttempt = ""
attemptsLeft = 3
while attemptsLeft > 0 and userAttempt != correctPassword:
    userAttempt = input(f"Enter password (Attempts Left: {attemptsLeft}): ")
    attemptsLeft -= 1
if userAttempt == correctPassword:
    print("Access Granted")    
else:
    print("Access Denied")    