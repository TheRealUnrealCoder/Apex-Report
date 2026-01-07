from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Replace this with your actual NewsAPI key
NEWS_API_KEY = 'e43dc718c9f84efd8aef957e1addfca6'

# Optional: Map country codes to names for query localization
COUNTRY_NAME_MAP = {
    "us":"United States","in":"India","gb":"United Kingdom","fr":"France",
    "de":"Germany","jp":"Japan","cn":"China","ru":"Russia","za":"South Africa",
    "af":"Afghanistan","al":"Albania","dz":"Algeria","ad":"Andorra","ao":"Angola",
    "ag":"Antigua and Barbuda","ar":"Argentina","am":"Armenia","au":"Australia","at":"Austria",
    "az":"Azerbaijan","bs":"Bahamas","bh":"Bahrain","bd":"Bangladesh","bb":"Barbados",
    "by":"Belarus","be":"Belgium","bz":"Belize","bj":"Benin","bt":"Bhutan",
    "bo":"Bolivia","ba":"Bosnia and Herzegovina","bw":"Botswana","bn":"Brunei","bg":"Bulgaria",
    "bf":"Burkina Faso","bi":"Burundi","kh":"Cambodia","cm":"Cameroon","ca":"Canada",
    "cv":"Cape Verde","cf":"Central African Republic","td":"Chad","cl":"Chile","co":"Colombia",
    "km":"Comoros","cg":"Congo","cd":"Congo DR","cr":"Costa Rica","ci":"Côte d’Ivoire",
    "hr":"Croatia","cu":"Cuba","cy":"Cyprus","cz":"Czech Republic","dk":"Denmark",
    "dj":"Djibouti","dm":"Dominica","do":"Dominican Republic","ec":"Ecuador","eg":"Egypt",
    "sv":"El Salvador","gq":"Equatorial Guinea","er":"Eritrea","ee":"Estonia","et":"Ethiopia",
    "fj":"Fiji","fi":"Finland","ga":"Gabon","gm":"Gambia","ge":"Georgia",
    "gr":"Greece","gd":"Grenada","gt":"Guatemala","gn":"Guinea","gw":"Guinea-Bissau",
    "gy":"Guyana","ht":"Haiti","hn":"Honduras","hu":"Hungary","is":"Iceland",
    "id":"Indonesia","ir":"Iran","iq":"Iraq","ie":"Ireland","il":"Israel",
    "it":"Italy","jm":"Jamaica","jo":"Jordan","kz":"Kazakhstan","ke":"Kenya",
    "ki":"Kiribati","kw":"Kuwait","kg":"Kyrgyzstan","la":"Laos","lv":"Latvia",
    "lb":"Lebanon","ls":"Lesotho","lr":"Liberia","ly":"Libya","li":"Liechtenstein",
    "lt":"Lithuania","lu":"Luxembourg","mg":"Madagascar","mw":"Malawi","my":"Malaysia",
    "mv":"Maldives","ml":"Mali","mt":"Malta","mh":"Marshall Islands","mr":"Mauritania",
    "mu":"Mauritius","mx":"Mexico","fm":"Micronesia","md":"Moldova","mc":"Monaco",
    "mn":"Mongolia","me":"Montenegro","ma":"Morocco","mz":"Mozambique","mm":"Myanmar",
    "na":"Namibia","nr":"Nauru","np":"Nepal","nl":"Netherlands","nz":"New Zealand",
    "ni":"Nicaragua","ne":"Niger","ng":"Nigeria","kp":"North Korea","no":"Norway",
    "om":"Oman","pk":"Pakistan","pw":"Palau","pa":"Panama","pg":"Papua New Guinea",
    "py":"Paraguay","pe":"Peru","ph":"Philippines","pl":"Poland","pt":"Portugal",
    "qa":"Qatar","ro":"Romania","rw":"Rwanda","kn":"Saint Kitts and Nevis","lc":"Saint Lucia",
    "vc":"Saint Vincent and the Grenadines","ws":"Samoa","sm":"San Marino","st":"Sao Tome and Principe",
    "sa":"Saudi Arabia","sn":"Senegal","rs":"Serbia","sc":"Seychelles","sl":"Sierra Leone",
    "sg":"Singapore","sk":"Slovakia","si":"Slovenia","sb":"Solomon Islands","so":"Somalia",
    "kr":"South Korea","ss":"South Sudan","es":"Spain","lk":"Sri Lanka","sd":"Sudan",
    "sr":"Suriname","sz":"Eswatini","se":"Sweden","ch":"Switzerland","sy":"Syria",
    "tw":"Taiwan","tj":"Tajikistan","tz":"Tanzania","th":"Thailand","tl":"Timor-Leste",
    "tg":"Togo","to":"Tonga","tt":"Trinidad and Tobago","tn":"Tunisia","tr":"Turkey",
    "tm":"Turkmenistan","tv":"Tuvalu","ug":"Uganda","ua":"Ukraine","ae":"United Arab Emirates",
    "uy":"Uruguay","uz":"Uzbekistan","vu":"Vanuatu","va":"Vatican City","ve":"Venezuela",
    "vn":"Vietnam","ye":"Yemen","zm":"Zambia","zw":"Zimbabwe"
}

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/get_news')
def get_news():
    country = request.args.get('country', 'us')
    language = request.args.get('language', 'en')
    category = request.args.get('category', 'general')

    url = 'https://newsapi.org/v2/everything'

    # Construct query
    query = category if category != 'general' else ''
    if country in COUNTRY_NAME_MAP:
        query += f" {COUNTRY_NAME_MAP[country]}"

    params = {
        'apiKey': NEWS_API_KEY,
        'q': query.strip() or "news",
        'language': language,
        'pageSize': 20,
        'sortBy': 'publishedAt'
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()
    except Exception as e:
        return jsonify([])

    articles = []
    for article in data.get('articles', []):
        articles.append({
            'title': article.get('title', 'No Title'),
            'summary': article.get('description', ''),
            'url': article.get('url', '#'),
            'image': article.get('urlToImage', 'https://via.placeholder.com/300x160')
        })

    return jsonify(articles)


if __name__ == '__main__':
    app.run(debug=True)
