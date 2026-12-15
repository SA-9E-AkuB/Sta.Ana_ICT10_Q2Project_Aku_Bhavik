from pyscript import document

# Individual singers sets for each grade level
grade7 = {"Drake", "The Weeknd", "Bruno Mars", "Ariana Grande"}
grade8 = {"Kendrick Lamar", "Billie Eilish", "Lana Del Rey", "SZA"}
grade9 = {"The Beatles", "The Neighbourhood", "Arctic Monkeys", "Radiohead"}
grade10 = {"Tyler, The Creator", "Frank Ocean", "Taylor Swift", "Sabrina Carpenter"}

# Merge all grade sets into a single big set using the union operator (|)
master_set = grade7 | grade8 | grade9 | grade10


def update_display():
    """Sort master_set alphabetically and update the displayed list and total count."""
    document.getElementById("results").innerHTML = f"{'<br>'.join(sorted(master_set))}"
    document.getElementById("total").innerHTML = f"{len(master_set)}"


def add_artist(event):
    """Read first and last name inputs, add to master_set, and refresh the display."""
    global master_set

    # get the trimmed input values from the form fields
    first = document.getElementById("first_name").value.strip()
    last = document.getElementById("last_name").value.strip()
    new_artist = f"{first} {last}".strip()

    # Add non-empty inputs using set union so duplicates stay unique
    if new_artist:
        master_set = master_set | {new_artist}
        update_display()

    # clears thier answer after they click enter
    document.getElementById("first_name").value = ""
    document.getElementById("last_name").value = ""


# shows the updated list
update_display()