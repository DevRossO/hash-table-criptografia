import hashlib
import os

banco_usuarios = {}

def cadastrar_usuario(usuario, senha_pura):
    salt = os.urandom(16)

    hash_senha = hashlib.pbkdf2_hmac(
        'sha256',
        senha_pura.encode('utf-8'),
        salt,
        100000
    )
    
    banco_usuarios[usuario] = {
        'salt': salt,
        'hash': hash_senha
    } 
    print(f"[Cadastro] Usuário '{usuario}' cadastrado com sucesso")

def realizar_login(usuario, senha_digitada):
    if usuario not in banco_usuarios:
        print(f"[Login] Erro: Usuário '{usuario}' não encontrado no banco.")
        return False
    
    salt_salvo = banco_usuarios[usuario]['salt']
    hash_salvo = banco_usuarios[usuario]['hash']

    novo_hash = hashlib.pbkdf2_hmac(
        'sha256',
        senha_digitada.encode('utf-8'),
        salt_salvo,
        100000 
    )

    if novo_hash == hash_salvo:
        print(f"[Login] Sucesso! Usuário '{usuario}' autenticado.")
        return True
    else:
        print(f"[Login] Erro: Senha incorreta para o usuário '{usuario}'")
        return False

def simular_git_hash(conteudo_arquivo):
    return hashlib.sha1(conteudo_arquivo.encode('utf-8')).hexdigest()

class Bloco:
    def __init__(self, indice, dados, hash_anterior):
        self.indice = indice
        self.dados = dados
        self.hash_anterior = hash_anterior
        self.hash_atual = self.calcular_hash()

    def calcular_hash(self):
        conteudo_bloco = f"{self.indice}{self.dados}{self.hash_anterior}"
        return hashlib.sha256(conteudo_bloco.encode('utf-8')).hexdigest()


class Blockchain:
    def __init__(self):
        self.cadeia = []
        self.criar_bloco(dados="Bloco Gênese - Origem", hash_anterior="0000000000000000")

    def criar_bloco(self, dados, hash_anterior=None):
        if hash_anterior is None:
            hash_anterior = self.cadeia[-1].hash_atual
        
        novo_bloco = Bloco(len(self.cadeia), dados, hash_anterior)
        self.cadeia.append(novo_bloco)
        return novo_bloco
    
    def verificar_integridade(self):
        for i in range(1, len(self.cadeia)):
            bloco_atual = self.cadeia[i]
            bloco_anterior = self.cadeia[i - 1]

            if bloco_atual.hash_atual != bloco_atual.calcular_hash():
                print(f"[Alerta] Quebra de integridade: Bloco {i} foi modificado internamente!")
                return False
            
            if bloco_atual.hash_anterior != bloco_anterior.hash_atual:
                print(f"[Alerta] Quebra de encadeamento: Link entre Bloco {i-1} e Bloco {i} quebrado!")
                return False
            
        return True
    
    def exibir_cadeia(self):
        for bloco in self.cadeia:
            print(f"Bloco {bloco.indice} | Dados: {bloco.dados}")
            print(f"  -> Hash Anterior: {bloco.hash_anterior[:16]}...")
            print(f"  -> Hash Atual   : {bloco.hash_atual[:16]}...\n")


if __name__ == "__main__":
    print("--- PARTE 1: SIMULAÇÃO DE SENHAS COM SALT ---")
    cadastrar_usuario("maria", "123456")

    realizar_login("maria", "senha_errada")
    realizar_login("maria", "123456")
    print("-" * 50 + "\n")

    print("--- PARTE 2: SIMULAÇÃO DE GIT (EFEITO AVALANCHE) ---")
    versao1 = "versao 1 do arquivo"
    versao2 = "versao 1 do arquivo!" 
    
    hash_v1 = simular_git_hash(versao1)
    hash_v2 = simular_git_hash(versao2)
    
    print(f"Conteúdo 1: '{versao1}' -> SHA-1: {hash_v1}")
    print(f"Conteúdo 2: '{versao2}' -> SHA-1: {hash_v2}")
    print("Percebeu o Efeito Avalanche? Um '!' mudou o hash por completo.")
    print("-" * 50 + "\n")

    print("--- PARTE 3: SIMULAÇÃO DE BLOCKCHAIN ---")
    blockchain = Blockchain()
    blockchain.criar_bloco("Felipe pagou 10 BTC para Professor Pablo")
    blockchain.criar_bloco("Professor Pablo pagou 5 BTC para Maria")
    
    print("Estado inicial da Blockchain:")
    blockchain.exibir_cadeia()
    print(f"A Blockchain é válida? {blockchain.verificar_integridade()}\n")
    
    print("💥 ATAQUE MALICIOSO FRAUDULENTO NO BLOCO 1...")
    blockchain.cadeia[1].dados = "Felipe pagou 1000 BTC para Hacker"
    
    print(f"A Blockchain ainda é válida após a fraude? {blockchain.verificar_integridade()}")