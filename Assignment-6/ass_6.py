def clean_record(Name, Phone, Email):
    name = " ".join(Name.strip().split()).title()
    phone ="".join(Phone.strip().split())
    if phone.startswith('+20') :
            phone ='0' + phone[3:]
    email="".join(Email.strip())
    # print("--> customer's name : ", name, "--> Phone : ", phone, "--> Email : ", email)
    return name, phone, email

def validd(phone , email ) :
        errors=[]
        if not phone.isdigit():
            errors.append("Phone must contain only digits")
        if not len(phone)==11:
            errors.append("Phone must contain 11 digits")
        if not phone.startswith(('010','011','015','012')):
            errors.append("Invalid phone prefix")
        if  email.count('@') != 1 :
            errors.append("Email must contain exactly one @")
        if not email.endswith(('.com','.eg')) :
            errors.append("Invalid email extension")
        return errors



with open('contacts_raw.txt', encoding='utf-8') as f , \
     open("clean.txt",'w',encoding='utf-8') as clean , \
     open("rejected.txt", "w", encoding="utf-8") as rejected:
      total = 0
      valid_count = 0
      rejected_count = 0
      for line in f:
        if not line.strip():
            continue
        total += 1
        record = line.split(';')
        Name, Phone, Email=record
        name, phone, email = clean_record(Name, Phone, Email)
        errors = validd(phone, email)        
        if not errors:
            print(f'{name} -->valid')
            valid_count += 1
            clean.write(f"{name};{phone};{email}\n")
        else:
            print(f'{name} --> {errors}')
            rejected_count += 1
            rejected.write(f"{name}-->{errors}\n")

print(f"Total: {total} | Valid: {valid_count} | Rejected: {rejected_count}")
