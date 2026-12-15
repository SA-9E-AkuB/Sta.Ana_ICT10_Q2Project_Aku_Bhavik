from pyscript import document

# Sets of singers put togther by grade level from Drill 2
grade7 = {"Drake", "The Weeknd", "Bruno Mars", "Ariana Grande"}
grade8 = {"Kendrick Lamar", "Billie Eilish", "Lana Del Rey", "SZA"}
grade9 = {"The Beatles", "The Neighbourhood", "Arctic Monkeys", "Radiohead"}
grade10 = {"Tyler, The Creator", "Frank Ocean", "Taylor Swift", "Sabrina Carpenter"}

# adding all grade sets into one big set using set union (|)
master_set = grade7 | grade8 | grade9 | grade10


def verify_candidate(event):
    """Run when the Verify Candidate button is clicked and display membership status."""
    # Read and clean first and last name inputs from the page
    first = document.getElementById("first_name").value.strip().title()
    last = document.getElementById("last_name").value.strip().title()
    full_name = f"{first} {last}".strip()

    # checks if the full name is actually in the list
    is_member = full_name in master_set

    # Maps the boolean answers result to its message
    messages = {
        True: f"Congratulations {full_name}! You are now part of the Singing club.",
        False: f"Sorry {full_name}, your name is not on the list.",
    }

    # Updates the result and reset input fields
    document.getElementById("results").innerText = messages[is_member]
    document.getElementById("first_name").value = ""
    document.getElementById("last_name").value = ""