"""
==========================================================
Title: Animal Shelter CRUD Module
Author: Grant McCord
Date: August 3, 2025
Course: CS-340 Client/Server Development

Description:
    This module provides Create, Read, Update, and Delete (CRUD)
    functionality for the Animal Shelter MongoDB database. The class
    connects to the AAC database and allows insertion, retrieval,
    modification, and removal of documents from the animals collection.
==========================================================
"""

# animal_shelter.py

from pymongo import MongoClient
from bson.objectid import ObjectId

class AnimalShelter(object):
    """
    Provides Create, Read, Update, and Delete (CRUD) operations
    for the animals collection in the AAC MongoDB database.
    """

    def __init__(self, user, password):
        HOST = 'nv-desktop-services.apporto.com'
        PORT = 30997
        DB = 'AAC'
        COL = 'animals'

        # Initialize Connection
        try:
            print("Attempting to connect to MongoDB...")
            self.client = MongoClient(f'mongodb://{user}:{password}@{HOST}:{PORT}')
            print("MongoDB client created successfully.")

            self.database = self.client[DB]
            print(f"Connected to database: {DB}")

            self.collection = self.database[COL]
            print(f"Using collection: {COL}")
           

        except Exception as e:
            print(f"Error connecting to MongoDB: {e}")
            raise

    def test_connection(self):
        """
        Test the MongoDB connection by running a simple query.
        Returns True if the database responds, False otherwise.
        """
        try:
            test_doc = self.collection.find_one()
            if test_doc is not None:
                print("Database connection test successful.")
            else:
                print("Database connection successful, but no documents found.")
            return True
        except Exception as e:
            print(f"Database connection test failed: {e}")
            return False

    def create(self, data):
        """
        Insert a document into the animals collection.
        Returns True if insert is successful, False otherwise.

        Example:
        # Insert a new animal record
        new_animal = {"animal_id": "A123456", "name": "TJ", "species": "Dog"}
        result = shelter.create(new_animal)
        print("Insert successful:", result)
        """
        if data is not None:
            try:
                self.collection.insert_one(data)
                return True
            except Exception as e:
                print(f"Insert failed: {e}")
                return False
        else:
            raise Exception("Nothing to save, because data parameter is empty")

    def read(self, query):
        """
        Query documents from the animals collection based on a filter.
        Returns a list of documents or an empty list if the query fails.

        Example:
        # Find all dogs in the collection
        dogs = shelter.read({"species": "Dog"})
        for dog in dogs:
            print(dog)
        """
        if query is not None:
            try:
                cursor = self.collection.find(query)
                return list(cursor)
            except Exception as e:
                print(f"Query failed: {e}")
                return []
        else:
            raise Exception("Nothing to read, because query parameter is empty")

    def update(self, query, new_values, multiple=False):
        """
        Update documents in the animals collection based on a filter.
        Returns the number of documents modified.
        """
        if query is not None and new_values is not None:
            try:
                update_doc = {"$set": new_values}
                if multiple:
                    result = self.collection.update_many(query, update_doc)
                else:
                    result = self.collection.update_one(query, update_doc)
                return result.modified_count
            except Exception as e:
                print(f"Update failed: {e}")
                return 0
        else:
            raise Exception("Both query and new_values parameters are required")

    def delete(self, query):
        """
        Delete a document from the animals collection based on a filter.
        Returns the number of documents deleted.

        Example:
        # Delete all documents where animal_id is "A123456"
        deleted_count = shelter.delete({"animal_id": "A123456"})
        print(f"{deleted_count} document(s) deleted.")
        """
        if query is not None:
            try:
                result = self.collection.delete_one(query)
                return result.deleted_count
            except Exception as e:
                print(f"Delete failed: {e}")
                return 0
        else:
            raise Exception("Query parameter is required for delete")
