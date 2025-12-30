# Join Videos

## Descrição
Este projeto combina múltiplos vídeos em um único arquivo de vídeo. Ele utiliza a biblioteca `moviepy` para manipulação de vídeos e organiza os arquivos de entrada e saída em pastas específicas.

## Estrutura do Projeto
- `main.py`: Script principal para combinar vídeos.
- `rasc/`: Contém rascunhos e arquivos auxiliares.
- `videos/`:
  - `split_videos/`: Pasta para vídeos de entrada.
  - `join_video/`: Pasta para o vídeo final gerado.
- `requirements.txt`: Lista de dependências do projeto.
- `venv/`: Ambiente virtual Python.

## Pré-requisitos
- Python 3.8 ou superior.
- Ambiente virtual configurado.

## Instalação
1. Clone este repositório:
   ```bash
   git clone <URL_DO_REPOSITORIO>
   ```
2. Navegue até o diretório do projeto:
   ```bash
   cd join_videos
   ```
3. Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate # No Windows: venv\Scripts\activate
   ```
4. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## Uso
1. Adicione os vídeos que deseja combinar na pasta `videos/split_videos/`.
2. Execute o script principal:
   ```bash
   python main.py
   ```
3. O vídeo final será salvo na pasta `videos/join_video/` com um timestamp no nome.

## Dependências
- moviepy

## Contribuição
Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou enviar pull requests.

## Licença
Este projeto está licenciado sob a licença MIT.