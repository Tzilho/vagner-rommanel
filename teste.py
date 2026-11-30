from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html><head><title>VAGNER ROMMANEL</title>
    <style>
      body{background:#0d001a;color:white;font-family:Arial;text-align:center;margin:0}
      h1{color:#a855f7;font-size:50px;text-shadow:0 0 20px #a855f7}
      .logo{width:90%;max-width:600px;border-radius:20px;box-shadow:0 0 30px #a855f7}
      .card{background:#1e0033;margin:20px auto;padding:20px;max-width:600px;border-radius:20px;border:2px solid #a855f7}
      .card img{width:100%;border-radius:15px}
      p{font-size:18px}
    </style></head>
    <body>
      <h1>VAGNER ROMMANEL</h1>
      <p>Bem-vindo ao meu mundo roxo! Programação, Games e Conteúdo!</p>
      <img class="logo" src="/static/logo.png">

      <div class="card">
        <img src="/static/prog.png">
        <h2>💜 1. PROGRAMAÇÃO</h2>
        <p>Aqui eu aprendo Python e crio meus primeiros programas. Comecei do zero e já fiz meu primeiro site!</p>
      </div>

      <div class="card">
        <img src="/static/game.png">
        <h2>🎮 2. GAMES</h2>
        <p>Meu setup gamer com luz roxa. Aqui eu jogo, me divirto e relaxo depois de programar muito!</p>
      </div>

      <div class="card">
        <img src="/static/conteudo.png">
        <h2>🎥 3. CRIAÇÃO DE CONTEÚDO</h2>
        <p>Gravo vídeos, tiro fotos e mostro minha jornada como programador junior pra todo mundo!</p>
      </div>

      <h2>Feito por Vagner Rommanel - Void!</h2>
    </body></html>
    """


import os
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)