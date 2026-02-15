from fabric import Connection

with open('password.txt') as f:
    password = f.read().strip()

with open('mysql_password.txt') as f:
    mysql_password = f.read().strip()

connection = Connection(host='127.0.0.1', user='michaelokinyi', connect_kwargs={'password': password})

DB_NAME = "fabric_db"
SQL_DUMP_PATH = "/home/michaelokinyi/Fabric_automation_activity/school_db_dump.sql" 

def install_mysql():
    # Check if MySQL is already installed
    result = connection.run('which mysql', warn=True)
    if result.ok:
        print("MySQL is already installed, skipping...")
        return
    connection.run('sudo apt-get update -y')
    connection.run('sudo apt-get install -y mysql-server')
    connection.run('sudo systemctl start mysql')
    connection.run('sudo systemctl enable mysql')

def create_database():
    connection.run(f'mysql -u root -p{mysql_password} -e "CREATE DATABASE IF NOT EXISTS {DB_NAME};"')
    print("Fabric_db successfully added.")

def run_sql_dump():
    connection.run(f'mysql -u root -p{mysql_password} {DB_NAME} < {SQL_DUMP_PATH}')
    print("Database tables successfully created.")

install_mysql()
create_database()
run_sql_dump()