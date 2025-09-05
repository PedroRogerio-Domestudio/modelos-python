import subprocess

def main():
    print("🔧 Formatando com isort...")
    subprocess.run(["isort", "src/projetos"])

    print("🖤 Formatando com black...")
    subprocess.run(["black", "src/projetos"])

    print("🧹 Limpando com ruff...")
    subprocess.run(["ruff", "check", "src/projetos", "--fix"])

    print("✅ Código formatado com sucesso!")
