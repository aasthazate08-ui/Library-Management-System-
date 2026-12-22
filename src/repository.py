import sqlite3


def connect_database():
    connection = sqlite3.connect("library.db")
    return connection