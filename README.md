# OPERAÇÃO ZERO — versão inicial atualizada

Projeto inicial do bot de Discord OPERAÇÃO ZERO. Esta versão preserva o cadastro/perfil/saldo e acrescenta a primeira estrutura administrativa.

## Requisitos
- Python 3.10 ou superior
- Bot criado no Discord Developer Portal
- Permissões do bot: **Gerenciar Canais**, **Gerenciar Cargos** e permissões para enviar mensagens/usar comandos.
- O cargo do bot precisa ficar acima dos cargos que ele deverá criar ou atribuir.

## Configuração
1. Instale as dependências: `pip install -r requirements.txt`
2. Configure a variável de ambiente `DISCORD_TOKEN` no painel da hospedagem. Não compartilhe o token.
3. Inicie com `python main.py`.
4. No servidor, execute `/configurarservidor` como administrador.

## Comandos disponíveis
- `/configurarservidor` — cria categorias, canais de texto/voz e cargos que ainda não existirem. Pode ser executado novamente sem duplicar os itens que já existirem.
- `/iniciar` — cria o cadastro do agente.
- `/perfil` — mostra patente, nível, XP e Créditos ZERO.
- `/saldo` — consulta os Créditos ZERO.
- `/paineldono` — painel privado, permitido somente ao ID de usuário configurado em `FOUNDER_ID`.
- `/paineladm` — painel privado para administradores do Discord e cargos administrativos reconhecidos pelo bot.

## Fundador
O ID atualmente configurado é `1090797688456482947`. Para mudar no futuro, altere `FOUNDER_ID` em `commands/setup_server.py`.

## Segurança e limitações desta versão
- Os cargos são criados sem permissão administrativa automática. Ajuste permissões no Discord conforme a política do servidor.
- A verificação de `/paineldono` usa o ID da conta, não o nome/cargo.
- Os botões dos painéis mostram as áreas previstas; módulos de aprovação de candidaturas, economia administrativa, missões e gestão de membros ainda precisam ser implementados e conectados.
- O comando de configuração precisa de **Gerenciar Canais** e **Gerenciar Cargos**. Se o cargo do bot estiver abaixo de cargos existentes, o Discord pode impedir atribuições/alterações.
- O banco SQLite é local ao processo/armazenamento da hospedagem. Use armazenamento persistente na hospedagem para não perder os cadastros ao reiniciar/reimplantar.
