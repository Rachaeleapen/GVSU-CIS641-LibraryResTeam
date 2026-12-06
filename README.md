# Library Res Team

We wanted to create a library reservation webapp that allow users to log in and create reservations easily.  

## Team Members and Roles

* [Rachael Eapen](https://github.com/Rachaeleapen/CIS641-HW2-Eapen) 
* [Amith Kumar Das Orko](https://github.com/amitorko/CIS641-HW2-Orko.git)
* [Lilly Jackson](https://github.com/lillyjacks/CIS641-HW2-Jackson) 


# Library Reservation System – Setup and Run Instructions

## 1. Clone the Repository

Clone the repository from GitHub:

```bash
git clone https://github.com/Rachaeleapen/GVSU-CIS641-LibraryResTeam.git
```

Navigate into the project directory:

```bash
cd GVSU-CIS641-LibraryResTeam
```

## 2. Install Dependencies

Install the required Python dependencies:

```bash
python3 -m pip install "streamlit[auth]==1.65.0"
```

Make sure PostgreSQL and the required Python database driver (`psycopg`) are also installed.

## 3. Configure the PostgreSQL Database Password

The application requires a PostgreSQL password to connect to the database.

If you have not already created a password for your local PostgreSQL installation, follow these steps.

1. Open the PostgreSQL command-line interface:

   ```bash
   sudo -u postgres psql
   ```

2. Set a password for the PostgreSQL user:

   ```sql
   \password postgres
   ```

3. Enter and confirm your new password when prompted.

4. Exit PostgreSQL:

   ```sql
   \q
   ```

### Set the DB_PASSWORD Environment Variable

The application expects a `DB_PASSWORD` environment variable.

From your project directory, set the variable using the password you just created:

```bash
export DB_PASSWORD='your_postgres_password'
```

**Important:** This environment variable is temporary and only applies to the current terminal session. If you open a new terminal, you will need to set it again before running the application.

## 4. Configure Streamlit Secrets

The application uses Streamlit secrets to store Google OAuth credentials and authentication configuration.

Inside the project directory, create a `.streamlit` directory if one does not already exist:

```bash
mkdir -p .streamlit
```

Create the secrets file:

```bash
vim .streamlit/secrets.toml
```

Add the following configuration:

```toml
[auth]
redirect_uri = "http://localhost:8501/oauth2callback"
cookie_secret = "YOUR_COOKIE_SECRET"
client_id = "YOUR_GOOGLE_CLIENT_ID"
client_secret = "YOUR_GOOGLE_CLIENT_SECRET"
server_metadata_url = "https://accounts.google.com/.well-known/openid-configuration"
```

Replace the placeholder values with your own credentials.

### Obtaining Google OAuth Credentials

Each developer needs to contact Rachael Eapen for the google client credentials.
Copy the obtained Client ID and Client Secret into your `secrets.toml` file.

Keep the redirect_uri and the server_metadata_url the same as the one in the example above.

For `cookie_secret`, generate a unique random secret string using the code below.

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

**Important:** Do not share your cookie secret, and never commit your `secrets.toml` file to GitHub.

## 5. Run the Streamlit Application

Once the database password and Streamlit secrets are configured, navigate to the project root directory.

First, set your database password if you opened a new terminal:

```bash
export DB_PASSWORD='your_postgres_password'
```

Start the application:

```bash
python3 -m streamlit run website/app.py
```

Streamlit should start the local development server and display a URL similar to:

```
http://localhost:8501
```

Open this URL in your web browser to access the Library Reservation System.

## 6. Stopping the Application

To stop the Streamlit application, return to the terminal running the application and press:

```
CTRL + C
```

## 7. Important Notes

- Each developer must configure their own local PostgreSQL password.
- Each developer must create their own `.streamlit/secrets.toml` file.
- The `DB_PASSWORD` environment variable must be set each time a new terminal session is opened.
- The `.streamlit/secrets.toml` file should remain local and must be excluded from version control.
- The application runs locally at `http://localhost:8501`.


