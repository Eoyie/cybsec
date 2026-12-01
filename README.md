# cybsec
Cybsec course project based on Django polls tutorial app

## Quick instructions

1. Create and active a virtual environment (for example)
   ```
   python3 -m venv venv
   source venv/bin/activate 
   ```
2. Run the following commands in your virtual enviroment

   ```
   pip3 install -r requirements.txt # in same directory as requirements.txt
   ```
   ```
   python3 manage.py migrate         # in same directory as manage.py ...
   python3 manage.py createsuperuser
   ```
3. Start the server
   
   ```
   python3 manage.py runserver
   ```

3. Open a browser to `http://127.0.0.1:8000/admin/` to open the admin site
4. Create a new polls (Questions) with choices
5. Open tab to `http://127.0.0.1:8000` to see the main page
