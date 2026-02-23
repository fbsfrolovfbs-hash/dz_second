email = str(input("Enter your email: "))
email.strip()
razgel_email = email.split("@")
print(razgel_email[0][0] + "*" * (len(razgel_email[0]) - 2) + razgel_email[0][len(razgel_email[0]) - 1] + "@" +
      razgel_email[1])
