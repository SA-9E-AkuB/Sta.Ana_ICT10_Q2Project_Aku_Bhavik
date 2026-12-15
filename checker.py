from pyscript import document

# Dictionary connecting mostly everything such as agent numbers and uppercase names to (number, name, real_name, origin)
agent_database = {
    # Number keys
    "1": ("1", "Jett", "Sunwoo Han", "South Korea"),
    "2": ("2", "Reyna", "Zyanya Mondragón", "Mexico"),
    "3": ("3", "Omen", "Unknown", "Unknown"),
    "4": ("4", "Iso", "Li Zhao Yu", "China"),
    "5": ("5", "Fade", "Hazal Eyletmez", "Turkey"),
    "6": ("6", "Sova", "Sasha Novikov", "Russia"),
    "7": ("7", "Viper", "Sabine Callas", "United States"),
    "8": ("8", "Killjoy", "Klara Böhringer", "Germany"),
    "9": ("9", "Cypher", "Aamir El Amari", "Morocco"),
    "10": ("10", "Chamber", "Vincent Fabron", "France"),

    # Uppercase name keys for case-insensitive matching
    "JETT": ("1", "Jett", "Sunwoo Han", "South Korea"),
    "REYNA": ("2", "Reyna", "Zyanya Mondragón", "Mexico"),
    "OMEN": ("3", "Omen", "Unknown", "Unknown"),
    "ISO": ("4", "Iso", "Li Zhao Yu", "China"),
    "FADE": ("5", "Fade", "Hazal Eyletmez", "Turkey"),
    "SOVA": ("6", "Sova", "Sasha Novikov", "Russia"),
    "VIPER": ("7", "Viper", "Sabine Callas", "United States"),
    "KILLJOY": ("8", "Killjoy", "Klara Böhringer", "Germany"),
    "CYPHER": ("9", "Cypher", "Aamir El Amari", "Morocco"),
    "CHAMBER": ("10", "Chamber", "Vincent Fabron", "France"),
}


def search_agent(event):
    """Look up the user's input in agent_database and render the matching record."""
    result_box = document.getElementById("result")

    # Normalize input by cutting dowwn the whitespace and converting to uppercase
    user_input = document.getElementById("agent_input").value.strip().upper()

    if user_input in agent_database:
        info = agent_database[user_input]
        result_box.innerHTML = f"""
        <b>Agent Number:</b> {info[0]}<br>
        <b>Agent Name:</b> {info[1]}<br>
        <b>Real Name:</b> {info[2]}<br>
        <b>Origin:</b> {info[3]}
        """
    else:
        # show message not found if nothing matches
        result_box.innerHTML = (
            f"<span class='text-warning'>'{user_input}' is not found in the database.</span>"
        )