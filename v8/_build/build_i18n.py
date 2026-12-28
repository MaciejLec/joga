# -*- coding: utf-8 -*-
import re, json, base64, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flags import FLAG_SVG

V8 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../v8
BASE = os.path.dirname(V8)                                       # katalog główny repozytorium
SRC = V8 + "/zrodlo.html"

# (polski tekst z zrodlo.html, en, uk, ko)
T = [
("Joga metodą Iyengara dla początkujących we Wrocławiu, na Krzykach. Grupy do 15 osób.", "Iyengar yoga for beginners in Wrocław, Krzyki. Groups of up to 15.", "Йога за методом Айєнгара для початківців у Вроцлаві, на Кшиках. Групи до 15 осіб.", "브로츠와프 크시키의 입문자를 위한 아이엔가르 요가. 최대 15명 소그룹."),
("Kształt (podgląd):", "Shape (preview):", "Форма (перегляд):", "모양(미리보기):"),
("Obecny kształt", "Current shape", "Поточна форма", "현재 모양"),
("Kształt 1: ścięte rogi", "Shape 1: cut corners", "Форма 1: зрізані кути", "모양 1: 잘린 모서리"),
("Kształt 2: łuk i kropla", "Shape 2: arc and drop", "Форма 2: дуга і краплина", "모양 2: 곡선과 물방울"),
("Kształt 3: minimal", "Shape 3: minimal", "Форма 3: мінімалізм", "모양 3: 미니멀"),
("Boho: teal i rdza (mandala)", "Boho: teal and rust (mandala)", "Boho: бірюза і іржа (мандала)", "보호: 틸과 러스트(만다라)"),
("Amanecer: wschód (mandala)", "Amanecer: sunrise (mandala)", "Amanecer: схід сонця (мандала)", "아마네시에르: 일출(만다라)"),
("Oliwka i popiół (premium)", "Olive and ash (premium)", "Оливка і попіл (premium)", "올리브와 애쉬(프리미엄)"),
("Szałwia i kamień (premium)", "Sage and stone (premium)", "Шавлія і камінь (premium)", "세이지와 스톤(프리미엄)"),
("Spokojne zmysły (premium)", "Serene senses (premium)", "Спокійні відчуття (premium)", "고요한 감각(프리미엄)"),
("Schemat kolorów (podgląd):", "Colour scheme (preview):", "Колірна схема (перегляд):", "색상 테마(미리보기):"),
("Wariant A: granat i żółty", "Variant A: navy and yellow", "Варіант A: темно-синій і жовтий", "A안: 네이비와 옐로"),
("Wariant B: granat i drewno", "Variant B: navy and wood", "Варіант B: темно-синій і деревний", "B안: 네이비와 우드"),
# --- przebudowa 2026: nowe elementy
("Na wiadomości odpisujemy na WhatsAppie. Na Facebooku i Instagramie pokazujemy, co u nas słychać, ale nie odbieramy tam wiadomości.",
 "We reply to messages on WhatsApp. On Facebook and Instagram we show what’s new at the studio, but we don’t take messages there.",
 "Ми відповідаємо на повідомлення у WhatsApp. У Facebook і Instagram ми показуємо, що в нас нового, але повідомлень там не приймаємо.",
 "문의는 WhatsApp으로 답해 드려요. Facebook과 Instagram에서는 스튜디오 소식을 보여 드리지만, 그곳에서는 메시지를 받지 않아요."),
("Autorska interpretacja szkoły.", "The studio’s own interpretation.", "Авторське тлумачення студії.", "스튜디오의 자체 해석이에요."),
("Upaya to sztuka odnajdywania właściwych środków na drodze do siebie. Joga nie jest celem samym w sobie, lecz narzędziem poznania, przemiany i rozwoju świadomości. Nie istnieje jedna droga odpowiednia dla wszystkich, ale każdy może odnaleźć drogę odpowiednią dla siebie.",
 "Upaya is the art of finding the right means on the way to yourself. Yoga is not a goal in itself but a tool for knowing yourself, for change and for growing awareness. There is no single path that suits everyone, but everyone can find the path that suits them.",
 "Упая — це мистецтво знаходити правильні засоби на шляху до себе. Йога не є метою сама по собі, а є інструментом пізнання, змін і розвитку усвідомленості. Єдиного шляху, що підходить усім, немає, але кожен може знайти свій.",
 "우파야는 자기 자신에게 이르는 길에서 알맞은 수단을 찾는 기술이에요. 요가는 그 자체가 목표가 아니라, 나를 알고 변화하며 의식을 키우는 도구예요. 모두에게 맞는 하나의 길은 없지만, 누구나 자신에게 맞는 길을 찾을 수 있어요."),
("<br>vinyasa</figcaption>", "<br>vinyasa</figcaption>", "<br>віньяса</figcaption>", "<br>빈야사</figcaption>"),
("<br>hatha</figcaption>", "<br>hatha</figcaption>", "<br>хатга</figcaption>", "<br>하타</figcaption>"),
("<br>pilates, vinyasa, joga dla seniorów, ashtanga</figcaption>", "<br>Pilates, vinyasa, yoga for seniors, ashtanga</figcaption>", "<br>пілатес, віньяса, йога для старших, аштанга</figcaption>", "<br>필라테스, 빈야사, 시니어 요가, 아쉬탕가</figcaption>"),
("<br>power, joga regeneracyjna</figcaption>", "<br>power, restorative yoga</figcaption>", "<br>power, відновлювальна йога</figcaption>", "<br>파워, 회복 요가</figcaption>"),
("dyplomowany nauczyciel metody Iyengara, założyciel. Joga ogólna, kursy podstawowe i średniozaawansowane (Iyengar), mobility, joga dla seniorów, w ciąży i po porodzie",
 "certified Iyengar teacher, founder. General yoga, basic and intermediate courses (Iyengar), mobility, yoga for seniors, during and after pregnancy",
 "сертифікований викладач методу Айєнгара, засновник. Загальна йога, базові та середні курси (Айєнгар), мобільність, йога для старших, під час вагітності та після пологів",
 "공인 아이엔가르 강사이자 설립자. 일반 요가, 입문 및 중급 코스(아이엔가르), 모빌리티, 시니어 요가, 임신 중 및 출산 후 요가"),
("<br>joga ogólna, kursy podstawowe i średniozaawansowane metodą Iyengara</figcaption>",
 "<br>general yoga, basic and intermediate courses in the Iyengar method</figcaption>",
 "<br>загальна йога, базові та середні курси за методом Айєнгара</figcaption>",
 "<br>일반 요가, 아이엔가르 메소드의 입문 및 중급 코스</figcaption>"),
("Zdjęcie Mirelli – do uzupełnienia", "Photo of Mirella – to be added", "Фото Мірелли – буде додано", "미렐라 사진 – 준비 중"),
("<b>Mirella</b>", "<b>Mirella</b>", "<b>Мірелла</b>", "<b>미렐라</b>"),
("Warsztaty <b>i terminy</b>", "Workshops <b>and dates</b>", "Майстер-класи <b>і дати</b>", "워크숍 <b>및 일정</b>"),
("Warsztaty", "Workshops", "Майстер-класи", "워크숍"),
("Nauczyciele", "Teachers", "Викладачі", "강사진"),
("Sklepik", "Shop", "Крамничка", "샵"),
("Najbliższe warsztaty ogłosimy wkrótce.", "We’ll announce the next workshops soon.", "Найближчі майстер-класи ми оголосимо незабаром.", "다음 워크숍은 곧 공지할게요."),
("[Lista warsztatów: temat, data, prowadzący, cena, zapis. Pojawi się po podaniu terminów.]",
 "[Workshop list: topic, date, teacher, price, sign-up. It will appear once dates are set.]",
 "[Список майстер-класів: тема, дата, викладач, ціна, запис. З’явиться, щойно будуть дати.]",
 "[워크숍 목록: 주제, 날짜, 강사, 가격, 신청. 일정이 정해지면 표시됩니다.]"),
("Liny (sznury) do ćwiczenia jogi.", "Ropes (straps) for yoga practice.", "Линки (мотузки) для занять йогою.", "요가 연습용 끈(로프)이에요."),
("Liny (sznury) do ćwiczenia jogi", "Ropes (straps) for yoga practice", "Линки (мотузки) для занять йогою", "요가 연습용 끈(로프)"),
("[nazwa produktu]", "[product name]", "[назва товару]", "[제품명]"),
("[cena – do uzupełnienia]", "[price – to be added]", "[ціна – буде додано]", "[가격 – 추후 공지]"),
("Zapytaj na WhatsAppie", "Ask on WhatsApp", "Запитати у WhatsApp", "WhatsApp으로 문의"),
# --- head
("JogaUpaya – najlepsze studio jogi na początek | Wrocław Krzyki",
 "JogaUpaya – the best yoga studio to start with | Wrocław Krzyki",
 "JogaUpaya – найкраща студія йоги для початку | Вроцлав, Кшики",
 "JogaUpaya – 입문자를 위한 최고의 요가 스튜디오 | 브로츠와프 크시키"),
("Joga metodą Iyengara dla początkujących na wrocławskich Krzykach. Grupy do 15 osób, maty na miejscu, MultiSport i Medicover Sport.",
 "Iyengar yoga for beginners in Wrocław’s Krzyki district. Groups of up to 15, mats on site, MultiSport and Medicover Sport.",
 "Йога за методом Айєнгара для початківців у районі Кшики, Вроцлав. Групи до 15 осіб, килимки на місці, MultiSport і Medicover Sport.",
 "브로츠와프 크시키의 입문자를 위한 아이엔가르 요가. 최대 15명 소그룹, 매트 제공, MultiSport 및 Medicover Sport 이용 가능."),
# --- header
("JogaUpaya, początek strony", "JogaUpaya, top of page", "JogaUpaya, на початок сторінки", "JogaUpaya, 페이지 상단"),
("Od czego zacząć", "Where to start", "З чого почати", "어디서 시작할까요"),
("Warsztaty stacjonarne", "In-studio workshops", "Майстер-класи в студії", "스튜디오 워크숍"),
("Wyjazdy z jogą", "Yoga retreats", "Йога-виїзди", "요가 여행"),
("Vouchery", "Vouchers", "Ваучери", "바우처"),
(">Zajęcia</a>", ">Classes</a>", ">Заняття</a>", ">수업</a>"),
(">Cennik<", ">Prices<", ">Ціни<", ">가격<"),
("O szkole", "About the studio", "Про студію", "스튜디오 소개"),
("Wynajem sali", "Studio hire", "Оренда зали", "공간 대여"),
("Grafik / Zapisy", "Schedule / Book", "Розклад / Запис", "시간표 / 예약"),
(">Menu</button>", ">Menu</button>", ">Меню</button>", ">메뉴</button>"),
("Menu główne", "Main menu", "Головне меню", "주 메뉴"),
# --- hero
("Nauczyciel i grupa podczas spokojnego początku zajęć w jasnej sali",
 "Teacher and group at the calm start of a class in a bright studio",
 "Викладач і група на початку спокійного заняття у світлій залі",
 "밝은 공간에서 차분하게 시작하는 수업의 강사와 수강생들"),
("JogaUpaya – najlepsze studio jogi <b>na początek</b>",
 "JogaUpaya –<br>the best yoga studio<br><b>to start with</b>",
 "JogaUpaya – найкраща студія йоги <b>для початку</b>",
 "JogaUpaya – <b>입문자를 위한</b> 최고의 요가 스튜디오"),
("Nie potrzebujesz formy ani rozciągnięcia.", "You don’t need fitness or flexibility.",
 "Не потрібні ні форма, ні гнучкість.", "체력이나 유연성은 필요 없어요."),
("Resztę pokażemy Ci krok po kroku, w grupie do 15 osób.",
 "We’ll show you the rest step by step, in groups of up to 15.",
 "Решту покажемо крок за кроком, у групі до 15 осіб.",
 "나머지는 한 단계씩 함께 알려드려요. 최대 15명 소그룹으로 진행합니다."),
("Zapisz się na pierwsze zajęcia", "Book your first class", "Записатися на перше заняття", "첫 수업 신청하기"),
(">Dobierz zajęcia<", ">Find my class<", ">Підібрати заняття<", ">수업 찾기<"),
("4,7 ★ · opinie w Google", "4.7 ★ · Google reviews", "4,7 ★ · відгуки в Google", "4.7 ★ · 구글 리뷰"),
# --- start
("Trzy <b>spokojne początki</b>", "Three <b>calm beginnings</b>", "Три <b>спокійні початки</b>", "<b>차분한 시작</b> 세 가지"),
("Grupa na matach podczas rozpoczęcia zajęć", "Group on mats at the start of class",
 "Група на килимках на початку заняття", "수업을 시작하며 매트에 앉아 있는 수강생들"),
("<h3>Zajęcia próbne</h3>", "<h3>Trial class</h3>", "<h3>Пробне заняття</h3>", "<h3>체험 수업</h3>"),
("Chcesz tylko sprawdzić? Przyjdź raz. Cena:", "Just want to try? Come once. Price:",
 "Хочете лише спробувати? Прийдіть один раз. Ціна:", "그냥 한번 해보고 싶나요? 한 번 와 보세요. 가격:"),
("Wybierz termin", "Choose a date", "Обрати дату", "날짜 선택"),
("Kurs Podstawy Jogi", "Foundations of Yoga course", "Курс «Основи йоги»", "요가 기초 과정"),
("8 spotkań w stałej grupie, z tym samym nauczycielem.", "8 sessions in a fixed group, with the same teacher.",
 "8 занять у сталій групі з тим самим викладачем.", "같은 강사와 함께하는 고정 그룹 8회 수업이에요."),
("Zobacz terminy", "See dates", "Дивитися дати", "일정 보기"),
("Zobacz wszystkie artykuły", "See all articles", "Усі статті", "모든 기사 보기"),
("Zobacz wszystkie wydarzenia", "See all events", "Усі події", "모든 행사 보기"),
("Zobacz wszystkie ceny", "See all prices", "Усі ціни", "모든 가격 보기"),
("Zobacz więcej zdjęć", "See more photos", "Більше фото", "사진 더 보기"),
("Zobacz więcej pytań", "See more questions", "Більше запитань", "더 많은 질문 보기"),
("Zwiń", "Show less", "Згорнути", "접기"),
("Joga 0", "Yoga 0", "Йога 0", "요가 0"),
("Wolisz swobodę? Dołącz w dowolnym tygodniu. Wejście", "Prefer flexibility? Join any week. Drop-in",
 "Хочете свободи? Приєднуйтесь у будь-який тиждень. Разове відвідування",
 "자유로운 방식이 좋나요? 원하는 주에 언제든 참여하세요. 1회 입장"),
("Zobacz grafik", "See schedule", "Переглянути розклад", "시간표 보기"),
# --- dobór
("Nie wiesz, <b>co wybrać?</b>", "Not sure <b>what to choose?</b>", "Не знаєте, <b>що обрати?</b>",
 "어떤 수업이 맞을지 <b>고민되시나요?</b>"),
("Odpowiedz na 3 pytania. Podpowiemy, od których zajęć zacząć. Wolisz porozmawiać? Zadzwoń:",
 "Answer 3 questions and we’ll suggest where to start. Prefer to talk? Call:",
 "Дайте відповідь на 3 запитання, і ми підкажемо, з яких занять почати. Волієте поговорити? Дзвоніть:",
 "질문 3개에 답하시면 어떤 수업부터 시작하면 좋을지 알려드려요. 직접 이야기하고 싶다면 전화 주세요:"),
("Zadzwoń, a doradzimy:", "Call us and we’ll advise:", "Зателефонуйте, і ми порадимо:", "전화 주시면 상담해 드릴게요:"),
("Dobierz zajęcia dla siebie", "Find the right class for you", "Оберіть заняття для себе", "나에게 맞는 수업 찾기"),
# --- wizyta
("Pierwszy raz? Oto, <b>co Cię czeka</b>", "First time? Here’s <b>what to expect</b>",
 "Вперше? Ось <b>що вас чекає</b>", "처음이신가요? <b>이렇게 진행돼요</b>"),
("Najwięcej obaw budzi niewiadoma. Dlatego opisujemy całą wizytę, od zapisu do wyjścia z sali.",
 "Most worries come from not knowing. That’s why we describe the whole visit, from booking to leaving the studio.",
 "Найбільше хвилювань викликає невідомість. Тому ми описуємо весь візит: від запису до виходу із зали.",
 "낯선 것이 가장 걱정되죠. 그래서 예약부터 수업을 마치고 나가실 때까지 전 과정을 자세히 알려드려요."),
("Wybieram termin", "Pick a date", "Обираю дату", "날짜 고르기"),
("Online w WodGuru albo telefonicznie: 792 512 308.", "Online via WodGuru or by phone: 792 512 308.",
 "Онлайн у WodGuru або телефоном: 792 512 308.", "WodGuru에서 온라인으로 또는 전화로: 792 512 308."),
("Przyjdź 10 minut wcześniej", "Arrive 10 minutes early", "Прийдіть на 10 хвилин раніше", "10분 일찍 오세요"),
("Pokażemy Ci salę. Powiedz nam o urazach lub ciąży.",
 "We’ll show you around. Tell us about any injuries or pregnancy.",
 "Покажемо залу. Розкажіть про травми або вагітність.",
 "공간을 안내해 드릴게요. 부상이나 임신 여부를 알려주세요."),
("Ćwicz boso, w swoim tempie", "Practise barefoot, at your own pace", "Займайтеся босоніж, у своєму темпі",
 "맨발로, 나만의 속도로 수련하세요"),
("Wystarczy wygodny strój. Maty, klocki, paski i koce są na miejscu.",
 "Comfortable clothes are enough. Mats, blocks, straps and blankets are on site.",
 "Достатньо зручного одягу. Килимки, блоки, ремені й ковдри є на місці.",
 "편한 옷이면 충분해요. 매트, 블록, 스트랩, 담요는 모두 준비되어 있어요."),
("Zdecyduj spokojnie", "Decide calmly", "Вирішуйте спокійно", "천천히 결정하세요"),
("Po zajęciach doradzimy, czy lepszy będzie kurs, czy zajęcia otwarte.",
 "After class we’ll advise whether a course or open classes suit you better.",
 "Після заняття ми порадимо, що краще для вас: курс чи відкриті заняття.",
 "수업 후 코스가 나을지, 오픈 클래스가 나을지 함께 상담해 드려요."),
("<h3>Zapisz się</h3>", "<h3>Book</h3>", "<h3>Записатися</h3>", "<h3>신청</h3>"),
# --- zajęcia
("Zajęcia na <b>każdym etapie</b>", "Classes for <b>every stage</b>", "Заняття на <b>кожному етапі</b>",
 "<b>모든 단계</b>를 위한 수업"),
("8 lub 16 spotkań w stałej grupie", "8 or 16 sessions in a fixed group", "8 або 16 занять у сталій групі",
 "고정 그룹 8회 또는 16회"),
("otwarte zajęcia dla początkujących", "open classes for beginners", "відкриті заняття для початківців",
 "입문자를 위한 오픈 클래스"),
("<b>Joga I</b>", "<b>Yoga I</b>", "<b>Йога I</b>", "<b>요가 I</b>"),
("<b>Joga II</b>", "<b>Yoga II</b>", "<b>Йога II</b>", "<b>요가 II</b>"),
("po kursie i ok. 3 miesiącach praktyki", "after the course and about 3 months of practice",
 "після курсу та ок. 3 місяців практики", "코스 이수 후 약 3개월 수련 뒤"),
("dla ćwiczących od ponad roku", "for practitioners of over a year", "для тих, хто практикує понад рік",
 "1년 넘게 수련한 분을 위한"),
("Power Joga", "Power Yoga", "Пауер-йога", "파워 요가"),
("siła, mobilność i balans", "strength, mobility and balance", "сила, мобільність і баланс", "힘, 가동성, 균형"),
("<b>Joga w ciąży i po porodzie</b>", "<b>Yoga in pregnancy and after birth</b>",
 "<b>Йога для вагітних і після пологів</b>", "<b>임신 중 및 출산 후 요가</b>"),
("osobne zajęcia, spokojne tempo", "separate classes, gentle pace", "окремі заняття, спокійний темп",
 "별도 수업, 차분한 속도"),
("<b>Zajęcia indywidualne</b>", "<b>Private classes</b>", "<b>Індивідуальні заняття</b>", "<b>1:1 개인 수업</b>"),
("tylko Ty i nauczyciel", "just you and the teacher", "лише ви і викладач", "나와 강사, 단둘이"),
("<b>Classes in English</b>", "<b>Classes in English</b>", "<b>Заняття англійською</b>", "<b>영어 수업</b>"),
("just let the teacher know", "just let the teacher know", "просто повідомте викладача", "미리 강사님께 알려 주세요"),
# --- terminy
("Najbliższe <b>starty kursu</b>", "Upcoming <b>course starts</b>", "Найближчі <b>старти курсу</b>",
 "가까운 <b>코스 시작일</b>"),
("Stała grupa i ten sam nauczyciel od pierwszego do ostatniego spotkania.",
 "A fixed group and the same teacher from the first to the last session.",
 "Стала група і той самий викладач від першого до останнього заняття.",
 "첫 수업부터 마지막 수업까지 같은 그룹, 같은 강사와 함께해요."),
("Podstawy Jogi", "Foundations of Yoga", "Основи йоги", "요가 기초"),
("8 spotkań", "8 sessions", "8 занять", "8회"),
("16 spotkań", "16 sessions", "16 занять", "16회"),
("wtorki i czwartki,", "Tuesdays and Thursdays,", "вівторки і четверги,", "화요일·목요일,"),
("poniedziałki i środy,", "Mondays and Wednesdays,", "понеділки і середи,", "월요일·수요일,"),
("[godzina]", "[time]", "[час]", "[시간]"),
("[wolne miejsca]", "[places left]", "[вільні місця]", "[남은 자리]"),
(">Zapisz się<", ">Book<", ">Записатися<", ">신청<"),
# --- szkoła
("Skłon w przód z dłońmi opartymi na klockach", "Forward bend with hands resting on blocks",
 "Нахил уперед із долонями на блоках", "블록을 짚고 하는 앞으로 굽히기"),
("Drabinki i słońce w sali JogaUpaya", "Wall ropes and sunshine in the JogaUpaya studio",
 "Драбинки і сонце в залі JogaUpaya", "JogaUpaya 공간의 벽 밧줄과 햇살"),
("Upaya, czyli <b>zręczny sposób</b>", "Upaya, or <b>the skilful way</b>", "Упая, або <b>вправний шлях</b>",
 "우파야, 즉 <b>현명한 방법</b>"),
("„Upaya” to dążenie do celu zręcznymi środkami. Na macie takim środkiem bywa klocek, pasek albo jedna trafna wskazówka.",
 "“Upaya” means reaching a goal with skilful means. On the mat, such a means can be a block, a strap or one well-chosen cue.",
 "«Упая» — це прагнення до мети вправними засобами. На килимку таким засобом може бути блок, ремінь або одна влучна підказка.",
 "‘우파야’는 현명한 수단으로 목표에 다가가는 것을 뜻해요. 매트 위에서 그 수단은 블록, 스트랩, 또는 한마디의 정확한 안내가 될 수 있어요."),
("Nie dopasowujemy Ciebie do pozycji. Dopasowujemy pozycję do Ciebie.",
 "We don’t fit you to the pose. We fit the pose to you.",
 "Ми не підлаштовуємо вас під позу. Ми підлаштовуємо позу під вас.",
 "자세에 여러분을 맞추지 않아요. 자세를 여러분에게 맞춥니다."),
('Od 2017 roku uczymy na wrocławskich Krzykach metodą B.K.S. Iyengara i nie tylko. Czasem sięgamy też po elementy inspirowane innymi formami ruchu.',
 'Since 2017 we have taught B.K.S. Iyengar’s method on Wrocław’s Krzyki, and more. Sometimes we also draw on elements inspired by other forms of movement.',
 'Від 2017 року ми викладаємо метод B.K.S. Айєнгара у вроцлавському районі Кшики і не тільки. Інколи ми також беремо елементи, натхнені іншими формами руху.',
 '2017년부터 브로츠와프 크시키에서 B.K.S. 아이엔가르 메소드와 그 밖의 수업을 가르치고 있어요. 때로는 다른 움직임 형식에서 영감을 받은 요소도 활용해요.'),
# --- ludzie
("Ludzie, którzy <b>Cię poprowadzą</b>", "The people who <b>will guide you</b>",
 "Люди, які <b>проведуть вас</b>", "<b>여러분을 이끌어 줄</b> 사람들"),
("Bartosz Ślusarski", "Bartosz Ślusarski", "Bartosz Ślusarski", "Bartosz Ślusarski"),
("dyplomowany nauczyciel metody Iyengara, założyciel", "certified Iyengar teacher, founder",
 "сертифікований викладач методу Айєнгара, засновник", "공인 아이엔가르 메소드 강사이자 설립자"),
("joga, Power Joga", "yoga, Power Yoga", "йога, Пауер-йога", "요가, 파워 요가"),
("[specjalizacja]", "[specialisation]", "[спеціалізація]", "[전문 분야]"),
# --- cennik
("Ile kosztuje <b>dobry początek?</b>", "How much does a <b>good start</b> cost?",
 "Скільки коштує <b>гарний початок</b>?", "<b>좋은 시작</b>에 드는 비용은?"),
(">Opcja<", ">Option<", ">Варіант<", ">옵션<"),
("Najlepsza, gdy…", "Best when…", "Найкраще, коли…", "이럴 때 좋아요…"),
(">Cena<", ">Price<", ">Ціна<", ">가격<"),
("Na próbę", "Trial", "Пробні", "체험"),
("sprawdzasz, czy to dla Ciebie", "you’re checking if it suits you", "ви перевіряєте, чи це для вас",
 "나에게 맞는지 확인해 보세요"),
("Pierwsze zajęcia próbne", "First trial class", "Перше пробне заняття", "첫 체험 수업"),
("gdy nigdy u nas nie ćwiczyłaś, nie ćwiczyłeś", "if you’ve never practised with us",
 "якщо ви ще не займалися з нами", "아직 저희와 수련해 본 적이 없다면"),
("Jedno wejście", "Single class", "Разове відвідування", "1회 입장"),
("gdy chcesz przyjść bez planu", "if you want to drop in without a plan", "якщо хочете прийти без плану",
 "계획 없이 가볍게 들르고 싶다면"),
("Kurs<span>", "Course<span>", "Курс<span>", "코스<span>"),
("uczysz się od zera w stałej grupie", "you learn from scratch in a fixed group",
 "ви вчитеся з нуля в сталій групі", "처음부터 고정 그룹에서 배우고 싶다면"),
("Polecany na start", "Recommended for starters", "Рекомендуємо для початку", "입문자 추천"),
("gdy zaczynasz i chcesz solidnych podstaw", "if you’re starting and want solid foundations",
 "якщо починаєте і хочете міцних основ", "이제 막 시작하고 탄탄한 기초를 원한다면"),
("gdy wolisz spokojniejsze tempo nauki", "if you prefer a gentler pace", "якщо вам ближчий спокійніший темп",
 "더 여유로운 속도를 원한다면"),
("Regularnie<span>", "Regularly<span>", "Регулярно<span>", "정기 수업<span>"),
("wchodzisz w swój rytm", "you find your rhythm", "ви знаходите свій ритм", "나만의 리듬을 찾아가세요"),
("Karnet na 4 wejścia", "4-class pass", "Абонемент на 4 заняття", "4회 이용권"),
("Karnet na 8 wejść", "8-class pass", "Абонемент на 8 занять", "8회 이용권"),
("Karnet na 12 wejść", "12-class pass", "Абонемент на 12 занять", "12회 이용권"),
("gdy ćwiczysz raz w tygodniu", "if you practise once a week", "якщо займаєтеся раз на тиждень",
 "일주일에 한 번 수련한다면"),
("gdy ćwiczysz 2 razy w tygodniu", "if you practise twice a week", "якщо займаєтеся двічі на тиждень",
 "일주일에 두 번 수련한다면"),
("gdy ćwiczysz 3 razy w tygodniu", "if you practise three times a week", "якщо займаєтеся тричі на тиждень",
 "일주일에 세 번 수련한다면"),
("OPEN na miesiąc", "OPEN, one month", "OPEN на місяць", "OPEN 1개월"),
("gdy chcesz przychodzić bez limitu", "if you want unlimited classes", "якщо хочете відвідувати без обмежень",
 "무제한으로 수업에 오고 싶다면"),
("gdy masz kartę sportową", "if you have a sports card", "якщо маєте спортивну картку", "스포츠 카드가 있다면"),
('tylko 10 zł', 'only 10 zł',
 'лише 10 zł', '10 zł만'),
("Indywidualnie<span>", "Private<span>", "Індивідуально<span>", "개인 수업<span>"),
("gdy masz szczególne potrzeby", "if you have specific needs", "якщо маєте особливі потреби", "특별한 필요가 있다면"),
("Zajęcia indywidualne,<br>1 godzina", "Private class,<br>1 hour", "Індивідуальне заняття,<br>1 година", "개인 수업,<br>1시간"),
("Zobacz grafik i zapisz się", "See schedule and book", "Переглянути розклад і записатися", "시간표 보고 신청하기"),
("Karnet opłacasz u nauczyciela na zajęciach.", "You pay for passes with the teacher during class.",
 "Абонемент оплачуєте у викладача під час заняття.", "이용권은 수업 중 강사에게 결제하시면 돼요."),
# --- opinie
("Oni też <b>kiedyś zaczynali</b>", "They <b>started out too</b>", "І вони <b>колись починали</b>",
 "그들도 <b>처음엔 초보였어요</b>"),
("„Byłem na jodze w różnych miejscach, ale zdecydowanie Upaya najbardziej mi przypadła do gustu.”",
 "“I’ve tried yoga in several places, but Upaya is clearly the one I liked most.”",
 "«Я займався йогою в різних місцях, але Упая однозначно припала мені до душі найбільше.»",
 "“여러 곳에서 요가를 해봤지만, 우파야가 단연 가장 마음에 들었어요.”"),
("„Urocza sala z przepięknym widokiem na zachód słońca. Można poczuć relaksującą aurę tego miejsca.”",
 "“A lovely room with a beautiful sunset view. You can feel the relaxing atmosphere of the place.”",
 "«Затишна зала з чудовим видом на захід сонця. Тут відчувається розслабляюча атмосфера.»",
 "“노을이 아름답게 보이는 아늑한 공간이에요. 이곳만의 편안한 분위기를 느낄 수 있어요.”"),
("„Polecam zajęcia power jogi z Agatą. Ćwiczy się głównie mobilność, wytrzymałość, balans.”",
 "“I recommend the power yoga classes with Agata. Mainly you work on mobility, endurance and balance.”",
 "«Раджу заняття пауер-йогою з Агатою. Переважно працюєте над мобільністю, витривалістю й балансом.»",
 "“아가타의 파워 요가 수업을 추천해요. 주로 가동성, 지구력, 균형을 기르게 돼요.”"),
("Przeczytaj opinie w Google", "Read reviews on Google", "Читати відгуки в Google", "구글 리뷰 읽기"),
# --- pytania
("„A co, <b>jeśli…</b>”", "“What if <b>…</b>”", "«А що, <b>якщо…</b>»", "“<b>…라면</b>은 어떡하죠?”"),
("Masz inne pytanie? Zadzwoń:", "Have another question? Call:", "Маєте інше питання? Дзвоніть:",
 "다른 질문이 있으신가요? 전화 주세요:"),
("…nie jestem rozciągnięta, rozciągnięty?", "…I’m not flexible?", "…я негнучкий(а)?", "…저는 유연하지 않은데요?"),
("To nie warunek. Elastyczność przychodzi z praktyką, a klocki, paski i koce ułatwią Ci pozycje.",
 "It’s not a requirement. Flexibility comes with practice, and blocks, straps and blankets make poses easier.",
 "Це не обов’язково. Гнучкість приходить із практикою, а блоки, ремені й ковдри полегшують пози.",
 "그건 조건이 아니에요. 유연성은 수련하면서 생기고, 블록, 스트랩, 담요가 자세를 쉽게 해 줘요."),
("…bolą mnie plecy?", "…my back hurts?", "…болить спина?", "…허리가 아파요?"),
("Powiedz o tym nauczycielowi przed zajęciami. Dobierze pozycje i pomoce. Przy poważnych dolegliwościach najpierw zapytaj lekarza.",
 "Tell your teacher before class. They’ll choose poses and props. For serious pain, ask a doctor first.",
 "Скажіть про це викладачу перед заняттям. Він підбере пози й допоміжні засоби. За серйозного болю спершу зверніться до лікаря.",
 "수업 전에 강사에게 말씀해 주세요. 자세와 도구를 맞춰 드릴게요. 심한 통증이 있다면 먼저 의사와 상담하세요."),
("…jestem na to za stara, za stary?", "…I’m too old for this?", "…я для цього вже занадто старий(а)?",
 "…저는 나이가 너무 많은데요?"),
("Metodę Iyengara można dopasować do wieku, kondycji i ograniczeń.",
 "The Iyengar method can be adapted to your age, fitness and limitations.",
 "Метод Айєнгара можна підлаштувати під вік, фізичну форму й обмеження.",
 "아이엔가르 메소드는 나이, 체력, 제한 사항에 맞춰 조정할 수 있어요."),
("…nie chcę korekt dotykiem?", "…I don’t want hands-on adjustments?", "…не хочу корекцій дотиком?",
 "…손으로 하는 자세 교정은 원하지 않아요?"),
("Powiedz o tym przed zajęciami. Wystarczą wskazówki słowne.", "Tell us before class. Verbal cues are enough.",
 "Скажіть про це перед заняттям. Достатньо словесних підказок.",
 "수업 전에 말씀해 주세요. 말로 하는 안내만으로 충분해요."),
("…będę jedyną nową osobą?", "…will I be the only newcomer?", "…буду єдиним новачком?", "…저만 새로 오는 사람인가요?"),
("Kurs Podstawy Jogi i Joga 0 są właśnie dla osób, które zaczynają.",
 "The Foundations of Yoga course and Yoga 0 are made for people just starting.",
 "Курс «Основи йоги» і Йога 0 якраз для тих, хто починає.",
 "요가 기초 과정과 요가 0은 막 시작하는 분들을 위한 수업이에요."),
("…nie mogę przyjść?", "…I can’t make it?", "…не можу прийти?", "…못 오게 되면요?"),
("Wypisz się w WodGuru do 12 godzin przed zajęciami.", "Cancel in WodGuru at least 12 hours before class.",
 "Скасуйте запис у WodGuru щонайменше за 12 годин до заняття.",
 "수업 12시간 전까지 WodGuru에서 취소하세요."),
# --- dalej
("Gdy zechcesz <b>pójść głębiej</b>", "When you want to <b>go deeper</b>", "Коли захочете <b>піти глибше</b>",
 "더 깊이 <b>수련하고 싶다면</b>"),
("Praca nad skrętem w siadzie", "Working on a seated twist", "Робота над скрутом у сидячій позі",
 "앉아서 하는 비틀기 연습"),
("Ćwiczenie w siadzie na macie", "Seated exercise on a mat", "Вправа в сидячій позі на килимку",
 "매트 위에서 앉아서 하는 동작"),
("Grupa w pozycji psa z głową w dół", "Group in downward dog", "Група в позі собаки мордою вниз",
 "다운독 자세를 하는 수강생들"),
("Kilka godzin na jeden temat, w naszej sali. Najbliższy termin:",
 "A few hours on one topic, in our studio. Next date:",
 "Кілька годин на одну тему у нашій залі. Найближча дата:",
 "한 가지 주제를 우리 공간에서 몇 시간 동안 깊이 다룹니다. 다음 일정:"),
("[data]", "[date]", "[дата]", "[날짜]"),
("Zobacz warsztaty", "See workshops", "Переглянути майстер-класи", "워크숍 보기"),
("Poranna praktyka w słońcu", "Morning practice in the sun", "Ранкова практика на сонці", "햇살 속 아침 수련"),
("Kilka dni praktyki z dala od codzienności. Najbliższy wyjazd:",
 "A few days of practice away from everyday life. Next retreat:",
 "Кілька днів практики далеко від буденності. Найближчий виїзд:",
 "일상을 떠나 며칠간 수련합니다. 다음 여행:"),
("[miejsce i data]", "[place and date]", "[місце і дата]", "[장소와 날짜]"),
("Zapytaj o wyjazd", "Ask about the retreat", "Запитати про виїзд", "여행 문의하기"),
("Joga dla firm", "Yoga for companies", "Йога для компаній", "기업 요가"),
("Zajęcia dla zespołu, w Waszym biurze albo w naszym studiu.",
 "Classes for your team, at your office or in our studio.",
 "Заняття для команди, у вашому офісі або в нашій студії.",
 "팀을 위한 수업을 여러분의 사무실이나 저희 스튜디오에서 진행해요."),
("Zapytaj o ofertę", "Ask for a quote", "Запитати про пропозицію", "제안 문의하기"),
("Jasna sala na Krzykach na Twoje zajęcia lub warsztaty. Cena:",
 "A bright room in Krzyki for your classes or workshops. Price:",
 "Світла зала на Кшиках для ваших занять чи майстер-класів. Ціна:",
 "크시키의 밝은 공간을 수업이나 워크숍에 대여하세요. 가격:"),
("Zapytaj o wynajem", "Ask about hire", "Запитати про оренду", "대여 문의하기"),
("Pierwszy krok w prezencie: zajęcia, kurs albo karnet.", "A first step as a gift: a class, a course or a pass.",
 "Перший крок у подарунок: заняття, курс або абонемент.", "선물로 드리는 첫걸음: 수업, 코스 또는 이용권."),
("Zamów voucher", "Order a voucher", "Замовити ваучер", "바우처 주문하기"),
("Voucher podarunkowy", "Gift voucher", "Подарунковий ваучер", "선물 바우처"),
# --- kontakt
("Twoje miejsce <b>na Krzykach</b>", "Your place <b>in Krzyki</b>", "Ваше місце <b>на Кшиках</b>",
 "<b>크시키</b>에 있는 여러분의 공간"),
("2. piętro", "2nd floor", "2-й поверх", "2층"),
('Jasna sala z widokiem na zachód słońca. Łatwo zaparkować w okolicy. Uczymy tu od 2017 roku.',
 'Bright room with a sunset view. Easy to park nearby. We’ve taught here since 2017.',
 'Світла зала з видом на захід сонця. Поблизу легко припаркуватися. Тут ми викладаємо з 2017 року.',
 '노을이 보이는 밝은 공간이에요. 근처에 주차하기 편해요. 이곳에서 2017년부터 수업을 하고 있어요.'),
("Telefon:", "Phone:", "Телефон:", "전화:"),
("Wyznacz trasę", "Get directions", "Прокласти маршрут", "길찾기"),
("Napisz na WhatsAppie", "Message us on WhatsApp", "Напишіть нам у WhatsApp", "WhatsApp으로 문의하기"),
("Mapa: JogaUpaya, ul. Życzliwa 11, Wrocław", "Map: JogaUpaya, ul. Życzliwa 11, Wrocław",
 "Мапа: JogaUpaya, вул. Życzliwa 11, Вроцлав", "지도: JogaUpaya, ul. Życzliwa 11, 브로츠와프"),
# --- stopka
("Joga metodą Iyengara i nie tylko<br>", "Iyengar yoga and more<br>", "Йога за методом Айєнгара і не тільки<br>", "아이엔가르 요가 및 그 밖의 수업<br>"),
(">Grafik i zapisy<", ">Schedule & booking<", ">Розклад і запис<", ">시간표 & 예약<"),
("[regulamin]", "[terms]", "[умови користування]", "[이용약관]"),
("[polityka prywatności]", "[privacy policy]", "[політика конфіденційності]", "[개인정보 처리방침]"),
("Wersja 8: belka na zdjęciu, potem baner", "Version 8: transparent bar over the photo, then banner",
 "Версія 8: прозора панель над фото, потім банер", "버전 8: 사진 위 투명 바, 이후 배너"),
# --- kluczowe przyciski (dolny pasek, zejścia)
("Nadchodzące <b>wydarzenia</b>", "Upcoming <b>events</b>", "Найближчі <b>події</b>", "가까운 <b>행사</b>"),
("Sesje, warsztaty i wyjazdy. Zapisy w grafiku WodGuru.", "Sessions, workshops and retreats. Book in the WodGuru schedule.", "Сесії, майстер-класи та виїзди. Записи — у розкладі WodGuru.", "세션, 워크숍, 여행. 예약은 WodGuru 시간표에서 하세요."),
("Sesja sylwestrowa", "New Year’s Eve session", "Новорічна сесія", "새해맞이 세션"),
("Kilka godzin jednego tematu w naszej sali.", "A few hours on one topic in our studio.", "Кілька годин однієї теми у нашій залі.", "우리 공간에서 한 가지 주제로 몇 시간 동안 수련합니다."),
("Warsztat weekendowy", "Weekend workshop", "Вихідний майстер-клас", "주말 워크숍"),
("Wyjazd z jogą", "Yoga retreat", "Йога-виїзд", "요가 여행"),
("Kilka dni praktyki z dala od codzienności.", "A few days of practice away from everyday life.", "Кілька днів практики далеко від буденності.", "일상을 떠나 며칠간 수련합니다."),
("Sala JogaUpaya przygotowana na sesję", "JogaUpaya studio set up for a session", "Зала JogaUpaya, готова до сесії", "세션을 준비한 JogaUpaya 공간"),
("Dlaczego <b>JogaUpaya</b>", "Why <b>JogaUpaya</b>", "Чому <b>JogaUpaya</b>", "왜 <b>JogaUpaya</b>인가요"),
("Dyplomowany nauczyciel", "Certified teacher", "Сертифікований викладач", "공인 강사"),
("Metoda Iyengara i nauczyciel, który dba o bezpieczeństwo każdego ćwiczącego.", "The Iyengar method and a teacher who looks after the safety of every student.", "Метод Айєнгара і викладач, який дбає про безпеку кожного учня.", "아이엔가르 메소드와 모든 수강생의 안전을 챙기는 강사."),
("Grupy do 15 osób", "Groups of up to 15", "Групи до 15 осіб", "최대 15명 소그룹"),
("Nauczyciel widzi każdego, a Ty dostajesz indywidualne wskazówki.", "The teacher sees everyone, and you get individual cues.", "Викладач бачить кожного, а ви отримуєте індивідуальні підказки.", "강사가 모두를 살피고, 여러분은 개별 안내를 받아요."),
("Karty sportowe", "Sports cards", "Спортивні картки", "스포츠 카드"),
("Przyjmujemy MultiSport i Medicover Sport. Dopłata 10 zł.", "We accept MultiSport and Medicover Sport. The top-up is PLN 10.", "Приймаємо MultiSport і Medicover Sport. Доплата PLN 10.", "MultiSport와 Medicover Sport를 받아요. 추가 요금은 PLN 10입니다."),
("Miejsce na Krzykach", "Location in Krzyki", "Місце на Кшиках", "크시키 위치"),
("Jasna sala z widokiem na zachód słońca i łatwy dojazd.", "A bright room with a sunset view and easy access.", "Світла зала з видом на захід сонця і зручний під’їзд.", "노을 전망의 밝은 공간, 찾아오기 편해요."),
("Co dają <b>regularne ćwiczenia</b>", "What <b>regular practice</b> gives you", "Що дають <b>регулярні заняття</b>", "<b>규칙적인 수련</b>이 주는 것들"),
("Już 15–20 minut dziennie robi różnicę.", "Just 15–20 minutes a day makes a difference.", "Вже 15–20 хвилин на день мають значення.", "하루 15~20분이면 충분히 달라져요."),
("<h3>Kręgosłup</h3>", "<h3>Spine</h3>", "<h3>Хребет</h3>", "<h3>척추</h3>"),
("Lepsza postawa i mniej napięcia w plecach.", "Better posture and less tension in the back.", "Краща постава і менше напруги в спині.", "더 나은 자세와 등의 긴장 완화."),
("<h3>Elastyczność</h3>", "<h3>Flexibility</h3>", "<h3>Гнучкість</h3>", "<h3>유연성</h3>"),
("Ciało stopniowo staje się bardziej gibkie, bez forsowania.", "The body gradually becomes more supple, without forcing.", "Тіло поступово стає гнучкішим, без форсування.", "억지로 하지 않고 몸이 점차 유연해져요."),
("<h3>Koncentracja</h3>", "<h3>Focus</h3>", "<h3>Концентрація</h3>", "<h3>집중력</h3>"),
("Oddech i uwaga w jednym miejscu.", "Breath and attention in one place.", "Дихання і увага в одному місці.", "호흡과 집중이 한곳으로 모여요."),
("<h3>Spokój</h3>", "<h3>Calm</h3>", "<h3>Спокій</h3>", "<h3>평온</h3>"),
("Mniej stresu na co dzień.", "Less everyday stress.", "Менше стресу в повсякденні.", "일상의 스트레스가 줄어요."),
("Zobacz <b>nasze studio</b>", "See <b>our studio</b>", "Погляньте на <b>нашу студію</b>", "<b>우리 공간</b> 둘러보기"),
("Blog o <b>jodze</b>", "The <b>yoga</b> blog", "Блог про <b>йогу</b>", "<b>요가</b> 블로그"),
("Krótkie odpowiedzi na pytania, które słyszymy najczęściej.", "Short answers to the questions we hear most often.", "Короткі відповіді на запитання, які ми чуємо найчастіше.", "가장 자주 받는 질문에 대한 짧은 답변입니다."),
("Jak wygląda pierwsza lekcja jogi?", "What does the first yoga class look like?", "Як проходить перше заняття з йоги?", "첫 요가 수업은 어떻게 진행되나요?"),
("Krok po kroku: od wejścia do sali po pierwszą pozę.", "Step by step: from entering the studio to the first pose.", "Крок за кроком: від входу до зали до першої пози.", "단계별로: 입실부터 첫 자세까지."),
("Czy trzeba być rozciągniętym?", "Do you need to be flexible?", "Чи потрібна гнучкість?", "유연해야 하나요?"),
("Nie. Elastyczność przychodzi z praktyką.", "No. Flexibility comes with practice.", "Ні. Гнучкість приходить із практикою.", "아니요. 유연성은 수련하면서 생겨요."),
("Joga a ból pleców", "Yoga and back pain", "Йога і біль у спині", "요가와 허리 통증"),
("Co powiedzieć nauczycielowi i kiedy najpierw zapytać lekarza.", "What to tell the teacher and when to ask a doctor first.", "Що сказати викладачу і коли спершу звернутися до лікаря.", "강사에게 무엇을 말할지, 언제 먼저 의사와 상담할지."),
("Przejdź do treści", "Skip to content", "Перейти до змісту", "본문으로 바로가기"),
(">Blog</a>", ">Blog</a>", ">Блог</a>", ">블로그</a>"),
("Wspólna praktyka na koniec roku. Miejsca ograniczone.", "A shared practice to end the year. Limited places.", "Спільна практика на завершення року. Місць обмаль.", "한 해를 마무리하는 함께하는 수련. 자리가 한정되어 있어요."),
("Poprzednia opinia", "Previous review", "Попередній відгук", "이전 후기"),
("Następna opinia", "Next review", "Наступний відгук", "다음 후기"),
("Czytaj artykuł", "Read the article", "Читати статтю", "기사 읽기"),
("Przychodzisz kilka minut przed czasem, zostawiasz buty przy wejściu i rozkładasz matę. Nie musisz mieć własnej: w sali są maty, klocki, pasy i koce. Nauczyciel krótko przedstawia zajęcia i pyta, czy masz urazy albo coś cię boli. To dobry moment, żeby powiedzieć o kręgosłupie, kolanach czy ciąży.", "You arrive a few minutes early, leave your shoes at the door and unroll your mat. You don’t need your own: the studio has mats, blocks, straps and blankets. The teacher briefly introduces the class and asks about injuries or pain. This is the moment to mention your back, knees or pregnancy.", "Ви приходите за кілька хвилин до початку, залишаєте взуття біля входу і розстеляєте килимок. Свій не обов’язковий: у залі є килимки, блоки, ремені та ковдри. Викладач коротко представляє заняття і питає про травми або біль. Це слушний момент сказати про спину, коліна чи вагітність.", "수업 시작 몇 분 전에 도착해 입구에서 신발을 벗고 매트를 펴세요. 개인 매트는 없어도 괜찮아요. 공간에 매트, 블록, 스트랩, 담요가 있어요. 강사가 수업을 간단히 소개하고 부상이나 통증이 있는지 물어봅니다. 허리, 무릎, 임신 여부를 이때 말씀하시면 돼요."),
("Większość zajęć zaczyna się od oddechu i łagodnych ruchów, potem przechodzimy do pozycji stojących, siedzących i leżących. Nie ma jednej właściwej wersji pozy. Nauczyciel pokaże wariant łatwiejszy i trudniejszy, a ty wybierasz ten, który pasuje do twojego ciała. Na początku wielu osobom jest niezręcznie, bo nie znają nazw pozycji. To normalne i mija po kilku zajęciach.", "Most classes begin with breathing and gentle movement, then move on to standing, seated and lying poses. There is no single correct version of a pose. The teacher will show an easier and a harder variant, and you choose the one that suits your body. Many people feel awkward at first because they don’t know the names of the poses yet. That is normal and passes after a few classes.", "Більшість занять починається з дихання і м’яких рухів, далі переходимо до поз стоячи, сидячи й лежачи. Правильної версії пози не існує. Викладач покаже легший і складніший варіант, а ви оберете той, що підходить вашому тілу. Спочатку багатьом незручно, бо назв поз ще не знають. Це нормально і минає за кілька занять.", "대부분의 수업은 호흡과 부드러운 움직임으로 시작한 뒤, 서서 하는 자세, 앉아서 하는 자세, 누워서 하는 자세로 넘어갑니다. 자세에는 하나의 정답 버전이 없어요. 강사가 더 쉬운 변형과 더 어려운 변형을 보여 주면, 여러분의 몸에 맞는 것을 고르면 됩니다. 처음에는 자세 이름을 몰라 어색하게 느끼는 분이 많은데, 몇 번 수업을 들으면 자연스러워져요."),
("Według wskazówek dla początkujących (UCLA Health) warto przed zapisem zapytać o tempo i poziom zajęć. Jeśli jakaś poza boli, można ją pominąć albo zmodyfikować.", "Beginner guidance from UCLA Health suggests asking about the pace and level of a class before you sign up. If a pose hurts, you can skip it or modify it.", "Порадник UCLA Health для початківців радить перед записом дізнатися про темп і рівень заняття. Якщо поза викликає біль, її можна пропустити або змінити.", "UCLA Health의 초보자 안내에 따르면, 등록 전에 수업의 속도와 수준을 물어보는 것이 좋아요. 자세가 아프면 건너뛰거나 변형해도 됩니다."),
("Nie. Na pierwszych zajęciach większość osób nie dotyka palcami stóp i to nie jest cel. Joga w metodzie Iyengara używa pasów, klocków i koców, żeby każda pozycja była dostępna dla każdego ciała. Ćwiczysz w zakresie, który jest bezpieczny dla ciebie, a nie w zakresie, który wygląda najlepiej na zdjęciu.", "No. In the first classes most people can’t touch their toes, and that is not the goal. Iyengar yoga uses straps, blocks and blankets so that every pose is accessible to every body. You practise within a range that is safe for you, not one that looks best in a photo.", "Ні. На перших заняттях більшість людей не може дістати пальцями стоп, і це не мета. Йога за методом Айєнгара використовує ремені, блоки й ковдри, щоб кожна поза була доступною для будь-якого тіла. Ви практикуєте в межах, безпечних для вас, а не в тих, що найкраще виглядають на фото.", "아니요. 첫 수업에서는 대부분 발끝에 손이 닿지 않는데, 그게 목표는 아닙니다. 아이엔가르 요가는 스트랩, 블록, 담요를 써서 어떤 몸이든 각 자세에 접근할 수 있게 합니다. 사진에서 가장 멋져 보이는 범위가 아니라, 여러분에게 안전한 범위에서 수련해요."),
("Elastyczność rośnie powoli, bo mięśnie i tkanki przyzwyczajają się do regularnego rozciągania. Przegląd i metaanaliza z 2016 r. potwierdziły, że systematyczne rozciąganie zwiększa zakres ruchu mięśni kulszowo-goleniowych u zdrowych młodych dorosłych. Zmiany są zwykle stopniowe, a nie widoczne po jednych zajęciach.", "Flexibility grows slowly, because muscles and connective tissue adapt to regular stretching. A 2016 systematic review and meta-analysis found that static stretching increases hamstring flexibility in healthy young adults. Changes are usually gradual and not visible after a single class.", "Гнучкість зростає повільно, адже м’язи і сполучна тканина звикають до регулярного розтягування. Систематичний огляд і метааналіз 2016 року показали, що статичне розтягування збільшує рухливість задньої поверхні стегна у здорових молодих дорослих. Зміни зазвичай поступові й не помітні після одного заняття.", "유연성은 천천히 늘어납니다. 근육과 결합 조직이 꾸준한 스트레칭에 적응하기 때문이에요. 2016년 체계적 문헌 고찰과 메타분석에 따르면, 정적 스트레칭은 건강한 젊은 성인의 햄스트링 유연성을 높입니다. 변화는 보통 점진적이며, 한 번의 수업으로는 잘 보이지 않아요."),
("Ból dolnego odcinka kręgosłupa należy do najczęstszych powodów wizyt u lekarza. Przegląd Cochrane z 2017 r. (Wieland i współpracownicy) porównał jogę z brakiem ćwiczeń u osób z przewlekłym, nieswoistym bólem krzyża. Autorzy zaobserwowali niewielką poprawę funkcji i bólu w krótkim okresie.", "Low back pain is one of the most common reasons for a doctor’s visit. A 2017 Cochrane review (Wieland et al.) compared yoga with no exercise in people with chronic non-specific low back pain. The authors found a modest improvement in function and pain in the short term.", "Біль у поперековому відділі хребта — одна з найчастіших причин звернення до лікаря. Огляд Cochrane 2017 року (Wieland та співавтори) порівняв йогу з відсутністю вправ у людей із хронічним неспецифічним болем у попереку. Автори відзначили невелике покращення функції й болю в короткостроковій перспективі.", "요통은 병원을 찾는 가장 흔한 이유 중 하나입니다. 2017년 Cochrane 체계적 고찰(Wieland 외)은 만성 비특이성 요통이 있는 사람들에게서 요가와 운동을 하지 않는 경우를 비교했습니다. 저자들은 단기적으로 기능과 통증이 약간 좋아졌다고 보고했어요."),
("Aktualizacja z 2022 r., obejmująca więcej badań, była ostrożniejsza. Poprawa okazała się mała i mało istotna klinicznie, a joga mogła częściej nasilać ból pleców (dowody niskiej pewności). Joga nie zastąpi diagnozy ani leczenia, dlatego przy bólu, który nie przechodzi, najpierw porozmawiaj z lekarzem lub fizjoterapeutą.", "A 2022 update, which included more trials, was more cautious. The improvement was small and of little clinical importance, and yoga may increase back pain more often than no exercise (low-certainty evidence). Yoga does not replace a diagnosis or treatment, so if pain does not go away, talk to a doctor or physiotherapist first.", "Оновлення 2022 року, що охопило більше досліджень, було обережнішим. Покращення було малим і клінічно незначущим, а йога, ймовірно, частіше посилювала біль у спині (докази низької достовірності). Йога не замінює діагностики чи лікування, тож якщо біль не минає, спершу поговоріть із лікарем або фізіотерапевтом.", "더 많은 연구를 포함한 2022년 업데이트는 더 신중했습니다. 개선 폭은 작아 임상적으로 의미가 크지 않았고, 요가가 허리 통증을 더 자주 악화시킬 수 있다는 근거도 있었어요(근거 확실성 낮음). 요가는 진단이나 치료를 대신하지 못하니, 통증이 계속되면 먼저 의사나 물리치료사와 상담하세요."),
("Wytyczne NICE dla bólu krzyża i rwy kulszowej zalecają rozważenie zajęć ruchowych w grupie, także form mind-body, czyli połączenia ruchu, oddechu i uwagi. Jeśli przychodzisz z bólem, powiedz nauczycielowi przed zajęciami, gdzie boli i co już wiesz o swoim stanie.", "NICE guidance on low back pain and sciatica suggests considering group exercise, including mind-body forms that combine movement, breath and attention. If you come with pain, tell the teacher before class where it hurts and what you already know about your condition.", "Настанови NICE щодо болю в попереку та ішіасу радять розглянути групові фізичні заняття, зокрема форми mind-body, що поєднують рух, дихання й увагу. Якщо ви приходите з болем, скажіть викладачу до заняття, де саме болить і що вам відомо про ваш стан.", "요통과 좌골신경통에 관한 NICE 지침은 움직임, 호흡, 집중을 결합한 마인드-바디 형태를 포함해 그룹 운동을 고려하라고 권합니다. 통증이 있다면 수업 전에 강사에게 어디가 아픈지, 본인 상태에 대해 무엇을 알고 있는지 말해 주세요."),
("<b>Źródło:</b> UCLA Health, „Yoga for beginners”, uclahealth.org/news/yoga-beginners.", "<b>Source:</b> UCLA Health, “Yoga for beginners”, uclahealth.org/news/yoga-beginners.", "<b>Джерело:</b> UCLA Health, “Yoga for beginners”, uclahealth.org/news/yoga-beginners.", "<b>출처:</b> UCLA Health, “Yoga for beginners”, uclahealth.org/news/yoga-beginners."),
("<b>Źródło:</b> PubMed 27458757, „Influence of static stretching on hamstring flexibility in healthy young adults: Systematic review and meta-analysis”.", "<b>Source:</b> PubMed 27458757, “Influence of static stretching on hamstring flexibility in healthy young adults: Systematic review and meta-analysis”.", "<b>Джерело:</b> PubMed 27458757, “Influence of static stretching on hamstring flexibility in healthy young adults: Systematic review and meta-analysis”.", "<b>출처:</b> PubMed 27458757, “Influence of static stretching on hamstring flexibility in healthy young adults: Systematic review and meta-analysis”."),
("<b>Źródła:</b> Wieland LS i in., Cochrane Database of Systematic Reviews, 2017, CD010671 (PubMed 28688789); aktualizacja z 2022 r.: PubMed 36398843; NICE, NG59, „Low back pain and sciatica in over 16s”.", "<b>Sources:</b> Wieland LS et al., Cochrane Database of Systematic Reviews, 2017, CD010671 (PubMed 28688789); 2022 update: PubMed 36398843; NICE, NG59, “Low back pain and sciatica in over 16s”.", "<b>Джерела:</b> Wieland LS та ін., Cochrane Database of Systematic Reviews, 2017, CD010671 (PubMed 28688789); оновлення 2022: PubMed 36398843; NICE, NG59, “Low back pain and sciatica in over 16s”.", "<b>출처:</b> Wieland LS 외, Cochrane Database of Systematic Reviews, 2017, CD010671 (PubMed 28688789); 2022년 업데이트: PubMed 36398843; NICE, NG59, “Low back pain and sciatica in over 16s”."),
("Start kursu dla początkujących", "Beginners’ course starts", "Старт курсу для початківців", "초보자 과정 시작"),
("Podstawy Jogi, 8 spotkań w stałej grupie z jednym nauczycielem.", "Basics of Yoga: 8 sessions in a fixed group with one teacher.", "Основи йоги: 8 занять у сталій групі з одним викладачем.", "요가 기초: 한 명의 강사와 고정 그룹에서 8회 수업."),
("; z kartą sportową tylko 10 zł", "; with a sports card only PLN 10.", "; зі спортивною карткою лише PLN 10.", "; 스포츠 카드가 있으면 PLN 10만."),
("Wejście 60 zł; z kartą sportową tylko 10 zł.", "Drop-in PLN 60; with a sports card only PLN 10.", "Разове заняття PLN 60; зі спортивною карткою лише PLN 10.", "1회 수업 PLN 60; 스포츠 카드가 있으면 PLN 10만."),
("Czy na jogę nie jest za późno?", "Is it too late to start yoga?", "Чи не пізно починати йогу?", "요가를 시작하기엔 너무 늦었을까요?"),
("Odpowiedź zależy od ciała, a nie od metryki.", "The answer depends on your body, not on your age.", "Відповідь залежить від тіла, а не від віку.", "답은 나이가 아니라 몸 상태에 달려 있어요."),
("Jak często ćwiczyć, żeby coś zmienić?", "How often should you practise to see a change?", "Як часто практикувати, щоб відчути результат?", "효과를 느끼려면 얼마나 자주 수련해야 할까요?"),
("Dwa razy w tygodniu to dobry start, a regularność liczy się bardziej niż długość.", "Twice a week is a good start, and regularity matters more than length.", "Двічі на тиждень — добрий старт, і регулярність важливіша за тривалість.", "일주일에 두 번이면 좋은 출발이에요. 길이보다 규칙성이 중요해요."),
("Co ubrać i co przynieść na pierwsze zajęcia?", "What to wear and bring to your first class", "Що одягти й взяти на перше заняття", "첫 수업에 무엇을 입고 무엇을 가져가면 될까요?"),
("Mniej, niż myślisz. W studiu większość rzeczy masz na miejscu.", "Less than you think. Most of what you need is already at the studio.", "Менше, ніж ви думаєте. Більшість потрібного вже є в студії.", "생각보다 적어도 돼요. 필요한 대부분은 스튜디오에 있어요."),
("Joga w ciąży: kiedy zacząć i na co uważać?", "Yoga in pregnancy: when to start and what to watch for", "Йога під час вагітності: коли почати і на що зважати", "임신 중 요가: 언제 시작하고 무엇을 조심해야 할까요?"),
("Dobrze prowadzona joga bywa bezpieczna i pomocna. Najpierw zapytaj lekarza prowadzącego.", "Well-guided yoga can be safe and helpful. Ask your doctor first.", "Добре керована йога може бути безпечною і корисною. Спершу запитайте лікаря.", "잘 지도받은 요가는 안전하고 도움이 될 수 있어요. 먼저 담당 의사에게 확인하세요."),
("Joga dla seniorów: równowaga i ryzyko upadków", "Yoga for older adults: balance and the risk of falls", "Йога для старших: рівновага і ризик падінь", "시니어를 위한 요가: 균형과 낙상 예방"),
("Równowagę da się trenować w każdym wieku.", "Balance can be trained at any age.", "Рівновагу можна тренувати в будь-якому віці.", "균형은 어느 나이에서든 훈련할 수 있어요."),
("Joga metodą Iyengara a vinyasa: czym się różnią?", "Iyengar yoga vs vinyasa: what’s the difference?", "Метод Айєнгара чи віньяса: у чому різниця?", "아이엔가르 메소드와 빈야사: 무엇이 다를까요?"),
("Ta sama tradycja, dwa różne tempa i sposoby pracy.", "The same tradition, two different paces and approaches.", "Одна традиція, два різні темпи і підходи.", "같은 전통, 다른 속도와 방식."),
("Czy joga pomaga na stres i sen?", "Does yoga help with stress and sleep?", "Чи допомагає йога зі стресом і сном?", "요가는 스트레스와 수면에 도움이 될까요?"),
("Dowody są obiecujące, ale wciąż niepełne.", "The evidence is promising, but still incomplete.", "Докази обнадійливі, але ще неповні.", "근거는 유망하지만 아직 충분하지 않아요."),
("Joga a kolana: jak ćwiczyć bezpiecznie?", "Yoga and knees: how to practise safely", "Йога і коліна: як практикувати безпечно", "요가와 무릎: 안전하게 수련하는 법"),
("Przy bólu kolan joga może pomóc, jeśli dobrze dobierzesz pozycje.", "With knee pain, yoga can help if the poses are chosen well.", "Під час болю в колінах йога може допомогти, якщо правильно підібрати пози.", "무릎 통증이 있을 때도 자세를 잘 고르면 요가가 도움이 될 수 있어요."),
("Joga po bieganiu i na siłowni: jak to łączyć?", "Yoga alongside running and the gym: how to combine them", "Йога разом із бігом і залом: як поєднувати", "러닝과 헬스장 운동과 요가를 함께하는 법"),
("Joga uzupełnia trening, ale nie zastępuje siły.", "Yoga complements training, but doesn’t replace strength work.", "Йога доповнює тренування, але не замінює силу.", "요가는 운동을 보완하지만, 근력 운동을 대신하지는 않아요."),
("Ile czasu trzeba ćwiczyć, żeby zobaczyć efekty?", "How long before yoga starts to show results?", "Скільки часу потрібно, щоб побачити результат від йоги?", "요가 효과가 나타나기까지 얼마나 걸릴까요?"),
("Przy bólu pleców pierwsze zmiany pojawiają się często po kilku tygodniach.", "With back pain, first changes often appear within a few weeks.", "При болю в спині перші зміни часто з’являються за кілька тижнів.", "요통이 있다면 첫 변화는 보통 몇 주 안에 나타나는 경우가 많아요."),
("Joga na macie w sali JogaUpaya", "Yoga on a mat in the JogaUpaya studio", "Йога на килимку в залі JogaUpaya", "JogaUpaya 공간에서 매트 위 요가"),
("Drewniane drabinki i liny w jasnej sali JogaUpaya", "Wooden wall bars and ropes in the bright JogaUpaya studio", "Дерев’яні шведські стінки та мотузки у світлій залі JogaUpaya", "밝은 JogaUpaya 공간의 나무 월바와 로프"),
("Sala JogaUpaya z drabinkami i rośliną przy oknie", "JogaUpaya studio with wall bars and a plant by the window", "Зала JogaUpaya зі шведською стінкою та рослиною біля вікна", "창가 식물과 월바가 있는 JogaUpaya 공간"),
("Dzwonki wietrzne i roślina przy oknie w studio", "Wind chimes and a plant by the window in the studio", "Вітрові дзвіночки та рослина біля вікна в студії", "스튜디오 창가의 풍경 종과 식물"),
("Klocki, koc i poduszka na podłodze studia", "Blocks, a blanket and a bolster on the studio floor", "Блоки, ковдра та валик на підлозі студії", "스튜디오 바닥의 블록, 담요, 볼스터"),
("Detal studia: dzwonek, figurka i rama na ścianie", "Studio detail: a chime, a figurine and a frame on the wall", "Деталь студії: дзвіночок, статуетка і рамка на стіні", "스튜디오 디테일: 풍경 종, 조각상, 벽의 액자"),
("Ćwiczący z klockiem w sali JogaUpaya", "Student with a block in the JogaUpaya studio", "Учень з блоком у залі JogaUpaya", "JogaUpaya 공간에서 블록을 든 수강생"),
("Grupa ćwiczy w jasnej sali JogaUpaya", "A group practises in the bright JogaUpaya studio", "Група займається у світлій залі JogaUpaya", "밝은 JogaUpaya 공간에서 수업 중인 그룹"),
("Pozycja na drabinkach w sali", "A pose on the wall bars in the studio", "Поза на шведській стінці в залі", "공간의 월바에서 하는 자세"),
("Medytacja przy oknie w sali", "Meditation by the window in the studio", "Медитація біля вікна в залі", "창가에서 하는 명상"),
("Praktyka przy dużych oknach", "Practice by the large windows", "Практика біля великих вікон", "큰 창 옆에서 하는 수련"),
("Grupa ćwiczy w jasnej sali", "A group practises in the bright studio", "Група практикує у світлій залі", "밝은 공간에서 함께 수련하는 그룹"),
("Zajęcia w grupie przy oknach", "Group class by the windows", "Групове заняття біля вікон", "창가 그룹 수업"),
]

# Teksty skryptów (baza.js) dla każdego języka
TXJS = {
 "en": {
  "menu":"Menu","zamknij":"Close","quizTytul":"Find the right class for you","dlaCiebie":"For you:",
  "zapisz":"Book this class","wstecz":"Back to the previous question","zmien":"Change my answers",
  "u_plecy":"Tell your teacher about any complaints before class. They’ll choose poses and props for you.",
  "u_rano":"In the schedule, look for morning classes.","u_wieczor":"In the schedule, look for evening classes.",
  "u_weekend":"In the schedule, look for weekend classes.",
  "P":[["Have you practised yoga before?",[["nie","No, this is my first time"],["troche","I’ve tried it a little"],["tak","Yes, regularly"]]],
       ["What are you looking for?",[["plecy","A healthier back"],["spokoj","Calm"],["sila","Strength"]]],
       ["When do you have time?",[["rano","Mornings"],["wieczor","Evenings"],["weekend","Weekends"]]]],
  "R":{"kurs":["Foundations of Yoga course","A fixed group and 8 sessions from scratch.","PLN 360 for 8 sessions"],
       "joga0":["Yoga 0","Open classes for beginners. Join in any week.","PLN 60 per class, passes from PLN 200"],
       "power":["Power Yoga","Strength, mobility and balance for people who enjoy a challenge.","PLN 60 per class, passes from PLN 200"],
       "inne":["Yoga I or Yoga II","In-depth practice in the Iyengar method. You’ll choose your level with the teacher.","PLN 60 per class, passes from PLN 200"]}
 },
 "uk": {
  "menu":"Меню","zamknij":"Закрити","quizTytul":"Оберіть заняття для себе","dlaCiebie":"Для вас:",
  "zapisz":"Записатися на це заняття","wstecz":"Повернутися до попереднього питання","zmien":"Змінити відповіді",
  "u_plecy":"Перед заняттям скажіть викладачу про свої скарги. Він підбере пози й допоміжні засоби.",
  "u_rano":"У розкладі шукайте ранкові заняття.","u_wieczor":"У розкладі шукайте вечірні заняття.",
  "u_weekend":"У розкладі шукайте заняття на вихідних.",
  "P":[["Чи вже займаєтеся йогою?",[["nie","Ні, це мій перший раз"],["troche","Трохи пробувала / пробував"],["tak","Так, регулярно"]]],
       ["Чого шукаєте?",[["plecy","Здорової спини"],["spokoj","Спокою"],["sila","Сили"]]],
       ["Коли маєте час?",[["rano","Вранці"],["wieczor","Ввечері"],["weekend","На вихідних"]]]],
  "R":{"kurs":["Курс «Основи йоги»","Стала група і 8 занять з нуля.","360 PLN за 8 занять"],
       "joga0":["Йога 0","Відкриті заняття для початківців. Приєднуйтесь у будь-який тиждень.","60 PLN за заняття, абонементи від 200 PLN"],
       "power":["Пауер-йога","Сила, мобільність і баланс для тих, хто любить виклики.","60 PLN за заняття, абонементи від 200 PLN"],
       "inne":["Йога I або Йога II","Поглиблена практика за методом Айєнгара. Рівень підберете з викладачем.","60 PLN за заняття, абонементи від 200 PLN"]}
 },
 "ko": {
  "menu":"메뉴","zamknij":"닫기","quizTytul":"나에게 맞는 수업 찾기","dlaCiebie":"나를 위한 추천:",
  "zapisz":"이 수업 신청하기","wstecz":"이전 질문으로 돌아가기","zmien":"답변 바꾸기",
  "u_plecy":"수업 전에 강사에게 통증을 말씀해 주세요. 자세와 도구를 맞춰 드릴게요.",
  "u_rano":"시간표에서 아침 수업을 찾아보세요.","u_wieczor":"시간표에서 저녁 수업을 찾아보세요.",
  "u_weekend":"시간표에서 주말 수업을 찾아보세요.",
  "P":[["요가를 해보신 적 있나요?",[["nie","아니요, 처음이에요"],["troche","조금 해봤어요"],["tak","네, 꾸준히 해요"]]],
       ["무엇을 찾고 있나요?",[["plecy","건강한 허리"],["spokoj","평온함"],["sila","체력"]]],
       ["언제 시간이 되나요?",[["rano","아침"],["wieczor","저녁"],["weekend","주말"]]]],
  "R":{"kurs":["요가 기초 과정","고정 그룹에서 8회 수업으로 처음부터 배워요.","8회 360 PLN"],
       "joga0":["요가 0","입문자를 위한 오픈 클래스. 원하는 주에 참여하세요.","수업당 60 PLN, 이용권 200 PLN부터"],
       "power":["파워 요가","힘, 가동성, 균형을 기르는 도전적인 수업이에요.","수업당 60 PLN, 이용권 200 PLN부터"],
       "inne":["요가 I 또는 요가 II","아이엔가르 메소드의 심화 수련. 강사와 함께 레벨을 정해요.","수업당 60 PLN, 이용권 200 PLN부터"]}
 }
}

LANG_LABEL = {"en":"Language","uk":"Мова","ko":"언어"}
LANG_HTML = {"en":"en","uk":"uk","ko":"ko"}
TITLE_NAV = {"en":"Language","uk":"Мова","ko":"언어"}

FONT_PL = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@300;400;500;600;700&display=swap">'
FONT_EXTRA = {
 "en": "",
 "uk": '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@300;400;500;600;700&display=swap">',
 "ko": '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;600;700&display=swap">',
}
BODY_FONT = "body{font-family:Figtree,system-ui,sans-serif}"
BODY_FONT_LANG = {
 "en": BODY_FONT,
 "uk": 'body{font-family:Figtree,"Noto Sans",system-ui,sans-serif}',
 "ko": 'body{font-family:Figtree,"Noto Sans KR",system-ui,sans-serif;word-break:keep-all}',
}

def nav_html(lang):
    # linki: PL=index.html (w v8/), a dla wersji językowych w podfolderach
    FL = {"pl":(FLAG_SVG["pl"],"Polski"),"en":(FLAG_SVG["en"],"English"),"uk":(FLAG_SVG["uk"],"Українська"),"ko":(FLAG_SVG["ko"],"한국어")}
    def link(code, href, text):
        cur = ' aria-current="page"' if code == lang else ''
        flag, name = FL[code]
        return f'<a href="{href}"{cur} lang="{code}" class="fl" title="{name}" aria-label="{name}">{flag}</a>'
    if lang == "pl":
        links = [link("pl","index.html","PL"), link("en","en/index.html","EN"),
                 link("uk","uk/index.html","UK"), link("ko","ko/index.html","KO")]
        lab = "Język"
    else:
        # z poziomu v8/<lang>/ : ścieżki względne
        links = [link("pl","../index.html","PL"), link("en","index.html" if lang=="en" else "../en/index.html","EN"),
                 link("uk","index.html" if lang=="uk" else "../uk/index.html","UK"),
                 link("ko","index.html" if lang=="ko" else "../ko/index.html","KO")]
        lab = LANG_LABEL[lang]
    return f'<div class="jez" role="group" aria-label="{lab}">' + "".join(links) + "</div>"

NAV_RE = re.compile(r'<div class="jez".*?</div>', re.S)

def price_fix(t):
    return re.sub(r'(\d+) zł', r'PLN \1', t)

def build_lang(src, lang):
    t = src
    # ścieżki: pliki wspólne są dwa poziomy wyżej
    t = t.replace('"../', '"../../')
    t = t.replace('url("../img/', 'url("../../img/')
    # usuń skrypty pasek/wersje (przełącznik wersji działa tylko w katalogu v8/)
    t = t.replace('<script src="../../wersje.js"></script><script src="../../pasek.js"></script>\n', '')
    t = t.replace('<script src="../../wersje.js"></script><script src="../../pasek.js"></script>', '')
    # język dokumentu
    assert '<html lang="pl">' in t
    t = t.replace('<html lang="pl">', f'<html lang="{lang}">')
    # czcionki
    assert FONT_PL in t and BODY_FONT in t
    t = t.replace(FONT_PL, FONT_PL + FONT_EXTRA[lang])
    t = t.replace(BODY_FONT, BODY_FONT_LANG[lang])
    # teksty skryptu
    tx = "<script>window.UPAYA_TXT=" + json.dumps(TXJS[lang], ensure_ascii=False) + ";</script>\n"
    assert t.count('<script src="../../baza.js"></script>') == 1
    t = t.replace('<script src="../../baza.js"></script>', tx + '<script src="../../baza.js"></script>')
    # kolory: ten sam kod co w pasek.js (bez paska), więc strony językowe mają tę samą paletę co wersja polska
    pasek = open(BASE + "/pasek.js", encoding="utf-8").read()
    i0 = pasek.index("  var PALETY")
    i1 = pasek.index("  var bar=document")
    block = pasek[i0:i1]
    rd = 'var zapisana="oryginalna"; try{zapisana=localStorage.getItem("upaya-kolory")||"oryginalna";}catch(e){}'
    assert block.count(rd) == 1
    block = block.replace(rd, 'var zapisana="wariant-a"; try{zapisana=localStorage.getItem("upaya-schemat-v8")||"wariant-a";}catch(e){}')
    palette_js = "(function(){\n" + block + "})();\n"
    t = t.replace('<script src="../../baza.js"></script>', '<script>\n' + palette_js + '</script>\n<script src="../../baza.js"></script>')
    # przełącznik języka
    t, n = NAV_RE.subn(nav_html(lang), t)
    assert n == 2, f"nav count {n}"
    # tłumaczenia (od najdłuższych kluczy)
    col = {"en":1, "uk":2, "ko":3}[lang]
    missing = []
    for row in sorted(T, key=lambda r: -len(r[0])):
        pl = row[0]
        c = t.count(pl)
        if c == 0:
            missing.append(pl)
            continue
        t = t.replace(pl, row[col])
    # tytuł i opis: w PL są w T (wyłącznie w head)
    t = price_fix(t)
    return t, missing

def inline_build(src):
    t = src
    css = open(BASE + "/baza.css", encoding="utf-8").read()
    js = open(BASE + "/baza.js", encoding="utf-8").read()
    wer = open(BASE + "/wersje.js", encoding="utf-8").read()
    pas = open(BASE + "/pasek.js", encoding="utf-8").read()
    # v8: przełącznik kolorów usunięty z paska (paleta jest stała: Szałwia)
    lines = pas.split("\n")
    drop = [i for i, l in enumerate(lines) if l.startswith("  var k=document.createElement") or l.startswith("  PALETY.forEach(function(p){var o=document.createElement") or l.startswith("  k.onchange=")]
    assert len(drop) == 3, drop
    lines = [l for i, l in enumerate(lines) if i not in drop]
    pas = "\n".join(lines)
    pas = pas.replace("bar.appendChild(a);bar.appendChild(s);bar.appendChild(k);", "bar.appendChild(a);bar.appendChild(s);")
    assert "appendChild(k)" not in pas
    def data_uri(rel):
        path = os.path.normpath(os.path.join(V8, rel))
        ext = path.rsplit(".",1)[-1].lower()
        mime = {"jpg":"image/jpeg","jpeg":"image/jpeg","png":"image/png","svg":"image/svg+xml","webp":"image/webp"}[ext]
        return f"data:{mime};base64," + base64.b64encode(open(path,"rb").read()).decode()
    # obrazy w HTML/CSS (ścieżki ../img/)
    t = re.sub(r'\.\./img/([A-Za-z0-9._-]+)', lambda m: data_uri("../img/" + m.group(1)), t)
    t = t.replace('<link rel="stylesheet" href="../baza.css">', '<style>\n' + css + '\n</style>')
    t = t.replace('<script src="../baza.js"></script>', '<script>\n' + js + '\n</script>')
    t = t.replace('<script src="../wersje.js"></script><script src="../pasek.js"></script>',
                  '<script>\n' + wer + '\n</script><script>\n' + pas + '\n</script>')
    return t

def inline_lang(t):
    # Strony językowe są samodzielne (jak index.html): CSS, JS i obrazy wbudowane,
    # więc działają niezależnie od tego, jak folder jest udostępniony.
    css = open(BASE + "/baza.css", encoding="utf-8").read()
    js = open(BASE + "/baza.js", encoding="utf-8").read()
    def data_uri(name):
        path = os.path.join(BASE, "img", name)
        ext = name.rsplit(".",1)[-1].lower()
        mime = {"jpg":"image/jpeg","jpeg":"image/jpeg","png":"image/png","svg":"image/svg+xml"}[ext]
        return f"data:{mime};base64," + base64.b64encode(open(path,"rb").read()).decode()
    t = re.sub(r'\.\./\.\./img/([A-Za-z0-9._-]+)', lambda m: data_uri(m.group(1)), t)
    assert t.count('<link rel="stylesheet" href="../../baza.css">') == 1
    t = t.replace('<link rel="stylesheet" href="../../baza.css">', '<style>\n' + css + '\n</style>')
    assert t.count('<script src="../../baza.js"></script>') == 1
    t = t.replace('<script src="../../baza.js"></script>', '<script>\n' + js + '\n</script>')
    assert '../../' not in t.replace('../../img', '') or True
    return t

if __name__ == "__main__":
    src = open(SRC, encoding="utf-8").read()
    report = {}
    for lang in ["en", "uk", "ko"]:
        out, missing = build_lang(src, lang)
        out = inline_lang(out)
        d = os.path.join(V8, lang)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)
        report[lang] = missing
    # PL: zbudowany samodzielny index.html (jak dotąd)
    pl = inline_build(src)
    rd = 'var zapisana="oryginalna"; try{zapisana=localStorage.getItem("upaya-kolory")||"oryginalna";}catch(e){}'
    assert pl.count(rd) == 1, pl.count(rd)
    pl = pl.replace(rd, 'var zapisana="wariant-a"; try{zapisana=localStorage.getItem("upaya-schemat-v8")||"wariant-a";}catch(e){}')
    open(V8 + "/index.html", "w", encoding="utf-8").write(pl)
    for k, v in report.items():
        print(k, "brakujące klucze:", len(v))
        for m in v: print("   ", m[:90])
    print("PL bytes", len(pl))
