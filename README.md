# Python MCP E-Commerce Server

This project demonstrates how to build a Model Context Protocol (MCP) server in Python, enabling AI agents to interact with an e-commerce system. By leveraging the MCP framework, the server exposes tools that allow AI models to perform tasks such as retrieving customer information, checking inventory, and fetching order details.

## Table of Contents

- [Overview](#overview)
- [Installation](#installation)
- [Usage](#usage)
- [Tools](#tools)
- [Testing](#testing)
- [Contributing](#contributing)
- [License](#license)

## Overview

The Model Context Protocol (MCP) is an open standard that allows AI models to interact with external systems in a standardized way. This project implements an MCP server that connects an AI agent to an e-commerce backend, providing real-time data access.

## Installation

To set up the project locally:

1. Clone the repository:

   ```bash
   git clone https://github.com/HuzaifaAshfaque/python-mcp.git
   cd python-mcp
Create and activate a virtual environment:

bash
Copy code
python -m venv .venv
# On Windows:
.\.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
Install the required dependencies:

bash
Copy code
pip install -r requirements.txt
Usage
To run the MCP server:

bash
Copy code
python main.py
The server will start and listen for incoming requests from an AI agent.

Tools
The following tools are available through the MCP server:

get_customer_info(customer_id: str): Retrieves customer information by ID.

get_order_details(order_id: str): Fetches details of a specific order.

check_inventory(product_name: str): Checks the inventory for a product by name.

get_customer_ids_by_name(customer_name: str): Retrieves customer IDs by full name.

get_orders_by_customer_id(customer_id: str): Fetches orders associated with a customer ID.

print_customer_with_most_orders(): Identifies and displays the customer with the most orders.

Testing
To test the server:

Install the testing dependencies:

bash
Copy code
pip install -r requirements-dev.txt
Run the tests:

bash
Copy code
pytest
Contributing
Contributions are welcome! Please fork the repository, create a new branch, and submit a pull request with your changes.

License
This project is licensed under the MIT License.

pgsql
Copy code

You can now copy all of this and save it as `README.md` in your project folder.  

If you want, I can also **add a section with example commands for calling each MCP tool**, so anyone can test t
