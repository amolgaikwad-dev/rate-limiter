# Redis API Rate Limiter

A Django REST Framework API rate limiter using Redis for IP-based request tracking.

## Overview

This project implements a basic fixed-window API rate limiter using Redis.

Each client IP address is tracked in Redis, and requests are limited to a defined number within a 60-second window.

## Features

- IP-based request tracking
- Redis `INCR` for request counting
- Redis `EXPIRE` for time-based window
- 5 requests per 60 seconds
- HTTP `429 Too Many Requests` response
- Django REST Framework API

## Tech Stack

- Python
- Django
- Django REST Framework
- Redis

## How It Works

```text
Client Request
      ↓
Django API
      ↓
Client IP
      ↓
Redis Counter
      ↓
5 Requests / 60 Seconds
      ↓
 ┌───────────────┐
 │               │
 ≤ 5             > 5
 │               │
200 OK          429

## Current Status

🚧 **Work in Progress**

The basic Redis-based rate limiting functionality is currently working.

### Current Implementation

- IP-based rate limiting
- 5 requests per 60 seconds
- Redis request counter
- Redis TTL-based expiration
- HTTP 429 response after exceeding the limit

### Planned Improvements

- Reusable rate limiter component
- Configurable limits
- Authentication integration
- Automated tests
- Production-ready IP handling
- Docker support
- Deployment
