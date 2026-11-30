from flask import Flask, render_template_string, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

PRODUCTS = [
    {"id": 1, "name": "Wector Oversized Tee", "category": "T-shirts", "price": 2900, "tag": "NEW",
     "description": "Плотный хлопок, свободный крой."},
    {"id": 2, "name": "Wector Denim 01", "category": "Denim", "price": 7900, "tag": "LIMITED",
     "description": "Джинсы с экспериментальными деталями."},
    {"id": 3, "name": "Wector Utility Hoodie", "category": "Hoodies", "price": 6500, "tag": "DROP 01",
     "description": "Объёмный силуэт и минималистичная графика."},
]

PAGE = r"""
<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>WECTOR — Independent Streetwear</title>
  <style>
    :root { --bg:#090909; --panel:#151515; --line:#303030; --text:#f4f4f4; --muted:#a1a1a1; --pink:#e84c91; }
    * { box-sizing:border-box; }
    html { scroll-behavior:smooth; }
    body { margin:0; background:var(--bg); color:var(--text); font-family:Arial,Helvetica,sans-serif; }
    a { color:inherit; text-decoration:none; }
    .wrap { width:min(1180px, calc(100% - 44px)); margin:auto; }
    header { height:76px; display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid var(--line); }
    .logo { font-size:25px; font-weight:900; letter-spacing:5px; }
    .logo span { color:var(--pink); }
    nav { display:flex; gap:28px; color:#d5d5d5; font-size:12px; text-transform:uppercase; letter-spacing:1.5px; }
    nav a:hover, .cart:hover { color:var(--pink); }
    .cart { font-size:12px; letter-spacing:1px; }
    .hero { min-height:650px; display:flex; align-items:center; position:relative; overflow:hidden; border-bottom:1px solid var(--line); }
    .hero:after { content:""; position:absolute; width:520px; height:520px; right:4%; top:8%; border:1px solid #292929; border-radius:50%; box-shadow:0 0 0 45px #101010, 0 0 0 46px #242424, 0 0 0 105px #0e0e0e, 0 0 0 106px #222; opacity:.8; }
    .hero-inner { position:relative; z-index:1; padding:90px 0; }
    .eyebrow { color:var(--pink); font-size:11px; letter-spacing:4px; text-transform:uppercase; }
    h1 { font-size:clamp(72px,14vw,178px); line-height:.78; letter-spacing:-.09em; margin:30px 0; font-weight:950; }
    h1 span { color:transparent; -webkit-text-stroke:1px #f4f4f4; }
    .hero p { color:var(--muted); max-width:360px; line-height:1.7; font-size:14px; }
    .button { display:inline-block; margin-top:24px; padding:16px 25px; background:var(--pink); color:#090909; font-size:11px; font-weight:800; letter-spacing:2px; text-transform:uppercase; border:0; cursor:pointer; }
    .button:hover { background:#fff; }
    section { padding:100px 0; }
    .section-top { display:flex; justify-content:space-between; align-items:end; margin-bottom:35px; }
    h2 { font-size:clamp(34px,6vw,65px); letter-spacing:-3px; margin:10px 0 0; }
    .muted { color:var(--muted); font-size:13px; }
    .grid { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; }
    .product { background:var(--panel); border:1px solid var(--line); }
    .product-art { height:330px; display:flex; align-items:center; justify-content:center; position:relative; overflow:hidden; background:radial-gradient(circle at 50% 40%,#343434,#171717 60%,#101010); }
    .product-art:before { content:""; width:145px; height:205px; background:linear-gradient(110deg,#555,#191919 45%,#3b3b3b); clip-path:polygon(20% 0,40% 7%,60% 7%,80% 0,100% 20%,82% 38%,74% 29%,78% 100%,22% 100%,26% 29%,18% 38%,0 20%); filter:drop-shadow(0 20px 20px #000); }
    .product:nth-child(2) .product-art:before { width:125px; height:250px; clip-path:polygon(15% 0,85% 0,100% 100%,57% 100%,50% 45%,43% 100%,0 100%); background:linear-gradient(90deg,#252b31,#68717a,#222831); }
    .product:nth-child(3) .product-art:before { width:175px; height:205px; border-radius:25px 25px 8px 8px; clip-path:polygon(20% 0,40% 0,50% 15%,60% 0,80% 0,100% 25%,82% 42%,76% 32%,80% 100%,20% 100%,24% 32%,18% 42%,0 25%); }
    .tag { position:absolute; top:15px; left:15px; color:var(--pink); font-size:10px; letter-spacing:2px; }
    .product-info { padding:20px; }
    .product-info h3 { font-size:14px; letter-spacing:1px; margin:0 0 8px; text-transform:uppercase; }
    .product-bottom { display:flex; align-items:center; justify-content:space-between; margin-top:20px; }
    .price { font-weight:700; }
    .add { background:transparent; color:var(--text); border:1px solid #555; padding:10px 13px; cursor:pointer; font-size:10px; letter-spacing:1px; }
    .add:hover { border-color:var(--pink); color:var(--pink); }
    .about { background:#111; border-top:1px solid var(--line); border-bottom:1px solid var(--line); }
    .about-layout { display:grid; grid-template-columns:1fr 1fr; gap:70px; align-items:center; }
    .eye { width:min(330px,70vw); aspect-ratio:1; margin:auto; border:1px solid #4b4b4b; border-radius:50%; display:grid; place-items:center; position:relative; }
    .eye:before { content:""; width:62%; height:38%; border:8px solid var(--pink); border-radius:100% 0 100% 0; transform:rotate(45deg); }
    .eye:after { content:""; position:absolute; width:58px; height:58px; background:var(--pink); border-radius:50%; box-shadow:inset 0 0 0 18px #111; }
    .about p { color:var(--muted); line-height:1.9; max-width:480px; }
    .contact { display:flex; justify-content:space-between; gap:30px; align-items:center; }
    footer { border-top:1px solid var(--line); padding:25px 0; color:#777; font-size:10px; letter-spacing:1.5px; }
    .notice { color:var(--pink); font-size:12px; margin-top:12px; }
    @media(max-width:700px) {
      nav { gap:12px; font-size:9px; } .logo { font-size:19px; } .cart { display:none; }
      .hero { min-height:570px; } .hero:after { width:300px; height:300px; right:-130px; top:18%; opacity:.45; }
      .grid { grid-template-columns:1fr; } .product-art { height:360px; }
      .about-layout { grid-template-columns:1fr; gap:35px; } section { padding:70px 0; }
      .contact { display:block; } .section-top { display:block; }
    }
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <a class="logo" href="#home">WEC<span>TOR</span></a>
      <nav><a href="#shop">Каталог</a><a href="#about">О бренде</a><a href="#contact">Контакты</a></nav>
      <a class="cart" href="#shop">CART ({{ cart_count }})</a>
    </header>
  </div>

  <main>
    <div class="wrap">
      <section class="hero" id="home">
        <div class="hero-inner">
          <div class="eyebrow">Independent streetwear / est. 2026</div>
          <h1>WE<span>CTOR</span></h1>
          <p>Одежда как способ самовыражения. Экспериментальные формы, выразительные детали и собственный взгляд на streetwear.</p>
          <a class="button" href="#shop">Смотреть коллекцию ↘</a>
        </div>
      </section>

      <section id="shop">
        <div class="section-top">
          <div><div class="eyebrow">Selected pieces / drop 01</div><h2>КОЛЛЕКЦИЯ</h2></div>
          <div class="muted">01 — 03 / WECTOR</div>
        </div>
        <div class="grid">
          {% for product in products %}
          <article class="product">
            <div class="product-art"><span class="tag">{{ product.tag }}</span></div>
            <div class="product-info">
              <h3>{{ product.name }}</h3>
              <div class="muted">{{ product.description }}</div>
              <div class="product-bottom">
                <span class="price">{{ "{:,}".format(product.price).replace(",", " ") }} ₽</span>
                <form method="post" action="{{ url_for('add_to_cart', product_id=product.id) }}">
                  <button class="add" type="submit">В КОРЗИНУ +</button>
                </form>
              </div>
            </div>
          </article>
          {% endfor %}
        </div>
        {% if message %}<div class="notice">{{ message }}</div>{% endif %}
      </section>
    </div>

    <section class="about" id="about">
      <div class="wrap about-layout">
        <div><div class="eyebrow">Who we are</div><h2>НЕ ПО ШАБЛОНУ.</h2>
          <p>Wector — независимый бренд одежды, который исследует границу между повседневной одеждой и визуальным искусством. Мы создаём вещи с характером, уделяя внимание силуэту, фактуре и деталям.</p>
          <p>Каждый дроп — отдельная история. Это только начало.</p>
        </div>
        <div class="eye" aria-label="Абстрактный символ-глаз Wector"></div>
      </div>
    </section>

    <div class="wrap">
      <section class="contact" id="contact">
        <div><div class="eyebrow">Stay connected</div><h2>НА СВЯЗИ?</h2><p class="muted">По вопросам сотрудничества и заказов:</p></div>
        <a class="button" href="mailto:hello@wector.example">НАПИСАТЬ НАМ ↗</a>
      </section>
    </div>
  </main>

  <footer><div class="wrap">© 2026 WECTOR — INDEPENDENT STREETWEAR. ALL RIGHTS RESERVED.</div></footer>
</body>
</html>
"""

@app.route("/")
def index():
    message = session.pop("message", "")
    cart_count = sum(session.get("cart", {}).values())
    return render_template_string(PAGE, products=PRODUCTS, cart_count=cart_count, message=message)

@app.post("/add/<int:product_id>")
def add_to_cart(product_id):
    if any(p["id"] == product_id for p in PRODUCTS):
        cart = session.get("cart", {})
        key = str(product_id)
        cart[key] = cart.get(key, 0) + 1
        session["cart"] = cart
        session["message"] = "Товар добавлен в корзину."
    return redirect(url_for("index") + "#shop")

if __name__ == "__main__":
    app.run(debug=True)
