import tkinter, pyperclip, json
from random import randint, choice, shuffle
from tkinter import END, messagebox

FILE_PATH = ""
YOUR_EMAIL = ""

# ----------------------------------- Search ------------------------------------ #
def find_password():
    pass_for_web = website_entry.get()

    if len(pass_for_web.strip()) == 0:
        messagebox.showerror("Error", "Please enter a website.")
        return

    try:
        with open(FILE_PATH, "r") as data_file:
            loaded_data = json.load(data_file)

            if not loaded_data:
                messagebox.showerror("Error", "No data found")

            if pass_for_web in loaded_data:
                email = loaded_data[pass_for_web]["email"]
                password = loaded_data[pass_for_web]["password"]
                messagebox.showinfo(title=pass_for_web, message=f"Email: {email}\nPassword: {password}")
            else:
                messagebox.showerror("Not Found", f"No entry found for '{pass_for_web}'.")

    except FileNotFoundError:
        with open(FILE_PATH, "w") as data_file:
            json.dump({}, data_file)  # create empty JSON file
        messagebox.showerror("File Not Found", f"{FILE_PATH} file was missing and has been created.")

    except json.JSONDecodeError:
        messagebox.showerror("Corrupt File", f"{FILE_PATH} exists but does not contains values entered.")
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password_generate():
    password_entry.delete(0, END)
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    letter_list = [choice(letters) for _ in range(randint(8, 10))]
    symbol_list = [choice(symbols) for _ in range(randint(2, 4))]
    number_list = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = letter_list + symbol_list + number_list
    shuffle(password_list)

    password = "".join(password_list)
    pyperclip.copy(password)
    password_entry.insert(0, password)
    messagebox.showinfo(title="COPIED", message="Password has been copied into your clipboard!")
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():

    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
            "email": email,
            "password": password,
        }
    }

    if len(website) == 0 or len(email) == 0 or len(password) == 0:
        messagebox.showerror(title="Error", message="Please fill all the required fields")

    else:
        try:
            with open(FILE_PATH, "r") as file:
                #Reading old data
                data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            data = {}

        # Updating old data with new data
        data.update(new_data)

        with open(FILE_PATH, "w") as file:
            #Saving updated data
            json.dump(data, file, indent=4)
        website_entry.delete(0, END)
        password_entry.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #
window = tkinter.Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = tkinter.Canvas(width=200, height=200, highlightthickness=0)
logo_img = tkinter.PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(column=1, row=0)

# Website
website_label = tkinter.Label(text="Website:")
website_label.grid(column=0, row=1, sticky="e")

website_entry = tkinter.Entry(width=21)
website_entry.grid(column=1, row=1, sticky="w")

search_button = tkinter.Button(text="Search", width=13, command=find_password)
search_button.grid(column=2, row=1, padx=5)

# Email/Username
email_label = tkinter.Label(text="Email/Username:")
email_label.grid(column=0, row=2, sticky="e")

email_entry = tkinter.Entry(width=39)
email_entry.grid(column=1, row=2, columnspan=2, sticky="w")
email_entry.insert(0, YOUR_EMAIL)

# Password
password_label = tkinter.Label(text="Password:")
password_label.grid(column=0, row=3, sticky="e")

password_entry = tkinter.Entry(width=21)
password_entry.grid(column=1, row=3, sticky="w")

password_generate_button = tkinter.Button(text="Generate Password", command=password_generate)
password_generate_button.grid(column=2, row=3, padx=5)

# Add Button
add_button = tkinter.Button(text="Add", width=36, command=save)
add_button.grid(column=1, row=4, columnspan=2, pady=10)

window.mainloop()
