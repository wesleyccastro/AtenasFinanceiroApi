import mysql.connector
from mysql.connector import Error
from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv()


class Database:
    """Classe para gerenciar conexões com o banco de dados MySQL"""

    def __init__(self):
        self.host = os.getenv("DB_HOST", "localhost")
        self.port = os.getenv("DB_PORT", "3306")
        self.user = os.getenv("DB_USER", "root")
        self.password = os.getenv("DB_PASSWORD", "")
        self.database = os.getenv("DB_NAME", "atenas_db")
        self.connection: Optional[mysql.connector.connection.MySQLConnection] = None

    def connect(self):
        """Estabelece conexão com o banco de dados"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if self.connection.is_connected():
                return self.connection
        except Error as e:
            print(f"Erro ao conectar ao MySQL: {e}")
            raise e

    def disconnect(self):
        """Fecha a conexão com o banco de dados"""
        if self.connection and self.connection.is_connected():
            self.connection.close()

    def get_connection(self):
        """Retorna a conexão atual ou cria uma nova"""
        if not self.connection or not self.connection.is_connected():
            return self.connect()
        return self.connection

    def execute_query(self, query: str, params: tuple = None):
        """Executa uma query que não retorna resultados (INSERT, UPDATE, DELETE)"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            cursor.execute(query, params or ())
            connection.commit()
            last_id = cursor.lastrowid
            cursor.close()
            return last_id
        except Error as e:
            print(f"Erro ao executar query: {e}")
            raise e

    def fetch_one(self, query: str, params: tuple = None):
        """Executa uma query e retorna um único resultado"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            result = cursor.fetchone()
            cursor.close()
            return result
        except Error as e:
            print(f"Erro ao buscar dados: {e}")
            raise e

    def fetch_all(self, query: str, params: tuple = None):
        """Executa uma query e retorna todos os resultados"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            results = cursor.fetchall()
            cursor.close()
            return results
        except Error as e:
            print(f"Erro ao buscar dados: {e}")
            raise e


# Instância global do banco de dados
db = Database()

