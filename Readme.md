# Spammer Detection and Fake User Identification on Social Networks

A Django-based web application for detecting spam content and fake users on social networking platforms like Twitter.

## Features
- User Registration and Authentication
- Tweet Posting with Sentiment Analysis
- Spam Detection using keyword analysis
- Fake User Identification
- Admin Panel for monitoring
- Trending Topics Analysis

## Installation
1. Clone the repository
2. Install requirements: `pip install -r requirements.txt`
3. Run migrations: `python manage.py migrate`
4. Create superuser: `python manage.py createsuperuser`
5. Run server: `python manage.py runserver`

## Usage
- Users can register, post tweets, and review content
- System automatically analyzes content for spam/fake detection
- Admin can monitor all users and content
