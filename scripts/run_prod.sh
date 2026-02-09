#!/bin/bash
gunicorn src.main:app -k uvicorn.workers.UvicornWorker
