"""Lets notebook cells contain plain SQL. You don't need to read this file to do the lesson.

%%sql        runs the SQL in the cell and shows the result
%%sql 2.1    does the same, then checks it against exercise 2.1
"""

import html
import sqlite3

from IPython.core.magic import register_cell_magic
from IPython.display import display

COLUMNS = ["id", "customer", "item", "city", "price", "rating"]

# Invented data: 12 orders from a food delivery app.
ORDERS = [
    (1, "Asha", "Dosa", "Bengaluru", 120, 5),
    (2, "Kabir", "Biryani", "Delhi", 280, 4),
    (3, "Meera", "Momos", "Delhi", 90, 3),
    (4, "Asha", "Biryani", "Bengaluru", 320, 5),
    (5, "Rohan", "Pizza", "Mumbai", 450, 2),
    (6, "Meera", "Dosa", "Delhi", 140, 4),
    (7, "Kabir", "Pizza", "Delhi", 400, 5),
    (8, "Zoya", "Momos", "Mumbai", 110, 4),
    (9, "Rohan", "Biryani", "Mumbai", 300, 3),
    (10, "Asha", "Momos", "Bengaluru", 100, 4),
    (11, "Zoya", "Pizza", "Mumbai", 380, 1),
    (12, "Kabir", "Momos", "Delhi", 80, 2),
]

# Exercise number -> (does the row order matter?, the rows we expect)
EXPECTED = {
    "1.1": (False, [(r[2], r[4]) for r in ORDERS]),
    "1.2": (False, [(r[1], r[3], r[5]) for r in ORDERS]),
    "1.4": (False, [("Dosa",), ("Biryani",), ("Momos",), ("Pizza",)]),
    "2.1": (False, [("Asha", "Dosa"), ("Asha", "Biryani"), ("Kabir", "Pizza")]),
    "2.2": (False, [("Momos", 90), ("Momos", 80)]),
    "3.1": (False, [("Rohan", 450), ("Kabir", 400), ("Zoya", 380)]),
    "3.2": (False, [("Biryani",), ("Momos",), ("Dosa",), ("Pizza",), ("Momos",)]),
    "4.1": (False, [("Meera", "Momos", 90), ("Kabir", "Momos", 80)]),
    "4.2": (False, [("Dosa", 120), ("Pizza", 450), ("Dosa", 140), ("Pizza", 400), ("Pizza", 380)]),
    "4.3": (False, [(2, "Delhi"), (3, "Delhi"), (5, "Mumbai"), (6, "Delhi"), (7, "Delhi"),
                    (8, "Mumbai"), (9, "Mumbai"), (11, "Mumbai"), (12, "Delhi")]),
    "4.4": (False, [("Rohan", "Pizza", 2), ("Zoya", "Pizza", 1)]),
    "5.1": (True, [("Momos", 80), ("Momos", 90), ("Momos", 100), ("Momos", 110), ("Dosa", 120),
                   ("Dosa", 140), ("Biryani", 280), ("Biryani", 300), ("Biryani", 320),
                   ("Pizza", 380), ("Pizza", 400), ("Pizza", 450)]),
    "5.2": (True, [("Pizza", 450), ("Pizza", 400), ("Pizza", 380)]),
    "5.3": (True, [("Zoya", 380)]),
    "5.4": (True, [("Pizza", 400), ("Biryani", 280), ("Dosa", 140), ("Momos", 90), ("Momos", 80)]),
    "6.1": (False, [(5,)]),
    "6.2": (False, [(540,)]),
    "6.3": (False, [(95,)]),
    "7.1": (False, [("Dosa", 2), ("Biryani", 3), ("Momos", 4), ("Pizza", 3)]),
    "7.2": (False, [("Asha", 540), ("Kabir", 760), ("Meera", 230), ("Rohan", 750), ("Zoya", 490)]),
    "7.3": (False, [("Bengaluru", 14 / 3), ("Delhi", 3.6), ("Mumbai", 2.5)]),
    "7.4": (True, [("Kabir", 760)]),
    "8.1": (True, [("Momos", 80)]),
    "8.2": (False, [("Asha",), ("Kabir",)]),
    "8.3": (False, [(6,)]),
    "8.4": (False, [("Dosa", 140), ("Biryani", 320), ("Momos", 110), ("Pizza", 450)]),
    "8.5": (True, [("Mumbai", 1240)]),
}


def fresh_database():
    """Build the orders table from scratch, so no cell can break it for the next one."""
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (id INTEGER, customer TEXT, item TEXT, city TEXT, price INTEGER, rating INTEGER)")
    db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?)", ORDERS)
    return db


def show_table(names, rows):
    """Display a result as a table, with a row count underneath."""
    count = f"{len(rows)} row" + ("" if len(rows) == 1 else "s")
    head = "".join(f"<th style='text-align:left'>{html.escape(n)}</th>" for n in names)
    body = "".join(
        "<tr>" + "".join(f"<td style='text-align:left'>{html.escape(str(v))}</td>" for v in row) + "</tr>"
        for row in rows
    )
    plain = "\n".join(" | ".join(str(v) for v in row) for row in [names, *rows])
    display(
        {
            "text/html": f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table><em>{count}</em>",
            "text/plain": f"{plain}\n({count})",
        },
        raw=True,
    )


def explain_error(message):
    """Turn a database error into a next step."""
    if "___" in message:
        return "There is still a blank ____ to fill in."
    if "no such column" in message:
        name = message.split(": ", 1)[-1]
        return (
            f"SQL looked for a column called {name} and there isn't one.\n"
            f"   Is it text? Then it needs single quotes, like 'Delhi'. If it is a column, check the spelling.\n"
            f"   The columns are: {', '.join(COLUMNS)}."
        )
    if "no such table" in message:
        return "The only table here is called orders. Check the name after FROM."
    if "syntax error" in message:
        return (
            "SQL could not read the sentence. The mistake is at that word or just before it.\n"
            "   Check for a missing or extra comma, and the order:\n"
            "   SELECT, FROM, WHERE, GROUP BY, ORDER BY, LIMIT."
        )
    if "incomplete input" in message:
        return "The query stops too early. Something is missing at the end."
    if "unrecognized token" in message:
        return "Look for a quote ' that was opened but never closed."
    if "one statement" in message:
        return "There are two queries in this cell. Keep one."
    return "Read the message once more, slowly. If it makes no sense, paste it to Claude."


def same(row_a, row_b):
    """Compare two rows, allowing small rounding differences in numbers."""
    if len(row_a) != len(row_b):
        return False
    for a, b in zip(row_a, row_b):
        both_numbers = isinstance(a, (int, float)) and isinstance(b, (int, float))
        if both_numbers and abs(a - b) > 0.01 or not both_numbers and a != b:
            return False
    return True


def same_rows(rows_a, rows_b):
    return len(rows_a) == len(rows_b) and all(same(a, b) for a, b in zip(rows_a, rows_b))


def check(number, rows):
    """Return a pass message, or a pointer to what is different."""
    order_matters, expected = EXPECTED[number]
    by_text = lambda row: [str(v) for v in row]
    sorted_match = same_rows(sorted(rows, key=by_text), sorted(expected, key=by_text))

    if sorted_match and (not order_matters or same_rows(rows, expected)):
        return f"✅ {number} passed"
    if sorted_match:
        return f"❌ {number}: the right rows, in the wrong order. Check ORDER BY (and DESC)."
    if rows and len(rows[0]) != len(expected[0]):
        return f"❌ {number}: your result has {len(rows[0])} column(s), we want {len(expected[0])}. Check the SELECT line."
    if len(rows) != len(expected):
        return f"❌ {number}: you got {len(rows)} row(s), we want {len(expected)}. Which rows are extra or missing?"
    if sorted(map(sorted, map(by_text, rows))) == sorted(map(sorted, map(by_text, expected))):
        return f"❌ {number}: the right columns, in a different order. Swap them in the SELECT line."
    return f"❌ {number}: the right size, but some values differ. Compare it with the expected table."


@register_cell_magic
def sql(line, cell):
    """Run one SQL query and, if an exercise number is given, check it."""
    number = line.strip()
    db = fresh_database()
    try:
        cursor = db.execute(cell)
        rows = cursor.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as error:
        print(f"⚠️ SQL says: {error}\n   {explain_error(str(error))}")
        return
    if cursor.description is None:
        print("Nothing to show yet. Write a SELECT query in this cell, then run it again.")
        return
    names = [column[0] for column in cursor.description]
    show_table(names, rows)
    if number in EXPECTED:
        print(check(number, rows))
    elif number:
        print(f"(There is no exercise {number} to check.)")


print("Ready. The table is called: orders")
