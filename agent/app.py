from contextlib import closing
import hashlib
import hmac
import os
import sqlite3

DB_PATH = "banco_de_dados.db"
PBKDF2_ITERATIONS = 600_000


def gerar_hash_senha(senha: str) -> str:
    """Gera um hash seguro (PBKDF2-HMAC-SHA256 com salt aleatório) para armazenamento."""
    salt = os.urandom(16)
    hash_bytes = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
    )
    return f"{salt.hex()}${hash_bytes.hex()}"


def verificar_senha(senha_fornecida: str, hash_armazenado: str) -> bool:
    """Valida a senha contra o hash armazenado usando comparação em tempo constante."""
    try:
        salt_hex, hash_hex = hash_armazenado.split("$", 1)
        salt = bytes.fromhex(salt_hex)
        hash_esperado = bytes.fromhex(hash_hex)
    except ValueError:
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256",
        senha_fornecida.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)


def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."
    if not usuario or not senha:
        return "Acesso Negado."

    with closing(sqlite3.connect(DB_PATH)) as conexao:
        with closing(conexao.cursor()) as cursor:
            # Consulta parametrizada: separa estruturalmente o comando SQL dos dados
            cursor.execute(
                "SELECT password_hash FROM usuarios WHERE username = ?",
                (usuario,),
            )
            resultado = cursor.fetchone()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"

    return "Acesso Negado."

    if not usuario or not senha:
        return "Acesso Negado."

    with closing(sqlite3.connect(DB_PATH)) as conexao:
        with closing(conexao.cursor()) as cursor:
            # Consulta parametrizada: separa estruturalmente o comando SQL dos dados
            cursor.execute(
                "SELECT password_hash FROM usuarios WHERE username = ?",
                (usuario,),
            )
            resultado = cursor.fetchone()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"

    return "Acesso Negado."