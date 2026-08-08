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
