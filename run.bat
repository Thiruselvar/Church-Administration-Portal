@echo off
start chrome http:127.0.0.1:8000/
E:
cd E:\LC Software\lc_church
py manage.py runserver 127.0.0.1:8000
pause