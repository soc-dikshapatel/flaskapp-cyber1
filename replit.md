# Pizza Menu Web Application

## Overview

This is a Flask-based web application for displaying a pizza menu system. The application allows users to browse all available pizzas, view detailed information about individual pizzas including their toppings, and learn about the website. It features a clean, responsive design using W3.CSS framework and serves as an educational project for web development concepts.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Web Framework
- **Flask**: Chosen as the web framework for its simplicity and ease of use for small to medium applications
- **Jinja2 templating**: Used for dynamic HTML generation with template inheritance for consistent layout
- **Template inheritance**: Implements a base layout template (`layout.html`) that other templates extend, promoting code reusability

### Database Layer
- **SQLite**: Lightweight, file-based database chosen for simplicity and ease of deployment
- **Direct SQL queries**: Uses raw SQL with sqlite3 module rather than an ORM for straightforward database operations
- **Database schema**: 
  - `Pizza` table: Contains pizza information (id, name, description, photo)
  - `Topping` table: Contains topping information (id, name)
  - `PizzaTopping` table: Junction table linking pizzas to their toppings (many-to-many relationship)

### Frontend Architecture
- **W3.CSS framework**: Provides responsive design and styling components
- **Component-based templates**: Separates header, navigation, and footer into reusable components
- **Static file serving**: CSS styles served from `/static/` directory
- **Responsive design**: Mobile-friendly layout using W3.CSS grid system

### Route Structure
- **Home route** (`/`): Landing page with general information
- **About route** (`/about`): Information about the website
- **Pizza listing** (`/all_pizzas`): Displays all pizzas in alphabetical order
- **Pizza details** (`/pizza/<id>`): Shows individual pizza information with toppings

### Error Handling
- **404 template**: Custom error page for missing pizzas
- **Database connection management**: Proper opening and closing of database connections

## External Dependencies

### Frontend Dependencies
- **W3.CSS**: External CSS framework hosted by W3Schools for styling and responsive design
- **Static assets**: Custom CSS file (`style.css`) for additional styling

### Backend Dependencies
- **Flask**: Python web framework
- **sqlite3**: Built-in Python module for database operations (no external dependency)

### Database
- **SQLite database file**: `pizza.db` - local file-based database
- **No external database server required**: Self-contained database solution

### Development Environment
- **Python runtime**: Requires Python with Flask installed
- **No additional external services**: Fully self-contained application