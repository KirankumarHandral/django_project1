🌐 Django API Testing Project — Using Postman

This project demonstrates how to build and test API integrations in a Django application using Postman. It focuses on consuming external REST APIs and rendering the fetched data in templates or as JSON responses.

📖 Overview

The project is a Django-based web application designed to fetch and display live data from public APIs. It integrates two main data sources:

User API – Retrieves user details from JSONPlaceholder (a free public API for testing).

Countries API – Retrieves a list of countries and related details from the REST Countries API.

These APIs are accessed using Python’s Requests library and displayed through Django views and templates.

🧠 Key Concepts

Django Views: Handle HTTP requests and fetch external API data.

Requests Library: Used to make RESTful API calls to third-party endpoints.

Templates: Render fetched data dynamically in the frontend.

Postman: Used for manual and automated testing of API endpoints.

⚙️ Application Flow

The Django server handles incoming requests through configured URLs.

Each view sends a GET request to the external API using the Requests module.

The API response is parsed from JSON and either rendered in a template or returned as a JSON response.

Developers can verify each endpoint’s functionality using Postman.

🧩 Features

Fetches live user data from JSONPlaceholder.

Retrieves and displays global country data from REST Countries.

Demonstrates Django’s ability to integrate external REST APIs.

Supports both HTML-rendered and JSON-style API responses.

Easily testable with Postman or other REST clients.

🧪 Testing with Postman

Postman is used to test each endpoint of the Django project. Developers can:

Verify that API endpoints return a 200 OK status.

Inspect response bodies for correct structure and content.

Write Postman test scripts to automate response validation.

Export collections for team sharing or CI/CD integration with Newman.

🗂️ Folder Structure (Conceptual)

manage.py – Django command-line utility.

views.py – Contains the logic to fetch and render external API data.

templates/ – Holds HTML templates for rendering responses.

urls.py – Maps URLs to view functions.

📋 Example Endpoints

/users/ – Fetches and displays user data from JSONPlaceholder.

/countries/ – Fetches and displays data from the REST Countries API.

🧰 Tools & Technologies

Python 3.x

Django Framework

Requests Library

Postman / Newman

REST APIs

🚀 Purpose

This project serves as a simple yet practical example for developers learning how to:

Integrate external APIs in Django.

Handle JSON data.

Write clean, testable view logic.

Use Postman for API verification and debugging.

🧾 License

This project is open-source and free to use for educational and development purposes.
