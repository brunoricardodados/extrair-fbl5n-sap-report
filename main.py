import win32com.client
import sys
import datetime

class SapAutomation:
    def __init__(self):
        self.connection = None
        self.session = None

    def connect_to_sap(self):
        """Conecta à instância do SAP GUI já aberta."""
        try:
            # Obtém o objeto da aplicação SAP GUI
            SapGuiAuto = win32com.client.GetObject("SAPGUI")
            application = SapGuiAuto.GetScriptingEngine
            
            # Pega a conexão atual (primeira disponível)
            self.connection = application.Children(0)
            
            # Pega a sessão ativa (primeira disponível)
            self.session = self.connection.Children(0)
            print("Conexão com SAP realizada com sucesso.")
            
        except Exception as e:
            print(f"Erro ao conectar com SAP: {e}")
            print("Verifique se o SAP está aberto e o Scripting habilitado.")
            sys.exit(1)

    def extract_fbl5n(self, company_code, layout_variant):
        """Executa a transação FBL5N e extrai os dados."""
        try:
            # 1. Chama a transação
            self.session.findById("wnd[0]/tbar[0]/okcd").text = "/nFBL5N"
            self.session.findById("wnd[0]").sendVKey(0) # ENTER

            # 2. Preenche os parâmetros da tela de seleção
            # Nota: Os IDs (ex: ctxtDD_KUNNR-LOW) podem variar conforme versão/tema do SAP.
            # Use o "Script Recording" do SAP para confirmar os IDs do seu ambiente.
            
            # Selecionar partidas em aberto
            self.session.findById("wnd[0]/usr/chkX_OPSEL").selected = True 
            
            # Data base (Key Date) - Hoje
            today = datetime.datetime.now().strftime("%d.%m.%Y")
            self.session.findById("wnd[0]/usr/ctxtPA_STIDA").text = today
            
            # Empresa (Company Code)
            self.session.findById("wnd[0]/usr/ctxtDD_BUKRS-LOW").text = company_code
            
            # Layout (Variante de exibição)
            if layout_variant:
                self.session.findById("wnd[0]/usr/ctxtPA_VARI").text = layout_variant

            # 3. Executar (F8)
            self.session.findById("wnd[0]/tbar[1]/btn[8]").press()

            print("Relatório gerado em tela. Iniciando exportação...")

            # 4. Exportar para Excel (Caminho padrão do menu: Lista -> Exportar -> Planilha)
            # Esses IDs de menu variam MUITO. O trecho abaixo é o padrão para ALV Grid.
            self.session.findById("wnd[0]/mbar/menu[0]/menu[3]/menu[1]").select() # List -> Export -> Spreadsheet

            # Lidar com os popups de salvar arquivo seria o próximo passo aqui,
            # variando conforme a configuração do usuário (Excel in Place vs Arquivo Local).
            
            print("Comando de exportação enviado.")

        except Exception as e:
            print(f"Erro durante a extração: {e}")

if __name__ == "__main__":
    # Configurações
    EMPRESA = "1000" # Exemplo
    LAYOUT = "/PADRAO" # Exemplo de layout salvo no SAP

    bot = SapAutomation()
    bot.connect_to_sap()
    bot.extract_fbl5n(EMPRESA, LAYOUT)