import re
from typing import List, Optional

from store.models import Product


def _detect_language(text: str) -> str:
    t = (text or '').lower()
    if any(ch in t for ch in 'әіңғүұқөһ') or any(word in t for word in ['сәлем', 'рахмет', 'қайтар', 'жеткізу', 'баға', 'өлшем', 'ерлер', 'әйелдер']):
        return 'kk'
    if re.search(r'[а-яё]', t):
        return 'ru'
    return 'en'


TEXTS = {
    'kk': {
        'welcome': 'Сәлем! Мен MCL AI көмекшісімін. Тауарлар, баға, өлшем, жеткізу және қайтару туралы сұрай аласыз.',
        'fallback': 'Кешіріңіз, бұл сұраққа толық жауап бере алмадым. MCL дүкені туралы (тауарлар, жеткізу, өлшем, қайтару, аккаунт) кез-келген сұраққа жауап беремін. Басқа жалпы сұрақтар үшін AI қосылымы қажет.',
        'shipping': 'Біз бүкіл әлемге жеткіземіз. Қарапайым жеткізу 7–14 күн, экспресс 3–5 күн. €200 жоғары тапсырысқа жеткізу тегін.',
        'returns': 'Қайтару мерзімі — 30 күн. Тауар киілмеген және бастапқы қаптамада болуы керек. Қайтару үшін returns@mcl.com поштасына жазыңыз.',
        'sizes': 'Өлшемдер XS-тен XXL-ге дейін. Әр тауар бетінде size guide бар. Қаласаңыз custom size да жасаймыз: custom@mcl.com.',
        'payment': 'Төлем картамен, PayPal немесе bank transfer арқылы қабылданады. Барлық төлемдер қауіпсіз қорғалған.',
        'contact': 'Байланыс: hello@mcl.com, Instagram: @mcl_couture. Қаласаңыз, мен сізге тауар таңдауға да көмектесемін.',
        'thanks': 'Қуана көмектестім! Тағы сұрағыңыз болса, жаза беріңіз 😊',
        'bye': 'Сау болыңыз! MCL дүкеніне кіргеніңізге рақмет ✨',
        'recommend_intro': 'Сізге мына нұсқаларды ұсына аламын:',
        'empty_products': 'Қазір каталог бос сияқты. Бірақ мен жеткізу, қайтару, өлшем және аккаунт туралы жауап бере аламын.',
        'women_intro': 'Әйелдер коллекциясынан танымал модельдер:',
        'men_intro': 'Ерлер коллекциясынан танымал модельдер:',
        'all_intro': 'Каталогтағы бірнеше танымал тауар:',
        'price_prefix': 'Бағалар диапазоны:',
        'order_help': 'Тіркелген қолданушы болсаңыз, profile бөлімінен тапсырыстарыңызды көре аласыз. Себет cart бетінде сақталады.',
        'account': 'Аккаунт ашу үшін Register батырмасын, кіру үшін Login бөлімін пайдаланыңыз. Аккаунт арқылы тапсырыс тарихын және профильді басқара аласыз.',
        'greeting': 'Сәлем! MCL бойынша не білгіңіз келеді?',
        'name_reply': 'Танысқаныма қуаныштымын, {name}! MCL бойынша сұрағыңызды жазыңыз.',
        'recommend_by_tag': 'Сіздің сұранысыңызға сай {tag} стильдегі тауарлар:',
        'product_not_found': 'Нақты атауды түсінбедім, бірақ мен сізге каталогтан ұқсас тауар ұсына аламын.',
    },
    'ru': {
        'welcome': 'Здравствуйте! Я AI-помощник MCL. Могу помочь с товарами, ценами, размерами, доставкой и возвратом.',
        'fallback': 'Извините, не смог полностью ответить на этот вопрос. По MCL (товары, доставка, размеры, возврат, аккаунт) — отвечаю на всё. Для общих вопросов нужно подключение к AI.',
        'shipping': 'Мы доставляем по всему миру. Стандартная доставка занимает 7–14 дней, экспресс — 3–5 дней. Заказы от €200 доставляются бесплатно.',
        'returns': 'Возврат возможен в течение 30 дней. Товар должен быть неношеным и в оригинальной упаковке. Напишите на returns@mcl.com.',
        'sizes': 'Размеры от XS до XXL. На странице каждого товара есть размерная сетка. Также доступен custom size: custom@mcl.com.',
        'payment': 'Принимаем банковские карты, PayPal и банковский перевод. Все платежи защищены.',
        'contact': 'Контакты: hello@mcl.com, Instagram: @mcl_couture. Я также могу помочь подобрать товар.',
        'thanks': 'Рад помочь! Если есть ещё вопросы, пишите 😊',
        'bye': 'До свидания! Спасибо, что посетили MCL ✨',
        'recommend_intro': 'Могу предложить такие варианты:',
        'empty_products': 'Сейчас каталог пуст, но я могу помочь с доставкой, возвратом, размерами и аккаунтом.',
        'women_intro': 'Популярные модели из женской коллекции:',
        'men_intro': 'Популярные модели из мужской коллекции:',
        'all_intro': 'Несколько популярных товаров из каталога:',
        'price_prefix': 'Диапазон цен:',
        'order_help': 'Если вы вошли в аккаунт, посмотрите заказы в профиле. Корзина сохраняется на странице cart.',
        'account': 'Для регистрации используйте Register, для входа — Login. В аккаунте можно управлять профилем и смотреть историю заказов.',
        'greeting': 'Здравствуйте! Что вас интересует по MCL?',
        'name_reply': 'Приятно познакомиться, {name}! Спрашивайте всё о MCL.',
        'recommend_by_tag': 'Под ваш запрос подойдут товары в стиле {tag}:',
        'product_not_found': 'Я не совсем распознал название, но могу предложить похожие товары из каталога.',
    },
    'en': {
        'welcome': 'Hello! I am the MCL AI assistant. Ask me about products, prices, sizing, shipping, returns, or your account.',
        'fallback': 'Sorry, I could not fully answer that. For MCL topics (products, shipping, sizing, returns, account) I can help with anything. For general questions, an AI connection is needed.',
        'shipping': 'We ship worldwide. Standard delivery takes 7–14 days and express takes 3–5 days. Orders above €200 get free shipping.',
        'returns': 'Returns are accepted within 30 days if the item is unworn and in original packaging. Please contact returns@mcl.com.',
        'sizes': 'Our sizes range from XS to XXL. Each product page includes a size guide, and custom sizing is available via custom@mcl.com.',
        'payment': 'We accept major cards, PayPal, and bank transfer. Payments are SSL secured.',
        'contact': 'Contact us at hello@mcl.com or Instagram @mcl_couture. I can also help recommend products.',
        'thanks': 'Happy to help! Feel free to ask another question 😊',
        'bye': 'Goodbye! Thanks for visiting MCL ✨',
        'recommend_intro': 'Here are some options I can recommend:',
        'empty_products': 'The catalog looks empty right now, but I can still help with shipping, returns, sizing, and account questions.',
        'women_intro': "Popular picks from the women's collection:",
        'men_intro': "Popular picks from the men's collection:",
        'all_intro': 'Here are a few popular products from the catalog:',
        'price_prefix': 'Current price range:',
        'order_help': 'If you are logged in, you can view your orders in your profile. Your cart is available on the cart page.',
        'account': 'Use Register to create an account and Login to sign in. Your account lets you manage your profile and order history.',
        'greeting': 'Hello! What would you like to know about MCL?',
        'name_reply': 'Nice to meet you, {name}! Ask me anything about MCL.',
        'recommend_by_tag': 'Products in the {tag} style that match your request:',
        'product_not_found': 'I could not identify the exact product name, but I can suggest similar items from the catalog.',
    }
}


def _products():
    return list(Product.objects.filter(in_stock=True).order_by('gender', 'price'))


def _format_products(items: List[Product], lang: str, limit: int = 3) -> str:
    if not items:
        return TEXTS[lang]['empty_products']
    shown = items[:limit]
    lines = [f"• {p.name} — €{p.price} ({p.tag})" for p in shown]
    return '\n'.join(lines)


def _extract_name(text: str) -> Optional[str]:
    patterns = [
        r"my name is\s+([A-Za-zА-Яа-яӘәІіҢңҒғҮүҰұҚқӨөҺһ\-]+)",
        r"i am\s+([A-Za-zА-Яа-яӘәІіҢңҒғҮүҰұҚқӨөҺһ\-]+)",
        r"менің атым\s+([A-Za-zА-Яа-яӘәІіҢңҒғҮүҰұҚқӨөҺһ\-]+)",
        r"мен\s+([A-Za-zА-Яа-яӘәІіҢңҒғҮүҰұҚқӨөҺһ\-]+)",
        r"меня зовут\s+([A-Za-zА-Яа-яӘәІіҢңҒғҮүҰұҚқӨөҺһ\-]+)",
    ]
    for pattern in patterns:
        m = re.search(pattern, text, flags=re.I)
        if m:
            return m.group(1).strip().title()
    return None


def _match_tag(text: str) -> Optional[str]:
    mapping = {
        'traditional': ['traditional', 'дәстүр', 'ұлттық', 'традиц'],
        'modern': ['modern', 'заман', 'современ'],
        'ceremony': ['ceremony', 'ceremon', 'салтанат', 'меропр'],
        'classic': ['classic', 'classic', 'классик'],
        'winter': ['winter', 'қыс', 'зим'],
        'accessory': ['accessory', 'belt', 'аксесс', 'belts'],
        'festive': ['festive', 'мерек', 'празднич'],
    }
    low = text.lower()
    for tag, keys in mapping.items():
        if any(k in low for k in keys):
            return tag.title()
    return None


def _find_products_by_keywords(text: str, products: List[Product]) -> List[Product]:
    low = text.lower()
    matches = []
    for p in products:
        hay = f"{p.name} {p.tag} {p.gender} {p.description}".lower()
        score = 0
        for token in re.findall(r'[\w\-]+', low):
            if len(token) >= 3 and token in hay:
                score += 1
        if score:
            matches.append((score, p))
    matches.sort(key=lambda x: (-x[0], x[1].price))
    return [p for _, p in matches]


INTENTS = {
    'greeting': ['hello', 'hi', 'hey', 'сәлем', 'салам', 'привет', 'здравствуйте'],
    'shipping': ['shipping', 'delivery', 'жеткізу', 'доставка', 'ship'],
    'returns': ['return', 'refund', 'exchange', 'қайтар', 'возврат', 'обмен'],
    'sizes': ['size', 'sizing', 'fit', 'өлшем', 'размер'],
    'payment': ['payment', 'pay', 'card', 'paypal', 'төлем', 'оплат'],
    'contact': ['contact', 'email', 'instagram', 'байланыс', 'контакт'],
    'account': ['account', 'login', 'register', 'profile', 'аккаунт', 'кіру', 'тіркел', 'профиль'],
    'order': ['order', 'cart', 'basket', 'checkout', 'тапсырыс', 'себет', 'заказ', 'корзин'],
    'women': ['women', 'female', 'әйел', 'қыз', 'жен'],
    'men': ['men', 'male', 'ер', 'ұл', 'муж'],
    'price': ['price', 'cost', 'how much', 'баға', 'сколько', 'цен'],
    'thanks': ['thanks', 'thank you', 'рахмет', 'спасибо'],
    'bye': ['bye', 'goodbye', 'сау бол', 'пока'],
    'recommend': ['recommend', 'suggest', 'choose', 'таңда', 'ұсын', 'посовет', 'recommendation'],
}


def _has_any(text: str, words: List[str]) -> bool:
    low = text.lower()
    return any(w in low for w in words)


def get_bot_response(user_input: str, conversation_history=None, user=None) -> str:
    text = (user_input or '').strip()
    lang = _detect_language(text)
    t = TEXTS[lang]
    low = text.lower()
    products = _products()

    name = _extract_name(text)
    if name:
        return t['name_reply'].format(name=name)

    if _has_any(low, INTENTS['greeting']):
        return t['greeting']
    if _has_any(low, INTENTS['thanks']):
        return t['thanks']
    if _has_any(low, INTENTS['bye']):
        return t['bye']
    if _has_any(low, INTENTS['shipping']):
        return t['shipping']
    if _has_any(low, INTENTS['returns']):
        return t['returns']
    if _has_any(low, INTENTS['sizes']):
        return t['sizes']
    if _has_any(low, INTENTS['payment']):
        return t['payment']
    if _has_any(low, INTENTS['contact']):
        return t['contact']
    if _has_any(low, INTENTS['account']):
        return t['account']
    if _has_any(low, INTENTS['order']):
        return t['order_help']

    if _has_any(low, INTENTS['price']):
        if not products:
            return t['empty_products']
        min_p = min(p.price for p in products)
        max_p = max(p.price for p in products)
        return f"{t['price_prefix']} €{min_p} – €{max_p}. /shop/ бетінде толық каталог көрсетілген." if lang == 'kk' else (
            f"{t['price_prefix']} €{min_p} – €{max_p}. See /shop/ for the full catalog." if lang == 'en' else f"{t['price_prefix']} €{min_p} – €{max_p}. Полный каталог доступен на /shop/."
        )

    if _has_any(low, INTENTS['women']):
        items = [p for p in products if p.gender == 'women']
        return f"{t['women_intro']}\n{_format_products(items, lang)}"
    if _has_any(low, INTENTS['men']):
        items = [p for p in products if p.gender == 'men']
        return f"{t['men_intro']}\n{_format_products(items, lang)}"

    tag = _match_tag(text)
    if tag:
        items = [p for p in products if p.tag.lower() == tag.lower()]
        if items:
            return f"{t['recommend_by_tag'].format(tag=tag)}\n{_format_products(items, lang)}"

    if _has_any(low, INTENTS['recommend']):
        preferred = _match_tag(text)
        items = [p for p in products if p.tag.lower() == preferred.lower()] if preferred else products
        if not items:
            items = products
        return f"{t['recommend_intro']}\n{_format_products(items, lang)}"

    matched = _find_products_by_keywords(text, products)
    if matched:
        prefix = t['all_intro'] if len(matched) > 1 else t['recommend_intro']
        return f"{prefix}\n{_format_products(matched, lang)}"

    if 'what can you do' in low or 'не істей аласың' in low or 'что ты умеешь' in low:
        return t['welcome']

    return t['fallback']
