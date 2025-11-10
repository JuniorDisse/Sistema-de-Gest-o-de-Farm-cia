import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QMessageBox
from PySide6.QtCore import Qt, Signal  # Importe o Signal

# Imports dos seus arquivos .ui (Estão corretos)
from main_window import Ui_MainWindow
from login_window import Ui_Login
from cadastro_medicamento import Ui_CadastrarMedicamento
# O 'import resourcefiles_rc' não é necessário aqui, pois 'main_window.py' já o importa.


class LoginWindow(QWidget):
    # 1. Crie um sinal que a classe pode emitir
    # Ele será emitido quando o login for bem-sucedido.
    login_sucesso = Signal()

    def __init__(self):
        super().__init__()
        self.ui = Ui_Login()
        self.ui.setupUi(self)
        
        # Conectar sinais e slots
        self.ui.btn_login.clicked.connect(self.fazer_login)
        
        # (Opcional) Permitir login com a tecla "Enter"
        self.ui.txt_user.returnPressed.connect(self.fazer_login)
        self.ui.txt_password.returnPressed.connect(self.fazer_login)
        
    def fazer_login(self):
        usuario = self.ui.txt_user.text()
        senha = self.ui.txt_password.text()
        
        # --- Lógica de Validação ---
        # No futuro, aqui você deve checar no banco de dados.
        # Por enquanto, usaremos um login fixo para teste:
        
        if usuario == "admin" and senha == "admin":
            # 2. Se o login estiver correto:
            self.login_sucesso.emit()  # Emita o sinal!
            self.close()               # Feche a janela de login
        else:
            # 3. Se o login estiver errado:
            QMessageBox.warning(self, "Erro de Login", "Usuário ou senha incorretos.")
            self.ui.txt_password.clear() # Limpa apenas a senha


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.conectar_botoes()
        
        # Guardar referência da janela de cadastro para ela não "sumir"
        self.cadastro_window = None

    def conectar_botoes(self):
        # Navegação entre páginas
        self.ui.btnVendas.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(3))
        self.ui.btnVendas_2.connect(lambda: self.ui.stackedWidget.setCurrentIndex(3))
        self.ui.btnUsuario.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(1))
        self.ui.btnUsuario_2.connect(lambda: self.ui.stackedWidget.setCurrentIndex(1))
        self.ui.btnEstoque.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(2))
        self.ui.btnEstoque_2.connect(lambda: self.ui.stackedWidget.setCurrentIndex(2))
        
        # Botões voltar
        self.ui.btnVoltar.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(0))
        self.ui.btnVoltar_2.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(0))
        self.ui.btnVoltarVendas.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(0))
        
        # Cadastro de medicamento
        self.ui.btnNovoProduto.clicked.connect(self.abrir_cadastro_medicamento)
        
    def abrir_cadastro_medicamento(self):
        if self.cadastro_window is None:
            self.cadastro_window = CadastroMedicamentoWindow()
        
        # Mostre a janela
        self.cadastro_window.show()


class CadastroMedicamentoWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_CadastrarMedicamento()
        self.ui.setupUi(self)
        
        # Conectar botões
        self.ui.btnCadastrar.clicked.connect(self.cadastrar_medicamento)
        self.ui.btnLimpar.clicked.connect(self.limpar_campos)
        self.ui.btnVoltar.clicked.connect(self.close) # 'close' é o slot para fechar QWidget
        
    def cadastrar_medicamento(self):
        nome = self.ui.lineEdit_nome.text()
        preco_compra = self.ui.lineEdit_preco_compra.text()
        preco_venda = self.ui.lineEdit_preco_venda.text()
        quantidade = self.ui.spinBox_quantidade.value()
        fornecedor = self.ui.comboBox_fornecedor.currentText()
        validade = self.ui.dateEdit_validade.date().toString("dd/MM/yyyy")
        
        # (Validação e lógica de banco de dados iria aqui)
        
        print(f"Medicamento cadastrado: {nome}")
        QMessageBox.information(self, "Sucesso", f"Medicamento '{nome}' cadastrado!")
        self.limpar_campos()
        
    def limpar_campos(self):
        self.ui.lineEdit_nome.clear()
        self.ui.lineEdit_preco_compra.clear()
        self.ui.lineEdit_preco_venda.clear()
        self.ui.spinBox_quantidade.setValue(1)
        self.ui.comboBox_fornecedor.setCurrentIndex(0)
        self.ui.lineEdit_codigo.clear()


# --- Bloco Principal (Controlador da Aplicação) ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # 1. Crie *ambas* as janelas no escopo principal.
    #    Isso evita que elas sejam deletadas pela memória (garbage collector).
    login_window = LoginWindow()
    main_window = MainWindow()

    # 2. Crie a função que faz a troca de janelas
    def mostrar_main_window():
        main_window.show()

    # 3. Conecte o sinal da janela de login à função que mostra a janela principal
    login_window.login_sucesso.connect(mostrar_main_window)
    
    # 4. Mostre a janela de login para começar
    login_window.show()
    
    sys.exit(app.exec())