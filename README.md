# Parayil Borewells Website

A professional Django-based website for **Parayil Borewells**, a borewell drilling and plumbing services company based in Manarcaud, Kottayam, Kerala.

## Overview

Custom-built freelance project showcasing services, team, gallery, testimonials, and contact functionality with an admin dashboard for content management.

## Tech Stack

- **Backend**: Django 5.2.8
- **Database**: SQLite
- **Frontend**: Bootstrap 5, Custom CSS, JavaScript
- **Template Engine**: Django Templates

## Features

- Hero section with call-to-action
- Services & pricing display
- Project gallery (photos & videos)
- Client testimonials
- Founder profiles
- Contact form with email notifications
- Google Maps integration
- Responsive design
- Admin dashboard for content management

## Installation

1. **Setup virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install django pillow
   ```

3. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

4. **Create admin user**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run server**
   ```bash
   python manage.py runserver
   ```

6. **Access the site**
   - Website: `http://127.0.0.1:8000/`
   - Admin: `http://127.0.0.1:8000/admin/`

## Admin Panel

Manage content at `/admin/`:
- Company info, services, gallery
- Testimonials, founder profiles
- Contact messages

## Database

- **SQLite** (`db.sqlite3`) for development
- Migrations stored in `borewells/migrations/`
- Data can be backed up using: `python manage.py dumpdata > backup.json`

## License

Custom freelance project for Parayil Borewells. All rights reserved.

---

**Version**: 1.0 | **Django**: 5.2.8 | **Last Updated**: November 19, 2025
