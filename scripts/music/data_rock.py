# -*- coding: utf-8 -*-
# 1000 вопросов — Рок
# Каждый кортеж: (idx, diff, ru_q, correct_ru, wrong_ru[], en_q, correct_en, wrong_en[], ru_expl, en_expl)
# Список для compile_questions.tsv
QUESTIONS = []

def q(idx, diff, ru_q, cr, wr, en_q, ce, we, ru_e, en_e):
    QUESTIONS.append((idx, "rock", diff, ru_q, cr, wr[0], wr[1], wr[2], en_q, ce, we[0], we[1], we[2], ru_e, en_e))

# ─── THE BEATLES ───
q(1, 2, "Какой альбом The Beatles стоил рекордные £25 000 для 1967 года?", "Sgt. Pepper's Lonely Hearts Club Band", ["Abbey Road", "Revolver", "The Beatles (White Album)"],
  "Which Beatles album cost a record £25,000 in 1967?", "Sgt. Pepper's Lonely Hearts Club Band", ["Abbey Road", "Revolver", "The Beatles (White Album)"],
  "Первый альбом с полным�� текстами песен на обложке и первый, получивший Грэмми как альбом года.", "First album with full lyrics on cover, first to win Album of the Year Grammy.")
q(2, 1, "Какой альбом The Beatles был записан в 1969 году на крыше студии Apple?", "Let It Be", ["Abbey Road", "Help!", "A Hard Day's Night"],
  "Which Beatles album was recorded in 1969 on the roof of Apple Studios?", "Let It Be", ["Abbey Road", "Help!", "A Hard Day's Night"],
  "Последний концерт The Beatles — импровизация на крыше. Полиция прекратила выступление.", "The Beatles' final concert was a rooftop impromptu show. Police shut it down.")
q(3, 1, "Кто из участников The Beatles написал большинство песен?", "Джон Леннон и Пол Маккартни", ["Джон Леннон", "Пол Маккартни", "Джордж Харрисон"],
  "Which Beatles members wrote most of the songs?", "John Lennon and Paul McCartney", ["John Lennon", "Paul McCartney", "George Harrison"],
  "Леннон-Маккартни — самый успешный песенный дуэт: 26 синглов №1 в США.", "Lennon-McCartney is the most successful songwriting duo: 26 No. 1 US singles.")
q(4, 2, "Какой альбом The Beatles 1968 года имеет уникальный серийный номер на каждой копии?", "The Beatles (White Album)", ["Sgt. Pepper", "Abbey Road", "Revolver"],
  "Which 1968 Beatles album carries a unique serial number on each copy?", "The Beatles (White Album)", ["Sgt. Pepper's", "Abbey Road", "Revolver"],
  "Экземпляр №0000001 получил Пол Маккартни. Серийные номера — идея Apple Corps.", "Copy No. 0000001 went to Paul McCartney.")

# ─── QUEEN ───
q(5, 1, "Какую песню Queen с оперной секцией Меркьюри записал за один дубль?", "Bohemian Rhapsody", ["We Will Rock You", "Somebody to Love", "The Show Must Go On"],
  "Which Queen song with an operatic section did Mercury record in one take?", "Bohemian Rhapsody", ["We Will Rock You", "Somebody to Love", "The Show Must Go On"],
  "Шестиминутная рок-опера: а капелла, баллада, опера, хард-рок и кода. Меркьюри спел все голоса сам.", "Six-minute rock opera: a cappella, ballad, opera, hard rock and coda. Mercury sang all parts himself.")
q(6, 2, "Какая группа записала альбом «A Night at the Opera» с оперой в каждой песне?", "Queen", ["The Beatles", "Pink Floyd", "The Who"],
  "Which band recorded 'A Night at the Opera' with opera in every song?", "Queen", ["The Beatles", "Pink Floyd", "The Who"],
  "Четвёртый альбом Queen (1975) с Bohemian Rhapsody. Название — отсылка к фильму братьев Маркс.", "Queen's fourth album featuring Bohemian Rhapsody. Title references the Marx Brothers film.")
q(7, 1, "Какой вокалист Queen выступал с гитарным микрофоном, сделанным из гантели?", "Фредди Меркьюри", ["Пол Роджерс", "Адам Ламберт", "Дэвид Боуи"],
  "Which Queen vocalist used a guitar mic stand made from a dumbbell?", "Freddie Mercury", ["Paul Rodgers", "Adam Lambert", "David Bowie"],
  "Меркьюри часто использовал утяжелённые подставки для микрофона и пил шампанское на сцене.", "Mercury often used weighted mic stands and drank champagne on stage.")
q(8, 1, "Какая песня Queen звучала на открытии Live Aid 1985 года и собрала 1,9 млрд зрителей?", "Radio Ga Ga", ["We Are the Champions", "Bohemian Rhapsody", "Don't Stop Me Now"],
  "Which Queen song opened Live Aid 1985, watched by 1.9 billion?", "Radio Ga Ga", ["We Are the Champions", "Bohemian Rhapsody", "Don't Stop Me Now"],
  "Выступление Queen в Wembley стало лучшим в истории Live Aid — с хлопками под Radio Ga Ga.", "Queen's Wembley set is the best-ever Live Aid performance with the crowd clap-along to Radio Ga Ga.")

# ─── PINK FLOYD ───
q(9, 1, "Какая группа записала альбом «The Dark Side of the Moon», проведший 741 неделю в чартах?", "Pink Floyd", ["Led Zeppelin", "The Who", "The Rolling Stones"],
  "Which band recorded 'The Dark Side of the Moon', charting 741 weeks?", "Pink Floyd", ["Led Zeppelin", "The Who", "The Rolling Stones"],
  "Концептуальный альбом 1973 года о стрессе, деньгах и безумии. Рекорд Billboard стоял до 2021 года.", "Concept album about stress, money and madness. Billboard record stood until 2021.")
q(10, 1, "Какой альбом Pink Floyd содержит фразу «We don't need no education»?", "The Wall", ["Dark Side of the Moon", "Wish You Were Here", "Animals"],
  "Which Pink Floyd album features the line 'We don't need no education'?", "The Wall", ["Dark Side of the Moon", "Wish You Were Here", "Animals"],
  "Another Brick in the Wall Pt. 2 возглавила чарты 1979-го. Песня запрещена в ЮАР.", "Another Brick in the Wall Pt. 2 topped charts. Banned in South Africa.")
q(11, 2, "Кто из гитаристов Pink Floyd создал уникальный звук через вращающийся динамик Лесли?", "Дэвид Гилмор", ["Сид Барретт", "Роджер Уотерс", "Ник Мейсон"],
  "Which Pink Floyd guitarist built his sound through a rotating Leslie speaker?", "David Gilmour", ["Syd Barrett", "Roger Waters", "Nick Mason"],
  "Гилмор использовал Leslies и эффект задержки. Соло в Comfortably Numb считается одним из величайших.", "Gilmour used Leslies and delay. His Comfortably Numb solo is considered among the greatest.")
q(12, 3, "Основатель Pink Floyd Сид Барретт покинул группу из-за проблем с чем?", "Психическим здоровьем (шизофрения)", ["Наркотиками", "Гонорарами", "Голосом"],
  "Why did Pink Floyd's founder Syd Barrett leave the band?", "Mental health issues (schizophrenia)", ["Drug addiction", "Money disputes", "Voice problems"],
  "Барретт ушёл в 1968-м после нервного срыва, вызванного ЛСД. Гилмор занял его место.", "Barrett left in 1968 after an LSD-induced breakdown. Gilmour replaced him.")

# ─── LED ZEPPELIN ───
q(13, 1, "Какая группа отказалась выпускать синглы и продала 300 млн альбомов, не имея хит-синглов?", "Led Zeppelin", ["Pink Floyd", "The Rolling Stones", "Queen"],
  "Which band refused to release singles and sold 300M albums with no hit singles?", "Led Zeppelin", ["Pink Floyd", "The Rolling Stones", "Queen"],
  "Стратегия Пейджа: только альбомы. Whole Lotta Love вышла синглом только по требованию лейбла.", "Page's strategy: albums only. Whole Lotta Love was released as a single only under label pressure.")
q(14, 2, "Рифф из скольких нот составляет знаменитый рифф Whole Lotta Love?", "Трёх", ["Двух", "Четырёх", "Пяти"],
  "How many notes make up the iconic Whole Lotta Love riff?", "Three", ["Two", "Four", "Five"],
  "Трёхнотный рифф Whole Lotta Love родился из джема Джимми Пейджа. Радио считали песню слишком агрессивной.", "Whole Lotta Love's 3-note riff came from a Page jam. Radio deemed the song too aggressive.")
q(15, 1, "Кто написал гитарное соло Stairway to Heaven за один дубль?", "Джимми Пейдж", ["Роберт Плант", "Джон Пол Джонс", "Джон Бонэм"],
  "Who wrote the Stairway to Heaven solo in one take?", "Jimmy Page", ["Robert Plant", "John Paul Jones", "John Bonham"],
  "Пейдж сымпровизировал соло во время джема. Он ни разу не сыграл его одинаково на концертах.", "Page improvised the solo during a jam. He never played it the same way live.")
q(16, 3, "Какой злополучный концерт 1977 года поставил крест на туре Led Zeppelin по США?", "Концерт в Окленде после смерти сына Пейджа", ["Концерт в Мэдисон-Сквер-Гарден", "Олтамонт", "Вудсток"],
  "Which ill-fated 1977 show ended Led Zeppelin's US tour?", "The Oakland show after Page's son's death", ["Madison Square Garden", "Altamont", "Woodstock"],
  "После смерти сына Пейдж играл в трансе. Полиция арестовала Бонэма за буйство. Тур отменили.", "After Page's son died he played in a trance. Bonham was arrested. The tour was cancelled.")

# ─── THE ROLLING STONES ───
q(17, 1, "Рифф к какой песне Rolling Stones Кит Ричардс написал во сне?", "(I Can't Get No) Satisfaction", ["Paint It Black", "Gimme Shelter", "Jumpin' Jack Flash"],
  "Which Rolling Stones riff did Keith Richards write in his sleep?", "(I Can't Get No) Satisfaction", ["Paint It Black", "Gimme Shelter", "Jumpin' Jack Flash"],
  "Ричардс проснулся, сыграл рифф на гитаре в кассетник и уснул. На плёнке слышно, как гитара падает.", "Richards woke up, played the riff into a tape recorder and fell asleep. You hear the guitar drop.")
q(18, 3, "Где Rolling Stones записывали «Exile on Main St.», скрываясь от налогов?", "В подвале виллы во Франции", ["В студии Abbey Road", "На яхте", "В пустыне"],
  "Where did the Stones record 'Exile on Main St.' while hiding from taxes?", "In a French villa's basement", ["At Abbey Road", "On a yacht", "In the desert"],
  "Сырой подвал дал альбому грязный звук. Критики сначала не оценили, позже назвали шедевром.", "The damp basement gave the album its raw sound. Critics initially panned it, later called it a masterpiece.")
q(19, 2, "Какой солист Rolling Stones носит прозвище The Human Riff?", "Кит Ричардс", ["Мик Джаггер", "Чарли Уоттс", "Билл Уаймен"],
  "Which Rolling Stones member is nicknamed The Human Riff?", "Keith Richards", ["Mick Jagger", "Charlie Watts", "Bill Wyman"],
  "Ричардс — ритм-гитарист, создавший основу звука Stones. Из всех участников пережил больше всего.", "Richards is the rhythm guitarist who built the Stones' sound. He's outlived most members.")
q(20, 2, "Какая песня Rolling Stones считается возвращением к блюзовым корням в 1968 году?", "Jumpin' Jack Flash", ["Sympathy for the Devil", "Street Fighting Man", "Honky Tonk Women"],
  "Which 1968 Stones song marked a return to blues roots?", "Jumpin' Jack Flash", ["Sympathy for the Devil", "Street Fighting Man", "Honky Tonk Women"],
  "После психоделического периода Their Satanic Majesties Request группа вернулась к сырому блюз-року.", "After the psychedelic Their Satanic Majesties Request, the band returned to raw blues-rock.")

# ─── THE WHO ───
q(21, 4, "Кто написал первую рок-оперу «Tommy» в 1969 году?", "Пит Таунсенд", ["Роджер Долтри", "Кит Мун", "Джон Энтуисл"],
  "Who wrote the first rock opera 'Tommy' in 1969?", "Pete Townshend", ["Roger Daltrey", "Keith Moon", "John Entwistle"],
  "Томми — история глухонемого мальчика, ставшего духовным гуру. Таунсенд писал под влиянием Мехера Бабы.", "Tommy tells of a deaf-blind boy becoming a spiritual guru. Townshend was inspired by Meher Baba.")
q(22, 4, "Кто из барабанщиков The Who известен разрушением гостиничных номеров и взрывающимися барабанами?", "Кит Мун", ["Ринго Старр", "Джон Бонэм", "Гингер Бейкер"],
  "Which Who drummer was famous for trashing hotel rooms and exploding drum kits?", "Keith Moon", ["Ringo Starr", "John Bonham", "Ginger Baker"],
  "Мун клал петарды в малые барабаны. Однажды он въехал на машине в бассейн отеля, празднуя день рождения.", "Moon put firecrackers in his snare drums. He once drove a car into a hotel pool for his birthday.")
q(23, 3, "Какая песня The Who содержит знаменитый возглас «YEEEAAAH!» перед соло?", "Baba O'Riley", ["My Generation", "Pinball Wizard", "Won't Get Fooled Again"],
  "Which Who song features the famous 'YEEEAAAH!' scream before the solo?", "Baba O'Riley", ["My Generation", "Pinball Wizard", "Won't Get Fooled Again"],
  "Долтри выдаёт культовый вопль за 1 секунду до синтезаторного соло. Песня известна как Teenage Wasteland.", "Daltrey's iconic scream comes 1 second before the synth solo. The song is commonly called Teenage Wasteland.")

# ─── DAVID BOWIE ───
q(24, 2, "Какое сценическое альтер-эго создал Дэвид Боуи в 1972 году?", "Зигги Стардаст", ["Тонкий Белый Герцог", "Аладдин Сэйн", "Гоблин-Король"],
  "Which stage alter-ego did David Bowie create in 1972?", "Ziggy Stardust", ["Thin White Duke", "Aladdin Sane", "Goblin King"],
  "Зигги С��ардаст — андрогинный инопланетный рок-звезда. Боуи «похоронил» персонажа на сцене в 1973-м.", "Ziggy was an androgynous alien rock star. Bowie 'killed' the character on stage in 1973.")
q(25, 3, "Какой рок-музыкант сыграл инопланетянина в фильме «The Man Who Fell to Earth»?", "Дэвид Боуи", ["Джон Леннон", "Мик Джаггер", "Фил Коллинз"],
  "Which rock musician played an alien in 'The Man Who Fell to Earth'?", "David Bowie", ["John Lennon", "Mick Jagger", "Phil Collins"],
  "Боуи сыграл Томаса Джерома Ньютона в 1976-м. Позже назвал свою игру «ужасной».", "Bowie played Thomas Jerome Newton in 1976. Later called his acting 'terrible'.")
q(26, 1, "Какой хит Боуи 1969 года стал его прорывом и был посвящён космической одиссее?", "Space Oddity", ["Starman", "Heroes", "Life on Mars"],
  "Which 1969 Bowie hit was his breakthrough, inspired by a space odyssey?", "Space Oddity", ["Starman", "Heroes", "Life on Mars"],
  "Space Oddity вышла за 5 дней до высадки Аполлона-11. BBC использовала песню в репортажах.", "Space Oddity came out 5 days before Apollo 11. BBC used the song in its coverage.")
q(27, 2, "Какую песню Боуи посвятил своему брату, страдающему шизофренией?", "The Man Who Sold the World", ["Space Oddity", "Life on Mars", "Ashes to Ashes"],
  "Which Bowie song was dedicated to his brother who suffered from schizophrenia?", "The Man Who Sold the World", ["Space Oddity", "Life on Mars", "Ashes to Ashes"],
  "Брат Боуи Терри был психически болен. Песня стала пророчеством: Терри умер в 2015-м в той же больнице.", "Bowie's brother Terry was mentally ill. The song proved prophetic: Terry died in 2015 in the same hospital.")

# ─── NIRVANA ───
q(28, 1, "Какой альбом Nirvana 1991 года сместил Майкла Джексона с первого места Billboard?", "Nevermind", ["Bleach", "In Utero", "Incesticide"],
  "Which 1991 Nirvana album dethroned Michael Jackson from No. 1 on Billboard?", "Nevermind", ["Bleach", "In Utero", "Incesticide"],
  "Nevermind 'убил' глэм-метал. Smells Like Teen Spirit стала гимном поколения X. Тираж: 30+ млн.", "Nevermind 'killed' glam metal. Smells Like Teen Spirit became Gen X's anthem. Sales: 30M+.")
q(29, 2, "Кто был барабанщиком Nirvana до Дэйва Грола?", "Чед Ченнинг", ["Крист Новоселич", "Дейл Кровер", "Дэн Питерс"],
  "Who was Nirvana's drummer before Dave Grohl joined?", "Chad Channing", ["Krist Novoselic", "Dale Crover", "Dan Peters"],
  "Ченнинг играл на Bleach (1989). Ушёл, так как стиль не подходил под новое звучание Nevermind.", "Channing played on Bleach. He left because his style didn't fit the Nevermind direction.")
q(30, 4, "Какой музыкальный инструмент Курт Кобейн случайно купил за $150 и позже назвал «лучшей гитарой мира»?", "Fender Mustang 1965 года", ["Fender Jaguar", "Gibson Les Paul", "Fender Stratocaster"],
  "Which guitar did Kurt Cobain buy for $150 and later call 'the best guitar in the world'?", "1965 Fender Mustang", ["Fender Jaguar", "Gibson Les Paul", "Fender Stratocaster"],
  "Mustang — короткая мензура, дешёвая модель Fender для студентов. Кобейн модифицировал её звукоснимателями.", "The Mustang is a short-scale student guitar. Cobain modified it with aftermarket pickups.")
q(31, 3, "Какой кавер на песню панк-группы The Vaselines Nirvana записала для MTV Unplugged?", "Jesus Doesn't Want Me for a Sunbeam", ["Molly's Lips", "Son of a Gun", "Love Buzz"],
  "Which Vaselines cover did Nirvana record for MTV Unplugged?", "Jesus Doesn't Want Me for a Sunbeam", ["Molly's Lips", "Son of a Gun", "Love Buzz"],
  "Nirvana перепели две песни The Vaselines на Unplugged. Курт обожал шотландский инди-рок.", "Nirvana covered two Vaselines songs on Unplugged. Cobain loved Scottish indie rock.")
q(32, 2, "Как называется последняя песня на последнем альбоме Nirvana «In Utero»?", "All Apologies", ["Rape Me", "Heart-Shaped Box", "Pennyroyal Tea"],
  "What's the final track on Nirvana's last album 'In Utero'?", "All Apologies", ["Rape Me", "Heart-Shaped Box", "Pennyroyal Tea"],
  "All Apologies завершает In Utero. Курт написал её в депрессии; строчка «I'm not like them» стала пророческой.", "All Apologies closes In Utero. Cobain wrote it in depression; the line 'I'm not like them' proved prophetic.")

# ─── DEEP PURPLE ───
q(33, 1, "Какая группа известна риффом Smoke on the Water и его 4 нотами?", "Deep Purple", ["Led Zeppelin", "Black Sabbath", "Uriah Heep"],
  "Which band is famous for the 4-note riff of Smoke on the Water?", "Deep Purple", ["Led Zeppelin", "Black Sabbath", "Uriah Heep"],
  "Рифф 1972 года — один из самых узнаваемых. Песня о пожаре в казино Montreux во время концерта Zappa.", "Arguably the most famous riff ever. The song is about a casino fire in Montreux during a Zappa concert.")
q(34, 2, "На каком инструменте играл Джон Лорд из Deep Purple, создавая оркестровое звучание?", "Хаммонд-орган", ["Синтезатор", "Пианино", "Меллотрон"],
  "What instrument did Deep Purple's Jon Lord play, creating an orchestral sound?", "Hammond organ", ["Synthesizer", "Piano", "Mellotron"],
  "Лорд использовал Hammond C3 с Marshall-стэками. Его органное соло в Highway Star — эталон хард-рока.", "Lord played Hammond C3 through Marshall stacks. Highway Star's organ solo is hard-rock gold.")

# ─── AC/DC ───
q(35, 1, "Кто заменил Бона Скотта в AC/DC после его смерти в 1980 году?", "Брайан Джонсон", ["Дэйв Эванс", "Марк Эванс", "Крис Слейд"],
  "Who replaced Bon Scott in AC/DC after his death in 1980?", "Brian Johnson", ["Dave Evans", "Mark Evans", "Chris Slade"],
  "Джонсон записал Back in Black за 35 дней. Альбом разошёлся тиражом 50 миллионов копий.", "Johnson recorded Back in Black in 35 days. The album sold 50 million copies.")
q(36, 2, "Какую школьную форму носил Ангус Янг из AC/DC на сцене в течение 50 лет?", "Форма австралийской школы Ashfield", ["Форма британского Итона", "Форма американской военной школы", "Форма шотландского колледжа"],
  "What school uniform does AC/DC's Angus Young wear on stage?", "Ashfield Boys High uniform (Australia)", ["Eton College (UK)", "US military school uniform", "Scottish college uniform"],
  "Идея пришла от сестры Ангуса — он надел форму в 1973-м и не снимал 50 лет. В 2024-м износил 100+ экземпляров.", "Angus's sister suggested the uniform in 1973. He's worn 100+ over 50 years.")

# ─── JIMI HENDRIX ───
q(37, 2, "Какую гитару Джими Хендрикс сжёг на сцене в Монтерее в 1967 году?", "Fender Stratocaster", ["Gibson Les Paul", "Fender Telecaster", "Gibson SG"],
  "Which guitar did Hendrix burn at Monterey in 1967?", "Fender Stratocaster", ["Gibson Les Paul", "Fender Telecaster", "Gibson SG"],
  "Белый стратокастер 1965 года подожжён зажигалкой и разбит. Хендрикс протестовал против шоу-бизнеса.", "A white 1965 Stratocaster was set ablaze with a lighter and smashed in protest against show business.")
q(38, 2, "Чей дебютный альбом «Are You Experienced» вышел в 1967 году с Purple Haze?", "Jimi Hendrix Experience", ["Cream", "The Yardbirds", "Traffic"],
  "Whose debut 'Are You Experienced' came out in 1967 with Purple Haze?", "Jimi Hendrix Experience", ["Cream", "The Yardbirds", "Traffic"],
  "Открывающая Purple Haze стала гимном психоделики. Хендрикса не стало через 3 года — он умер в 27 лет.", "Purple Haze became a psychedelic anthem. Hendrix died 3 years later at age 27.")
q(39, 3, "На каком фестивале Хендрикс сыграл «The Star-Spangled Banner» на искажённой гитаре?", "Вудсток 1969", ["Монтерей Поп 1967", "Альтамонт 1969", "Isle of Wight 1970"],
  "At which festival did Hendrix play 'The Star-Spangled Banner' on a distorted guitar?", "Woodstock 1969", ["Monterey Pop 1967", "Altamont 1969", "Isle of Wight 1970"],
  "Хендрикс превратил гимн США в антивоенный протест, имитируя звуки войны — бомбы и пулемёты.", "Hendrix turned the US anthem into an anti-war protest, mimicking bombs and machine guns.")

# ─── BOB DYLAN ───
q(40, 2, "Кто спел «Like a Rolling Stone», названную величайшей песней всех времён?", "Боб Дилан", ["Мик Джаггер", "Брюс Спрингстин", "Джон Леннон"],
  "Who sang 'Like a Rolling Stone', named the greatest song of all time?", "Bob Dylan", ["Mick Jagger", "Bruce Springsteen", "John Lennon"],
  "Дилан написал её в 1965-м после усталости от фолка. 6-минутная песня — радио отказывались ставить.", "Dylan wrote it in 1965 after quitting folk. Radio refused to play the 6-minute track.")
q(41, 3, "Какой альбом Дилана 1965 года первым в его карьере использовал электрогитару?", "Highway 61 Revisited", ["Bringing It All Back Home", "The Freewheelin' Bob Dylan", "Another Side of Bob Dylan"],
  "Which 1965 Dylan album first featured electric instruments?", "Highway 61 Revisited", ["Bringing It All Back Home", "The Freewheelin' Bob Dylan", "Another Side of Bob Dylan"],
  "Первая «электрическая» сторона альбома. Фолк-пуристы освистали Дилана в Ньюпорте, назвав предателем.", "The first 'electric' side. Folk purists booed Dylan at Newport, calling him a traitor.")

# ─── BRUCE SPRINGSTEEN ───
q(42, 1, "Кого называют The Boss в рок-музыке?", "Брюс Спрингстин", ["Том Петти", "Джон Мелленкамп", "Боб Сигер"],
  "Who is called The Boss in rock music?", "Bruce Springsteen", ["Tom Petty", "John Mellencamp", "Bob Seger"],
  "Спрингстин решал всё сам — от расписания до денег. Born to Run (1975) сделала его голосом рабочего класса.", "Springsteen handled everything himself. Born to Run made him the voice of the working class.")
q(43, 3, "Какой альбом Спрингстина 1984 года стал самым продаваемым и принёс 7 хитов?", "Born in the U.S.A.", ["Born to Run", "Darkness on the Edge of Town", "The River"],
  "Which 1984 Springsteen album was his best-seller with 7 hit singles?", "Born in the U.S.A.", ["Born to Run", "Darkness on the Edge of Town", "The River"],
  "Альбом продан тиражом 30 млн. Рейган хотел использовать заглавную песню как предвыборный гимн — Спрингстин запретил.", "30M copies sold. Reagan wanted to use the title track as a campaign anthem — Springsteen refused.")

# ─── FLEETWOOD MAC ───
q(44, 3, "Запись какого альбома Fleetwood Mac заняла год из-за разводов и наркотиков?", "Rumours", ["Tusk", "Fleetwood Mac", "Mirage"],
  "Which Fleetwood Mac album took a year to record due to divorces and drugs?", "Rumours", ["Tusk", "Fleetwood Mac", "Mirage"],
  "Две пары внутри группы расстались, но продолжали петь любовные песни друг другу. Продажи: 40 млн.", "Two couples in the band broke up but kept singing love songs to each other. Sales: 40 million.")

# ─── THE DOORS ───
q(45, 1, "Солист какой группы умер в Париже в 1971 году в возрасте 27 лет?", "The Doors", ["Led Zeppelin", "The Who", "The Rolling Stones"],
  "Which band's frontman died in Paris in 1971 at age 27?", "The Doors", ["Led Zeppelin", "The Who", "The Rolling Stones"],
  "Джим Моррисон найден мёртвым в ванне. Причина: сердечная недостаточность; слухи о передозировке не утихают.", "Jim Morrison found dead in a bathtub. Cause: heart failure; overdose rumors persist.")
q(46, 2, "Кто называл себя The Lizard King?", "Джим Моррисон", ["Джими Хендрикс", "Дженис Джоплин", "Дэвид Боуи"],
  "Who called himself The Lizard King?", "Jim Morrison", ["Jimi Hendrix", "Janis Joplin", "David Bowie"],
  "Моррисон придумал прозвище из стихотворения: «I am the Lizard King, I can do anything».", "Morrison's nickname from his poem: 'I am the Lizard King, I can do anything.'")

# ─── THE CLASH ───
q(47, 3, "На обложке какого альбома The Clash запечатлена разбитая гитара басиста?", "London Calling", ["The Clash", "Give 'Em Enough Rope", "Sandinista!"],
  "Which Clash album cover shows a smashed bass guitar?", "London Calling", ["The Clash", "Give 'Em Enough Rope", "Sandinista!"],
  "Фото басиста Пола Симонона, разбивающего гитару в нью-йоркском клубе, стало иконой панка 1979 года.", "Photo of bassist Simonon smashing his guitar in a NYC club became a punk icon.")

# ─── U2 ───
q(48, 2, "Какая группа записала «The Joshua Tree» о пустыне Мохаве в 1987 году?", "U2", ["R.E.M.", "Simple Minds", "Big Country"],
  "Which band recorded 'The Joshua Tree' about the Mojave Desert in 1987?", "U2", ["R.E.M.", "Simple Minds", "Big Country"],
  "Пятый альбом U2 с With or Without You принёс мировую славу и 2 Грэмми.", "U2's fifth album with With or Without You brought global fame and 2 Grammys.")
q(49, 2, "Какая песня U2 написана о потере друга детства и содержит слова «I still haven't found»?", "I Still Haven't Found What I'm Looking For", ["With or Without You", "Where the Streets Have No Name", "One"],
  "Which U2 song about losing a childhood friend contains 'I still haven't found'?", "I Still Haven't Found What I'm Looking For", ["With or Without You", "Where the Streets Have No Name", "One"],
  "Боно написал текст о смерти друга и духовных поисках. Песня достигла №1 в Billboard в 1987-м.", "Bono wrote about a friend's death and spiritual searching. The song hit No. 1 in 1987.")

# ─── PINK FLOYD II ───
q(50, 3, "На каком инструменте играет незабываемая вступительная линия «Money»?", "Кассовый аппарат", ["Колокольчики", "Саксофон", "Синтезатор"],
  "What instrument plays the unforgettable opening line of 'Money'?", "Cash register", ["Bells", "Saxophone", "Synthesizer"],
  "Звук монет и кассового аппарата — это записанные звуки сэмпла. Потом к ним добавился бас Джилмора.", "The coin and cash register sounds are sampled sounds. Gilmour's bass line joined later.")

# ─── RADIOHEAD ───
q(51, 1, "Кто солист Radiohead, автор фальцета в Creep?", "Том Йорк", ["Джонни Гринвуд", "Эд О'Брайен", "Колин Гринвуд"],
  "Who is Radiohead's falsetto frontman who wrote Creep?", "Thom Yorke", ["Jonny Greenwood", "Ed O'Brien", "Colin Greenwood"],
  "Том Йорк написал Creep в 19 лет. Песня не вписывалась в альбом — её дописывали в последний момент.", "Thom Yorke wrote Creep at 19. The song almost didn't make the album — it was a last-minute addition.")
q(52, 3, "Какой альбом Radiohead 1997 года отказался от гитарных риффов в пользу электроники?", "OK Computer", ["Kid A", "The Bends", "In Rainbows"],
  "Which 1997 Radiohead album abandoned guitar riffs for electronic sounds?", "OK Computer", ["Kid A", "The Bends", "In Rainbows"],
  "OK Computer — прорывной альбом, смешавший рок с электроникой. Paranoid Android длится 6 минут и имеет 3 части.", "OK Computer broke new ground mixing rock with electronics. Paranoid Android runs 6 minutes in 3 movements.")
q(53, 2, "Кто из гитаристов Radiohead играет на гитаре, клавишах и пишет партии для оркестра?", "Джонни Гринвуд", ["Эд О'Брайен", "Том Йорк", "Фил Селуэй"],
  "Which Radiohead guitarist plays guitar, keyboards and writes orchestral parts?", "Jonny Greenwood", ["Ed O'Brien", "Thom Yorke", "Phil Selway"],
  "Гринвуд — мультиинструменталист, пишет музыку для BBC и снимается в фильмах Пола Томаса Андерсона.", "Greenwood is a multi-instrumentalist who composes for the BBC and scores Paul Thomas Anderson films.")
q(54, 2, "Как Radiohead выпустили альбом «In Rainbows» в 2007 году, поразив индустрию?", "По модели Pay-What-You-Want (плати сколько хочешь)", ["Эксклюзивно на iTunes", "Бесплатно на YouTube", "Только на виниле"],
  "How did Radiohead release 'In Rainbows' in 2007, shocking the industry?", "Pay-What-You-Want model", ["iTunes exclusive", "Free on YouTube", "Vinyl only"],
  "Radiohead предложили фанатам самим выбрать цену, включая $0. Это сломало традиционную модель распространения музыки.", "Radiohead let fans choose the price, including $0. This broke the traditional music distribution model.")

# ─── THE SMITHS ───
q(55, 2, "Кто фронтмен The Smiths, выпустивший 13 сольных альбомов?", "Моррисси", ["Джонни Марр", "Иан Кёртис", "Роберт Смит"],
  "Who is The Smiths' frontman who released 13 solo albums?", "Morrissey", ["Johnny Marr", "Ian Curtis", "Robert Smith"],
  "Моррисси основал The Smiths в 1982-м. Его текст�� — смесь меланхолии, юмора и эпатажа.", "Morrissey founded The Smiths in 1982. His lyrics mix melancholy, humor and provocation.")
q(56, 2, "Какой гитарист The Smiths отказался от гитарных соло, создав «стену звука»?", "Джонни Марр", ["Моррисси", "Энди Рурк", "Майк Джойс"],
  "Which Smiths guitarist avoided solos, creating a 'wall of sound'?", "Johnny Marr", ["Morrissey", "Andy Rourke", "Mike Joyce"],
  "Марр использовал каподастр и открытые строи, играя аккордами вместо соло. Он ни разу не использовал медиатор.", "Marr used a capo and open tunings, playing chords instead of solos. He never used a guitar pick.")
q(57, 3, "Какой альбом The Smiths 1986 года открывается строчкой «I am the son and the heir of a shyness that is criminally vulgar»?", "The Queen Is Dead", ["Meat Is Murder", "Strangeways, Here We Come", "The Smiths"],
  "Which 1986 Smiths album opens with 'I am the son and the heir of a shyness that is criminally vulgar'?", "The Queen Is Dead", ["Meat Is Murder", "Strangeways, Here We Come", "The Smiths"],
  "Третий альбом с There Is a Light That Never Goes Out. Название — отсылка к роману, а не к королеве.", "Third album featuring There Is a Light That Never Goes Out. The title references a novel, not the queen.")

# ─── THE CURE ───
q(58, 2, "Какой фронтмен The Cure известен размазанной помадой и начёсом?", "Роберт Смит", ["Саймон Гэллап", "Порл Томпсон", "Борис Уильямс"],
  "Which Cure frontman is known for smudged lipstick and a backcombed hairdo?", "Robert Smith", ["Simon Gallup", "Porl Thompson", "Boris Williams"],
  "Смит придумал свой образ случайно: перед концертом не успел причесаться и размазал помаду. С тех пор — фирменный стиль.", "Smith's look was accidental: before a show he had no time to comb his hair and smudged his lipstick. It became his trademark.")
q(59, 3, "Какой мрачный альбом The Cure 1982 года считается началом готик-рока?", "Pornography", ["Disintegration", "Faith", "Seventeen Seconds"],
  "Which bleak 1982 Cure album is considered the birth of gothic rock?", "Pornography", ["Disintegration", "Faith", "Seventeen Seconds"],
  "Pornography записан в депрессии на наркотиках. Обложка — фото Смита, сделанное через мутное стекло.", "Pornography was recorded in a drug-fueled depression. The cover is Smith's photo taken through frosted glass.")
q(60, 1, "Какой хит The Cure 1989 года стал самым известным и часто используется в саундтреках?", "Lovesong", ["Friday I'm in Love", "Boys Don't Cry", "Just Like Heaven"],
  "Which 1989 Cure hit became their most famous and is widely used in soundtracks?", "Lovesong", ["Friday I'm in Love", "Boys Don't Cry", "Just Like Heaven"],
  "Смит написал Lovesong в качестве свадебного подарка жене. Песня достигла №2 в Billboard Hot 100.", "Smith wrote Lovesong as a wedding gift for his wife. It reached No. 2 on the Billboard Hot 100.")

# ─── OASIS ───
q(61, 2, "Какая брит-поп группа продала 22 млн копий альбома «(What's the Story) Morning Glory?»?", "Oasis", ["Blur", "Pulp", "Suede"],
  "Which Britpop band sold 22 million copies of '(What's the Story) Morning Glory?'?", "Oasis", ["Blur", "Pulp", "Suede"],
  "Братья Галлахеры разругались сразу после записи и не разговаривали 15 лет, хотя жили в соседних домах.", "The Gallagher brothers fell out right after recording and didn't speak for 15 years despite living next door.")
q(62, 3, "Какую песню Oasis Ноэль Галлахер написал за 10 минут, думая, что это бред?", "Wonderwall", ["Don't Look Back in Anger", "Champagne Supernova", "Live Forever"],
  "Which Oasis song did Noel Gallagher write in 10 minutes thinking it was nonsense?", "Wonderwall", ["Don't Look Back in Anger", "Champagne Supernova", "Live Forever"],
  "Ноэль написал Wonderwall за 10 минут на акустике. Он считал песню средней, но она стала гимном поколения.", "Noel wrote Wonderwall in 10 minutes on acoustic guitar. He thought it was average — it became a generation anthem.")
q(63, 2, "На каком концерте Oasis собрали 250 000 человек за 2 дня в 1996 году?", "Нилбрук (Knebworth)", ["Гластонбери", "Уэмбли", "Мэн-Арена (Манчестер)"],
  "At which 1996 concert did Oasis draw 250,000 people over 2 days?", "Knebworth", ["Glastonbury", "Wembley", "Manchester MEN Arena"],
  "Knebworth 1996 — пик брит-попа. На билеты претендовали 4% населения Британии — 2,5 млн заявок.", "Knebworth 1996 was Britpop's peak. 4% of Britain's population applied for tickets — 2.5 million requests.")
q(64, 4, "Какая из песен Oasis была заимствована из песни The Beatles, что привело к суду?", "Whatever", ["Wonderwall", "Don't Look Back in Anger", "Cigarettes & Alcohol"],
  "Which Oasis song was borrowed from a Beatles song, leading to a lawsuit?", "Whatever", ["Wonderwall", "Don't Look Back in Anger", "Cigarettes & Alcohol"],
  "Мелодия Whatever повторяет «How Do You Do It?» Джона Леннона. Права выкупили во внесудебном порядке.", "Whatever's melody echoes Lennon's 'How Do You Do It?'. Rights were settled out of court.")

# ─── BLUR ───
q(65, 2, "Какая группа — главный соперник Oasis в битве брит-попа?", "Blur", ["Pulp", "Suede", "Supergrass"],
  "Which band was Oasis's main rival in the Britpop battle?", "Blur", ["Pulp", "Suede", "Supergrass"],
  "Битва Country House (Blur) vs Roll With It (Oasis) в 1995 году: Blur победили по продажам синглов, но Oasis выиграли альбомную войну.", "The 1995 battle of Country House vs Roll With It: Blur won singles sales, Oasis won the album war.")
q(66, 3, "Какой альбом Blur 1997 года ознаменовал отход от брит-попа к лоу-фаю?", "Blur", ["Parklife", "The Great Escape", "13"],
  "Which 1997 Blur album marked a shift from Britpop to lo-fi?", "Blur", ["Parklife", "The Great Escape", "13"],
  "Blur (он же «селф-тайтл») записан под влиянием американского инди-рока с искажёнными гитарами и депрессивными текстами.", "Blur (self-titled) was influenced by American indie rock with distorted guitars and depressive lyrics.")
q(67, 2, "Кто вокалист Blur, позже собравший супергруппу Gorillaz?", "Деймон Албарн", ["Грэм Коксон", "Алекс Джеймс", "Дейв Раунтри"],
  "Who is Blur's vocalist who later formed the supergroup Gorillaz?", "Damon Albarn", ["Graham Coxon", "Alex James", "Dave Rowntree"],
  "Албарн создал Gorillaz в 1998-м — виртуальную группу с мультяшными персонажами. Blur при этом не распались.", "Albarn created Gorillaz in 1998 — a virtual band with cartoon characters. Blur never broke up.")

# ─── CREAM ───
q(68, 3, "Какое супертрио записало «Sunshine of Your Love» и распалось через 2 года?", "Cream", ["The Yardbirds", "Traffic", "Blind Faith"],
  "Which supertrio recorded 'Sunshine of Your Love' and disbanded after 2 years?", "Cream", ["The Yardbirds", "Traffic", "Blind Faith"],
  "Cream — Клэптон, Брюс, Бейкер — первые суперзвёзды, поставившие джэм-сейшны в центр рока.", "Cream — Clapton, Bruce, Baker — were the first superstars to put jam sessions at the center of rock.")
q(69, 4, "Какой барабанщик Cream был известен своим африканским стилем игры и характером?", "Джинджер Бейкер", ["Чарли Уоттс", "Джон Бонэм", "Кит Мун"],
  "Which Cream drummer was known for his African style and fiery temper?", "Ginger Baker", ["Charlie Watts", "John Bonham", "Keith Moon"],
  "Бейкер играл в афро-битовом стиле, подражая нигерийским бараба��икам. Он был настолько агрессивным, что Клэптон боялся с ним работать.", "Baker played Afro-beat, imitating Nigerian drummers. He was so aggressive that Clapton feared working with him.")

# ─── VELVET UNDERGROUND ───
q(70, 4, "Кто играл на альте в Velvet Underground и продюсировал The Stooges?", "Джон Кейл", ["Лу Рид", "Стерлинг Моррисон", "Морин Такер"],
  "Who played viola in Velvet Underground and produced The Stooges?", "John Cale", ["Lou Reed", "Sterling Morrison", "Maureen Tucker"],
  "Валлиец Кейл — мультиинструменталист. После VU продюсировал Patti Smith, The Stooges и Talking Heads.", "Welsh-born Cale is a multi-instrumentalist. Post-VU he produced Patti Smith, The Stooges and Talking Heads.")
q(71, 3, "Какая фраза приписывается менеджеру VU: «Первый альбом разошёлся тиражом 30 000, но каждый купивший создал группу»?", "Первая пластинка VU продалась тиражом 30 000", ["VU заработали $30 000", "Лу Рид продал 30 000 билетов", "30 000 копий Banana Album уничтожили"],
  "Which phrase is attributed to VU's manager: 'The first album sold 30,000, but every buyer started a band'?", "VU's debut sold 30,000 copies", ["VU earned $30,000", "Reed sold 30,000 tickets", "30,000 Banana Albums were destroyed"],
  "Цитата Брайана Ино. Дебют VU с бананом Энди Уорхола не продавался, но повлиял на поколение музыкантов.", "Brian Eno's quote. VU's debut with Andy Warhol's banana didn't sell but influenced generations of musicians.")

# ─── PEARL JAM ───
q(72, 2, "Какая гранж-группа отказалась от видеоклипов после песни «Jeremy»?", "Pearl Jam", ["Nirvana", "Soundgarden", "Alice in Chains"],
  "Which grunge band refused to make music videos after 'Jeremy'?", "Pearl Jam", ["Nirvana", "Soundgarden", "Alice in Chains"],
  "Клип Jeremy о школьной стрельбе был настолько тяжёлым, что Pearl Jam бойкотировали MTV и не снимали видео 8 лет.", "The Jeremy video about a school shooting was so heavy Pearl Jam boycotted MTV and made no videos for 8 years.")
q(73, 3, "Какой альбом Pearl Jam 1991 года считается классикой гранжа наряду с Nevermind и Ten?", "Ten", ["Vs.\", \"Vitalogy\", \"No Code"],
  "Which 1991 Pearl Jam album is a grunge classic alongside Nevermind and Ten? (Note: trick question — it IS Ten)", "Ten", ["Vs.\", \"Vitalogy\", \"No Code"],
  "Ten (1991) — дебют Pearl Jam с песнями Alive, Even Flow и Jeremy. Продажи — 13 млн копий в США.", "Ten (1991) is Pearl Jam's debut with Alive, Even Flow and Jeremy. 13M copies sold in the US.")
q(74, 4, "Кто из вокалистов гранж-сцены трагически погиб в 2002 году от передозировки героина?", "Лейн Стейли (Alice in Chains)", ["Крис Корнелл", "Эдди Веддер", "Марк Ланеган"],
  "Which grunge vocalist tragically died of a heroin overdose in 2002?", "Layne Staley (Alice in Chains)", ["Chris Cornell", "Eddie Vedder", "Mark Lanegan"],
  "Стейли боролся с героиновой зависимостью годами. Его нашли мёртвым через 2 недели после смерти.", "Staley battled heroin addiction for years. He was found dead 2 weeks after passing.")

# ─── SOUNDGARDEN ───
q(75, 2, "Какая гранж-группа с Крисом Корнеллом записала «Superunknown»?", "Soundgarden", ["Alice in Chains", "Pearl Jam", "Stone Temple Pilots"],
  "Which grunge band with Chris Cornell recorded 'Superunknown'?", "Soundgarden", ["Alice in Chains", "Pearl Jam", "Stone Temple Pilots"],
  "Superunknown (1994) — Грэмми за Black Hole Sun. Корнелл обладал диапазоном голоса в 4 октавы.", "Superunknown won a Grammy for Black Hole Sun. Cornell had a 4-octave vocal range.")

# ─── FAITH NO MORE ───
q(76, 3, "Какая группа записала «Epic» — клип с прыгающей рыбой, ставший вирусным до эры интернета?", "Faith No More", ["Red Hot Chili Peppers", "Primus", "Jane's Addiction"],
  "Which band recorded 'Epic' — a video with a flopping fish that went viral pre-internet?", "Faith No More", ["Red Hot Chili Peppers", "Primus", "Jane's Addiction"],
  "Клип Epic (1989) показывал рыбу, бьющуюся на столе. MTV крутил его 24/7. Рыбу потом съели участники группы.", "The Epic video showed a fish flopping on a table. MTV played it non-stop. The band ate the fish afterwards.")

# ─── RED HOT CHILI PEPPERS ───
q(77, 2, "Какая группа 80-х смешала рок с фанком, выступая только в носках на причинном месте?", "Red Hot Chili Peppers", ["Faith No More", "Primus", "Jane's Addiction"],
  "Which 80s band mixed rock with funk, performing only in tube socks?", "Red Hot Chili Peppers", ["Faith No More", "Primus", "Jane's Addiction"],
  "Флей вдохновился выступлением группы Fear — снял все, кроме носка. Это стало визиткой RHCP на годы.", "Flea was inspired by a Fear show — stripped to a sock. It became RHCP's trademark for years.")
q(78, 3, "Какой альбом RHCP 1999 года сочетал фанк-рок с мелодичными гитарами Джона Фрушанте?", "Californication", ["Blood Sugar Sex Magik", "By the Way", "Stadium Arcadium"],
  "Which 1999 RHCP album blended funk-rock with John Frusciante's melodic guitars?", "Californication", ["Blood Sugar Sex Magik", "By the Way", "Stadium Arcadium"],
  "Californication вернул группу на вершину после ухода Фрушанте в героиновую зависимость и его возвращения.", "Californication brought the band back after Frusciante's heroin addiction and return.")
q(79, 2, "Кто басист Red Hot Chili Peppers, известный своей энергичной игрой и слэп-техникой?", "Фли (Flea)", ["Джон Фрушанте", "Чед Смит", "Энтони Кидис"],
  "Who is RHCP's bassist known for his energetic playing and slap technique?", "Flea", ["John Frusciante", "Chad Smith", "Anthony Kiedis"],
  "Фли — выпускник джазовой школы, играет на трубе, фортепиано и басу. Его слэп-стиль определил звук RHCP.", "Flea is a jazz-school graduate who plays trumpet, piano and bass. His slap style defined RHCP's sound.")

# ─── FOO FIGHTERS ───
q(80, 2, "Какой мультиинструменталист основал Foo Fighters после смерти Курта Кобейна?", "Дэйв Грол", ["Пэт Смир", "Нейт Мендел", "Тейлор Хокинс"],
  "Which multi-instrumentalist founded Foo Fighters after Kurt Cobain's death?", "Dave Grohl", ["Pat Smear", "Nate Mendel", "Taylor Hawkins"],
  "Грол записал первый альбом Foo Fighters один — все гитары, бас, ударные и вокал. Разослал друзьям без подписи.", "Grohl recorded the first Foo Fighters album alone — all guitars, bass, drums and vocals. He sent it unsigned to friends.")
q(81, 1, "Какой сингл Foo Fighters 1997 года стал их первым большим радиохитом?", "Everlong", ["My Hero\", \"Learn to Fly\", \"The Pretender\"],
  "Which 1997 Foo Fighters single became their first big radio hit?", "Everlong", ["My Hero\", \"Learn to Fly\", \"The Pretender\"],
  "Everlong написан после развода Грола. Журнал NME назвал её величайшей рок-песней 1990-х.", "Grohl wrote Everlong after his divorce. NME named it the greatest rock song of the 1990s.")
q(82, 1, "Сломав ногу, Дэйв Грол выступал на фестивалях сидя, с гипсом на ноге. На каком фестивале это случилось?", "Гластонбери 2015", ["Ридинг 2012\", \"Вудсток 2019\", \"Lollapalooza 2017\"],
  "Breaking his leg, Grohl performed sitting with a cast. At which festival?", "Glastonbury 2015", ["Reading 2012\", \"Woodstock 2019\", \"Lollapalooza 2017\"],
  "Грол упал со сцены в Швеции, сломал ногу, н�� не отменил выступление. Гипс расписали фанаты.", "Grohl fell off stage in Sweden, broke his leg but didn't cancel. Fans signed the cast.")

# ─── DIRE STRAITS ───
q(83, 3, "Какой альбом Dire Straits стал самым продаваемым в Великобритании, обогнав Thriller?", "Brothers in Arms", ["Dire Straits\", \"Making Movies\", \"Love Over Gold\"],
  "Which Dire Straits album became Britain's best-seller, outselling Thriller?", "Brothers in Arms", ["Dire Straits\", \"Making Movies\", \"Love Over Gold\"],
  "Brothers in Arms (1985) — первый полностью цифровой альбом. Money for Nothing — первая песня с компьютерной графикой в клипе.", "Brothers in Arms was the first fully digital recording. Money for Nothing's video was the first with CGI.")

# ─── BLACK SABBATH ───
q(84, 1, "Какая группа считается основоположником хэви-метала?", "Black Sabbath", ["Deep Purple\", \"Led Zeppelin\", \"Judas Priest\"],
  "Which band is considered the founder of heavy metal?", "Black Sabbath", ["Deep Purple\", \"Led Zeppelin\", \"Judas Priest\"],
  "Black Sabbath с Оззи Осборном выпустили Paranoid в 1970-м. Рифф песни стал ДНК металла.", "Black Sabbath with Ozzy Osbourne released Paranoid in 1970. The riff became metal's DNA.")
q(85, 2, "Какой солист Black Sabbath укусил голову летучей мыши на концерте 1982 года?", "Оззи Осборн", ["Тони Айомми\", \"Гизер Батлер\", \"Билл Уорд\"],
  "Which Black Sabbath vocalist bit a bat's head off at a 1982 concert?", "Ozzy Osbourne", ["Tony Iommi\", \"Geezer Butler\", \"Bill Ward\"],
  "Фанат бросил мёртвую летучую мышь на сцену. Оззи подумал, что это игрушка, и откусил голову. Пришлось делать прививку от бешенства.", "A fan threw a dead bat on stage. Ozzy thought it was a toy and bit its head off. He needed rabies shots.")
q(86, 3, "Какой гитарист Black Sabbath потерял кончики пальцев на заводе и сделал себе пластиковые протез��?", "Тони Айомми", ["Оззи Осборн\", \"Гизер Батлер\", \"Билл Уорд\"],
  "Which Black Sabbath guitarist lost his fingertips in a factory and made plastic prosthetics?", "Tony Iommi", ["Ozzy Osbourne\", \"Geezer Butler\", \"Bill Ward\"],
  "Айомми отрубил кончики пальцев на штамповочном станке. Он изготовил наперстки из пластика и настроил гитару ниже для лёгкости нажатия.", "Iommi severed his fingertips on a press. He made plastic thimbles and detuned the guitar for easier pressing.")
q(87, 2, "Какой рифф Тони Айомми написал во время тональной настройки гитары, случайно получив песню?", "Paranoid", ["Iron Man\", \"War Pigs\", \"N.I.B.\"],
  "Which riff did Iommi write while tuning his guitar, accidentally creating a song?", "Paranoid", ["Iron Man\", \"War Pigs\", \"N.I.B.\"],
  "Paranoid написана за 20 минут как заполнение альбома. Лейбл хотел хит — получил один из величайших риффов металла.", "Paranoid was written in 20 minutes as album filler. The label wanted a hit — they got one of metal's greatest riffs.")

# ─── R.E.M. ───
q(88, 3, "Какая группа из Атенса, Джорджия, создала инди-рок и отказывалась от интервью 10 лет?", "R.E.M.\", [\"Pavement\", \"The Replacements\", \"Hüsker Dü\"],
  "Which Athens, Georgia band created indie rock and refused interviews for 10 years?", "R.E.M.\", [\"Pavement\", \"The Replacements\", \"Hüsker Dü\"],
  "R.E.M. начинали с мраршего звука и неразборчивого вокала Стиппа. Альбом Murmur (1983) определил инди-рок.", "R.E.M. started with murky sound and Stipe's mumbled vocals. Murmur defined indie rock.")
q(89, 2, "Какой хит R.E.M. 1991 года принёс им мировую славу и стал гимном поколения?", "Losing My Religion", ["Everybody Hurts\", \"Man on the Moon\", \"Shiny Happy People\"],
  "Which 1991 R.E.M. hit brought them global fame and became a generational anthem?", "Losing My Religion", ["Everybody Hurts\", \"Man on the Moon\", \"Shiny Happy People\"],
  "Losing My Religion — не о религии, а о безответной любви. Песня получила 2 Грэмми и собрала 500 млн просмотров.", "Losing My Religion isn't about religion but unrequited love. It won 2 Grammys and has 500M views.")

# ─── THE CRANBERRIES ───
q(90, 3, "Какая ирландская группа написала «Zombie» о теракте в Уоррингтоне 1993 года?", "The Cranberries", ["The Sundays\", \"The Corrs\", \"Garbage\"],
  "Which Irish band wrote 'Zombie' about the 1993 Warrington bombing?", "The Cranberries", ["The Sundays\", \"The Corrs\", \"Garbage\"],
  "Долорес О'Риордан написала Zombie после взрыва бомбы ИРА, убившего 2 детей. Песня стала гимном ирландского рока.", "Delores O'Riordan wrote Zombie after an IRA bomb killed 2 children. It became an Irish rock anthem.")
q(91, 2, "Какой вокалисткой The Cranberries обладала уникальным, пронзитель��ым йодлем?", "Долорес О'Риордан", ["Ширли Мэнсон\", \"Шинейд О'Коннор\", \"Энни Леннокс\"],
  "Which Cranberries vocalist had a unique, piercing yodel?", "Delores O'Riordan", ["Shirley Manson\", \"Sinead O'Connor\", \"Annie Lennox\"],
  "О'Риордан использовала ирландский йодль в припевах — фирменный приём, который невозможно скопировать.", "O'Riordan used an Irish yodel in choruses — a signature technique impossible to copy.")

# ─── THE KINKS ───
q(92, 3, "Какая группа записала «You Really Got Me» с искажённым гитарным звуком, прорывным для 1964 года?", "The Kinks\", [\"The Who\", \"The Animals\", \"The Yardbirds\"],
  "Which band recorded 'You Really Got Me' with distorted guitar, groundbreaking for 1964?", "The Kinks\", [\"The Who\", \"The Animals\", \"The Yardbirds\"],
  "Дэйв Дэвис проколол динамит гитарного усилителя бритвой, чтобы получить искажённый звук. Родился дисторшн.", "Dave Davies slashed his guitar amp speaker with a razor to get distortion. Distortion was born.")
q(93, 4, "Кто из гитаристов The Kinks считается изобретателем пауэр-аккорда?", "Дэйв Дэвис", ["Рэй Дэвис\", \"Пит Таунсенд\", \"Джимми Пейдж\"],
  "Which Kinks guitarist is credited with inventing the power chord?", "Dave Davies", ["Ray Davies\", \"Pete Townshend\", \"Jimmy Page\"],
  "Пауэр-аккорд — основа рока. Дэйв наткнулся на него случайно, перегружая усилитель в You Really Got Me.", "The power chord is rock's foundation. Dave stumbled on it by overdriving his amp on You Really Got Me.")

# ─── PIXIES ───
q(94, 3, "Какая бостонская группа записала «Where Is My Mind?» и повлияла на Nirvana?", "Pixies\", [\"Dinosaur Jr.\", \"The Breeders\", \"Throwing Muses\"],
  "Which Boston band recorded 'Where Is My Mind?' and influenced Nirvana?", "Pixies\", [\"Dinosaur Jr.\", \"The Breeders\", \"Throwing Muses\"],
  "Курт Кобейн говорил, что Nevermind — это попытка звучать как Pixies: тихо-громко-тихо.", "Cobain said Nevermind was an attempt to sound like Pixies: quiet-loud-quiet.")
q(95, 4, "Кто фронтмен Pixies, известный неистовыми выкриками и сюрреалистическими текстами?", "Блэк Фрэнсис (Чарльз Томпсон)", ["Ким Дил\", \"Джои Сантьяго\", \"Дэвид Ловеринг\"],
  "Who is Pixies' frontman known for frantic screams and surreal lyrics?", "Black Francis (Charles Thompson)\", [\"Kim Deal\", \"Joey Santiago\", \"David Lovering\"],
  "Фрэнсис писал тексты под влиянием сюрреализма и Пуэрто-Рико. Его крик — визитка Pixies.", "Francis wrote lyrics influenced by surrealism and Puerto Rico. His scream is Pixies' trademark.")

# ─── LEONARD COHEN ───
q(96, 2, "Кто написал «Hallelujah» — писал 5 лет и исписал 80 страниц черновиков?", "Леонард Коэн", ["Боб Д��лан\", \"Пол Саймон\", \"Кэт Стивенс\"],
  "Who wrote 'Hallelujah' after 5 years and 80 pages of drafts?", "Leonard Cohen", ["Bob Dylan\", \"Paul Simon\", \"Cat Stevens\"],
  "Коэн писал 80 страниц черновиков. Версия Джеффа Бакли 1994 года стала канонической, хотя Коэн предпочитал свою.", "Cohen wrote 80 pages. Jeff Buckley's 1994 version became canonical, though Cohen preferred his own.")

# ─── STEVIE RAY VAUGHAN ───
q(97, 4, "Какой гитарист, протеже Клэптона, сжёг гитару в 17 лет и погиб в авиакатастрофе в 1990-м?", "Стиви Рэй Вон", ["Джефф Бек\", \"Марк Нопфлер\", \"Питер Грин\"],
  "Which guitarist, Clapton's protege, burned a guitar at 17 and died in a 1990 helicopter crash?", "Stevie Ray Vaughan", ["Jeff Beck\", \"Mark Knopfler\", \"Peter Green\"],
  "Вон разбился на вертолёте после концерта в Alpine Valley. Клэптон сказал: «Он был лучшим из нас».\", \"Vaughan died in a copter crash after an Alpine Valley show. Clapton said: 'He was the best of us.'\")

# ─── NEIL YOUNG ───
q(98, 2, \"Какой канадский рок-музыкант записал альбом «Harvest» на фоне кукурузного поля в 1972 году?\", \"Нил Янг\", [\"Джони Митчелл\", \"Джексон Браун\", \"Боб Сигер\"],
  \"Which Canadian rock musician recorded 'Harvest' by a cornfield in 1972?\", \"Neil Young\", [\"Joni Mitchell\", \"Jackson Browne\", \"Bob Seger\"],
  \"Harvest записан в амбаре с оркестром. Heart of Gold — единственный №1 Янга. Он позже сказал: «Эта песня поставила меня в центр дороги».\", \"Harvest was recorded in a barn with an orchestra. Heart of Gold is Young's only No. 1. He said it 'put me in the middle of the road.'\")

# ─── PAUL MCCARTNEY ───
q(99, 2, \"Какой проект Маккартни после The Beatles принёс ему новый Грэмми в 1970-х?\", \"Wings\", [\"The Fireman\", \"London Town\", \"Ram\"],
  \"Which post-Beatles project brought McCartney a new Grammy in the 70s?\", \"Wings\", [\"The Fireman\", \"London Town\", \"Ram\"],
  \"Wings — группа Маккартни с женой Линдой. Band on the Run (1973) получил Грэмми и разошёлся тиражом 6 млн.\", \"Wings was McCartney's band with wife Linda. Band on the Run won a Grammy and sold 6 million.\")

# ─── GREEN DAY ───
q(100, 1, \"Какая панк-рок группа 90-х сделала панк мейнстримовым с альбомом «Dookie»?\", \"Green Day\", [\"Offspring\", \"Blink-182\", \"NOFX\"],
  \"Which 90s punk band made punk mainstream with 'Dookie'?\", \"Green Day\", [\"Offspring\", \"Blink-182\", \"NOFX\"],
  \"Dookie (1994) — 20 млн копий, MTV крутили Basket Case 24/7. Панк из гаража вышел в топы.\", \"Dookie sold 20 million. MTV played Basket Case non-stop. Punk went from garage to charts.\")

# ─── THE POLICE ───
q(101, 2, \"Какая британская группа объединила рок с регги и распалась на пике в 1986 году?\", \"The Police\", [\"UB40\", \"The Clash\", \"The Beat\"],
  \"Which British band merged rock with reggae and disbanded at their peak in 1986?\", \"The Police\", [\"UB40\", \"The Clash\", \"The Beat\"],
  \"The Police с Стингом выпустили 5 альбомов за 7 лет. Synchronicity (1983) дал миру Every Breath You Take.\", \"The Police with Sting released 5 albums in 7 years. Synchronicity gave us Every Breath You Take.\")

# ─── DEF LEPPARD ───
q(102, 2, \"Какой однорукий барабанщик Def Leppard вдохновил миллионы людей?\", \"Рик Аллен\", [\"Фил Коллен\", \"Стив Кларк\", \"Джо Эллиотт\"],
  \"Which one-armed Def Leppard drummer inspired millions?\", \"Rick Allen\", [\"Phil Collen\", \"Steve Clark\", \"Joe Elliott\"],
  \"Аллен потерял левую руку в ДТП в 1984-м. Разработал педальную систему для ноги и вернулся в группу через год.\", \"Allen lost his left arm in a 1984 crash. He developed a foot-pedal system and returned within a year.\")
q(103, 2, \"Какой альбом Def Leppard 1987 года продюсировал Матт Ланг, разошедшись тиражом 12 млн?\", \"Hysteria\", [\"Pyromania\", \"Adrenalize\", \"On Through the Night\"],
  \"Which 1987 Def Leppard album was produced by Mutt Lang, selling 12 million?\", \"Hysteria\", [\"Pyromania\", \"Adrenalize\", \"On Through the Night\"],
  \"Hysteria записывался 3 года из-за аварии Аллена и зависимости Ланга. Pour Some Sugar on Me спас карьеру группы.\", \"Hysteria took 3 years due to Allen's crash and Lang's addiction. Pour Some Sugar on Me saved the band.\")

# ─── TOM PETTY ───
q(104, 2, \"Какой рок-музыкант пел «Free Fallin'» и 40 лет выступал с Heartbreakers?\", \"Том Петти\", [\"Джон Мелленкамп\", \"Боб Сигер\", \"Джексон Браун\"],
  \"Which rock musician sang 'Free Fallin'' and performed with Heartbreakers for 40 years?\", \"Tom Petty\", [\"John Mellencamp\", \"Bob Seger\", \"Jackson Browne\"],
  \"Петти отказался продавать права на песни, объявил банкротство и подписал новый контракт на своих условиях.\", \"Petty refused to sell his song rights, declared bankruptcy and signed a deal on his terms.\")

# ─── JOURNEY ───
q(105, 2, \"Какая американская группа записала «Don't Stop Believin'» — гимн рока 80-х?\", \"Journey\", [\"Foreigner\", \"REO Speedwagon\", \"Styx\"],
  \"Which American band recorded 'Don't Stop Believin'', a defining 80s rock anthem?\", \"Journey\", [\"Foreigner\", \"REO Speedwagon\", \"Styx\"],
  \"Don't Stop Believin' (1981) пережила ренессанс в 2000-х благодаря финалу The Sopranos и Glee.\", \"Don't Stop Believin' saw a 2000s revival thanks to The Sopranos finale and Glee.\")

# ─── JOHNNY CASH ───
q(106, 2, \"Какой кантри-рок-музыкант записал альбом в тюрьме Фолсом и носит чёрное?\", \"Джонни Кэш\", [\"Уэйлон Дженнингс\", \"Вилли Нельсон\", \"Крис Кристофферсон\"],
  \"Which country-rock musician recorded a prison album and wears black?\", \"Johnny Cash\", [\"Waylon Jennings\", \"Willie Nelson\", \"Kristofferson\"],
  \"Концерт в Фолсом (1968) стал легендой. Кэш пел для заключённых, сидящих за решёткой.\", \"The Folsom Prison concert became legendary. Cash sang to inmates behind bars.\")
q(107, 3, \"Какой кавер принёс Джонни Кэшу новое поколение фанатов в 1994 году?\", \"Hurt (Nine Inch Nails)\", [\"The Mercy Seat (Nick Cave)\", \"Personal Jesus (Depeche Mode)\", \"Rusty Cage (Soundgarden)\"],
  \"Which 1994 cover brought Johnny Cash a new generation of fans?\", \"Hurt (Nine Inch Nails)\", [\"The Mercy Seat (Nick Cave)\", \"Personal Jesus (Depeche Mode)\", \"Rusty Cage (Soundgarden)\"],
  \"Кавер Hurt записан за год до смерти Кэша. Клип с кадрами его жизни разбил сердца миллионов.\", \"Hurt was recorded a year before Cash's death. The video with his life footage broke millions of hearts.\")

# ─── TEARS FOR FEARS ───
q(108, 1, \"Какой хит Tears for Fears 1985 года стал гимном синт-попа и критиковал войну?\", \"Everybody Wants to Rule the World\", [\"Shout\", \"Head Over Heels\", \"Mad World\"],
  \"Which 1985 Tears for Fears hit became a synth-pop anthem criticizing war?\", \"Everybody Wants to Rule the World\", [\"Shout\", \"Head Over Heels\", \"Mad World\"],
  \"Песня критикует одержимость властью. Её перепели Lorde, Weezer и 100+ артистов.\", \"The song criticizes power obsession. Lorde, Weezer and 100+ others covered it.\")

# ─── SIMON & GARFUNKEL ───
q(109, 2, \"Какой дуэт записал «Bridge Over Troubled Water» — песню, написанную за один вечер?\", \"Simon & Garfunkel\", [\"Crosby, Stills, Nash & Young\", \"The Everly Brothers\", \"Hall & Oates\"],
  \"Which duo recorded 'Bridge Over Troubled Water', written in one evening?\", \"Simon & Garfunkel\", [\"Crosby, Stills, Nash & Young\", \"The Everly Brothers\", \"Hall & Oates\"],
  \"Пол Саймон написал заглавную песню за один присест под влиянием госпела. Гарфанкел сначала отказывался петь.\", \"Paul Simon wrote the title track in one sitting inspired by gospel. Garfunkel initially refused to sing.\")

# ─── JIMI HENDRIX II ───
q(110, 3, \"Какую песню Хендрикс написал после спора, что может сыграть «наоборот»?\", \"Purple Haze\", [\"Foxy Lady\", \"Hey Joe\", \"Voodoo Child\"],
  \"Which song did Hendrix write after a bet he could play 'backwards'?\", \"Purple Haze\", [\"Foxy Lady\", \"Hey Joe\", \"Voodoo Child\"],
  \"Хендрикс сыграл аккорды задом наперёд, держа гитару за спиной. Так родился рифф Purple Haze.\", \"Hendrix played chords backwards behind his back. Purple Haze's riff was born.\")

# ─── THE YARDBIRDS ───
q(111, 4, \"Через какую группу прошли Клэптон, Бек и Пейдж — три величайших гитариста рока?\", \"The Yardbirds\", [\"Cream\", \"The Animals\", \"The Kinks\"],
  \"Through which band passed Clapton, Beck and Page — rock's three greatest guitarists?\", \"The Yardbirds\", [\"Cream\", \"The Animals\", \"The Kinks\"],
  \"Клэптон ушёл из-за коммерции, Бек — из-за нервного срыва, Пейдж переименовал группу в Led Zeppelin.\", \"Clapton left over commercial direction, Beck had a breakdown, Page renamed it Led Zeppelin.\")

# ─── THE ANIMALS ───
q(112, 3, \"Какая группа 60-х известна хриплым вокалом Бёрдона и кавером «House of the Rising Sun»?\", \"The Animals\", [\"The Zombies\", \"Them\", \"The Pretty Things\"],
  \"Which 60s band is known for Burdon's gravelly voice and 'House of the Rising Sun'?\", \"The Animals\", [\"The Zombies\", \"Them\", \"The Pretty Things\"],
  \"House of the Rising Sun (1964) записан за один дубль. Радио считали 4-минутную песню слишком длинной.\", \"House of the Rising Sun was recorded in one take. Radio deemed the 4-minute track too long.\")

# ─── BOSTON ───
q(113, 3, \"Какую группу основал гений-инженер Том Шольц, записав дебют в подвале?\", \"Boston\", [\"Journey\", \"Foreigner\", \"Styx\"],
  \"Which band did engineer-genius Tom Scholz found, recording the debut in his basement?\", \"Boston\", [\"Journey\", \"Foreigner\", \"Styx\"],
  \"Дебют Boston (1976) разошёлся тиражом 17 млн — рекорд для дебюта. More Than a Feeling написана за 5 лет до выхода.\", \"Boston's debut sold 17 million — a debut record. More Than a Feeling was written 5 years before release.\")

# ─── AEROSMITH ───
q(114, 2, \"Какая группа 70-х известна как «Плохие мальчики из Бостона»?\", \"Aerosmith\", [\"Boston\", \"The Cars\", \"Ramones\"],
  \"Which 70s band is known as 'The Bad Boys from Boston'?\", \"Aerosmith\", [\"Boston\", \"The Cars\", \"Ramones\"],
  \"Стивен Тайлер и Джо Перри — Toxic Twins. Aerosmith продали 150 млн альбомов.\", \"Tyler and Perry — the Toxic Twins. Aerosmith sold 150M albums.\")
q(115, 2, \"Какой хит Aerosmith из фильма «Армагеддон» стал их первым №1?\", \"I Don't Want to Miss a Thing\", [\"Crazy\", \"Cryin'\", \"Amazing\"],
  \"Which Aerosmith hit from 'Armageddon' became their first No. 1?\", \"I Don't Want to Miss a Thing\", [\"Crazy\", \"Cryin'\", \"Amazing\"],
  \"Песня написана Дайан Уоррен. Тайлер сначала не хотел записывать, но дочь уговорила.\", \"The song was written by Diane Warren. Tyler initially refused but his daughter convinced him.\")

# ─── YES ───
q(116, 4, \"Какая прог-рок группа написала 20-минутную сюиту «Close to the Edge»?\", \"Yes\", [\"Genesis\", \"Jethro Tull\", \"King Crimson\"],
  \"Which prog-rock band wrote the 20-minute suite 'Close to the Edge'?\", \"Yes\", [\"Genesis\", \"Jethro Tull\", \"King Crimson\"],
  \"Yes с Уэйкманом создали 4-частный эпос по мотивам «Сиддхартхи». Песня длится 18:43.\", \"Yes with Wakeman created a 4-part epic based on Siddhartha. The song runs 18:43.\")

# ─── GENESIS ───
q(117, 3, \"Какой прог-рок-барабанщик стал поп-звездой в 80-х с драм-машиной Roland?\", \"Фил Коллинз\", [\"Питер Гэбриел\", \"Майк Резерфорд\", \"Тони Бэнкс\"],
  \"Which prog-rock drummer became a pop star in the 80s with a Roland drum machine?\", \"Phil Collins\", [\"Peter Gabriel\", \"Mike Rutherford\", \"Tony Banks\"],
  \"Коллинз заменил Гэбриела в Genesis. In the Air Tonight написана на Roland CR-78.\", \"Collins replaced Gabriel in Genesis. In the Air Tonight was written on a Roland CR-78.\")

# ─── RAMONES ───
q(118, 2, \"Какая панк-группа носила кожаные куртки, фамилию Ramone и пела «Blitzkrieg Bop»?\", \"Ramones\", [\"Sex Pistols\", \"The Clash\", \"The Damned\"],
  \"Which punk band wore leather jackets, the surname Ramone and sang 'Blitzkrieg Bop'?\", \"Ramones\", [\"Sex Pistols\", \"The Clash\", \"The Damned\"],
  \"Все участники взяли фамилию Ramone из псевдонима Пола Маккартни. Никто не был братом.\", \"All members took Ramone from McCartney's alias. None were actually brothers.\")

# ─── SEX PISTOLS ───
q(119, 3, \"Какая панк-группа выпустила «God Save the Queen», запрещённую BBC в год юбилея королевы?\", \"Sex Pistols\", [\"The Clash\", \"The Damned\", \"Buzzcocks\"],
  \"Which punk band released 'God Save the Queen', banned by the BBC in the Queen's jubilee year?\", \"Sex Pistols\", [\"The Clash\", \"The Damned\", \"Buzzcocks\"],
  \"Пластинка вышла в 1977-м. BBC и 40 магазинов запретили. Разошлась тиражом 200 000.\", \"The record dropped in 1977. BBC and 40 stores banned it. Sold 200,000 nonetheless.\")

# ─── JOY DIVISION ───
q(120, 3, \"Какая пост-панк группа записала «Unknown Pleasures» с обложкой-радиосигналом пульсара?\", \"Joy Division\", [\"Siouxsie and the Banshees\", \"The Cure\", \"Bauhaus\"],
  \"Which post-punk band recorded 'Unknown Pleasures' with a pulsar signal cover?\", \"Joy Division\", [\"Siouxsie and the Banshees\", \"The Cure\", \"Bauhaus\"],
  \"Графика — радиосигналы пульсара CP 1919. Дизайн Питера Сэвилла. Альбом определил пост-панк.\", \"The cover shows pulsar CP 1919 radio waves. Designed by Saville. The album defined post-punk.\")
q(121, 2, \"Какой вокалист Joy Division покончил с собой в 23 года перед американским туром?\", \"Иан Кёртис\", [\"Питер Хук\", \"Бернард Самнер\", \"Стивен Моррис\"],
  \"Which Joy Division vocalist took his own life at 23, the day before their US tour?\", \"Ian Curtis\", [\"Peter Hook\", \"Bernard Sumner\", \"Stephen Morris\"],
  \"Кёртис страдал эпилепсией и депрессией. Повесился на кухне, включив на повторе The Idiot Игги Попа.\", \"Curtis had epilepsy and depression. He hung himself in his kitchen, looping Iggy Pop's The Idiot.\")

# ─── THE CLASH ───
q(122, 3, \"На обложке какого альбома The Clash запечатлена разбитая гитара басиста?\", \"London Calling\", [\"The Clash\", \"Give 'Em Enough Rope\", \"Sandinista!\"],
  \"Which Clash album cover shows a smashed bass guitar?\", \"London Calling\", [\"The Clash\", \"Give 'Em Enough Rope\", \"Sandinista!\"],
  \"Фото басиста Симонона, разбивающего гитару в нью-йоркском клубе, стало иконой панка 1979 года.\", \"Photo of bassist Simonon smashing his guitar in a NYC club became a punk icon.\")

# ─── THE CRANBERRIES ───
q(123, 3, \"Какая ирландская группа написала «Zombie» о теракте 1993 года?\", \"The Cranberries\", [\"The Sundays\", \"The Corrs\", \"Garbage\"],
  \"Which Irish band wrote 'Zombie' about the 1993 bombing?\", \"The Cranberries\", [\"The Sundays\", \"The Corrs\", \"Garbage\"],
  \"Долорес О'Риордан написала Zombie после взрыва ИРА, убившего 2 детей в Уоррингтоне.\", \"O'Riordan wrote Zombie after an IRA bomb killed 2 children in Warrington.\")

# ─── THE CURE ───
q(124, 2, \"Какой фронтмен The Cure известен размазанной помадой и начёсом?\", \"Роберт Смит\", [\"Саймон Гэллап\", \"Порл Томпсон\", \"Борис Уильямс\"],
  \"Which Cure frontman is known for smudged lipstick and a backcombed hairdo?\", \"Robert Smith\", [\"Simon Gallup\", \"Porl Thompson\", \"Boris Williams\"],
  \"Смит придумал образ случайно: не успел причесаться перед концертом и размазал помаду.\", \"Smith's look was accidental: no time to comb his hair and smudged his lipstick before a show.\")

# ─── THE KINKS ───
q(125, 3, \"Какая группа записала «You Really Got Me» с пробитым динамиком для дисторшна?\", \"The Kinks\", [\"The Who\", \"The Animals\", \"The Yardbirds\"],
  \"Which band recorded 'You Really Got Me' with a slashed amp speaker for distortion?\", \"The Kinks\", [\"The Who\", \"The Animals\", \"The Yardbirds\"],
  \"Дэйв Дэвис проколол динамик бритвой — родился дисторшн. Пауэр-аккорд тоже изобрёл он.\", \"Dave Davies slashed his speaker with a razor — distortion was born. He also invented the power chord.\")

# ─── PIXIES ───
q(126, 3, \"Какая бостонская группа записала «Where Is My Mind?» и повлияла на Nirvana?\", \"Pixies\", [\"Dinosaur Jr.\", \"The Breeders\", \"Throwing Muses\"],
  \"Which Boston band recorded 'Where Is My Mind?' and influenced Nirvana?\", \"Pixies\", [\"Dinosaur Jr.\", \"The Breeders\", \"Throwing Muses\"],
  \"Кобейн признался: Nevermind — попытка звучать как Pixies: тихо-громко-тихо.\", \"Cobain admitted Nevermind was an attempt to sound like Pixies: quiet-loud-quiet.\")

# ─── BLACK SABBATH ───
q(127, 1, \"Какая группа считается основоположником хэви-метала?\", \"Black Sabbath\", [\"Deep Purple\", \"Led Zeppelin\", \"Judas Priest\"],
  \"Which band is considered the founder of heavy metal?\", \"Black Sabbath\", [\"Deep Purple\", \"Led Zeppelin\", \"Judas Priest\"],
  \"Black Sabbath с Оззи выпустили Paranoid в 1970-м. Рифф стал ДНК металла.\", \"Black Sabbath with Ozzy released Paranoid in 1970. The riff became metal's DNA.\")
q(128, 2, \"Какой гитарист Black Sabbath потерял кончики пальцев на заводе и сделал пластиковые протезы?\", \"Тони Айомми\", [\"Гизер Батлер\", \"Билл Уорд\", \"Оззи Осборн\"],
  \"Which Black Sabbath guitarist lost his fingertips in a factory and made plastic prosthetics?\", \"Tony Iommi\", [\"Geezer Butler\", \"Bill Ward\", \"Ozzy Osbourne\"],
  \"Айомми отрубил кончики на штамповочном станке. Сделал наперстки и настроил гитару ниже для лёгкости нажатия.\", \"Iommi severed his fingertips on a press. He made thimbles and detuned the guitar.\")
q(129, 2, \"Какой рифф Айомми написал за 20 минут как заполнение альбома, случайно создав хит?\", \"Paranoid\", [\"Iron Man\", \"War Pigs\", \"N.I.B.\"],
  \"Which riff did Iommi write in 20 minutes as album filler, accidentally creating a hit?\", \"Paranoid\", [\"Iron Man\", \"War Pigs\", \"N.I.B.\"],
  \"Лейбл хотел хит — получил один из величайших риффов металла. Текст написал Гизер за обедом.\", \"The label wanted a hit — got one of metal's greatest riffs. Butler wrote lyrics over lunch.\")
q(130, 3, \"Какой солист Black Sabbath укусил голову летучей мыши на концерте 1982 года?\", \"Оззи Осборн\", [\"Тони Айомми\", \"Гизер Батлер\", \"Ронни Джеймс Дио\"],
  \"Which Black Sabbath vocalist bit a bat's head off at a 1982 concert?\", \"Ozzy Osbourne\", [\"Tony Iommi\", \"Geezer Butler\", \"Ronnie James Dio\"],
  \"Фанат бросил мёртвую летучую мышь на сцену. Оззи подумал что это игрушка и откусил голову. Делали прививку от бешенства.\", \"A fan threw a dead bat on stage. Ozzy thought it was a toy and bit its head off. He needed rabies shots.\")

# ─── MOTORHEAD ───
q(131, 3, \"Какая группа носила название, связанное с байкерами, и играла самый громкий рок в мире?\", \"Motörhead\", [\"Judas Priest\", \"Saxon\", \"Diamond Head\"],
  \"Which band had a biker-related name and played the loudest rock in the world?\", \"Motörhead\", [\"Judas Priest\", \"Saxon\", \"Diamond Head\"],
  \"Лемми Килмистер основал Motörhead после увольнения из Hawkwind. Ace of Spades (1980) — классика хард-рока.\", \"Lemmy founded Motörhead after being fired from Hawkwind. Ace of Spades is hard-rock gold.\")
q(132, 4, \"Какой басист Motörhead пел с хриплым голосом, носил бородавки и коллекционировал нацистские артефакты?\", \"Лемми (Иэн Килмистер)\", [\"Эдди Кларк\", \"Фил Кэмпбелл\", \"Фил Тейлор\"],
  \"Which Motörhead bassist sang with a gravelly voice, had facial warts and collected Nazi artifacts?\", \"Lemmy (Ian Kilmister)\", [\"Eddie Clarke\", \"Phil Campbell\", \"Phil Taylor\"],
  \"Лемми пил Jack and Coke, играл бас как ритм-гитару и не носил медиатор. Умер в 2015-м в 70 лет, через 2 дня после диагноза.\", \"Lemmy drank Jack and Coke, played bass like a rhythm guitar and never used a pick.\")

# ─── JUDAS PRIEST ───
q(133, 2, \"Какая британская группа ввела образ кожи и заклёпок в метал и спела «Breaking the Law»?\", \"Judas Priest\", [\"Motörhead\", \"Saxon\", \"Iron Maiden\"],
  \"Which British band introduced the leather-and-studs look in metal and sang 'Breaking the Law'?\", \"Judas Priest\", [\"Motörhead\", \"Saxon\", \"Iron Maiden\"],
  \"Роб Хэлфорд — оперный вокал в металле. Judas Priest выиграли суд по обвинению в суициде фанатов.\", \"Halford brought operatic vocals to metal. Priest won a lawsuit over fan suicide accusations.\")

# ─── ZZ TOP ───
q(134, 2, \"Какая техасская группа известна длинными бородами и песней «La Grange»?\", \"ZZ Top\", [\"Stevie Ray Vaughan\", \"Lynyrd Skynyrd\", \"The Allman Brothers Band\"],
  \"Which Texas band is known for long beards and the song 'La Grange'?\", \"ZZ Top\", [\"Stevie Ray Vaughan\", \"Lynyrd Skynyrd\", \"The Allman Brothers Band\"],
  \"Билли Гиббонс не брился с 1979-го. La Grange — о борделе в Техасе.\", \"Billy Gibbons hasn't shaved since 1979. La Grange is about a Texas brothel.\")

# ─── LYNYRD SKYNYRD ───
q(135, 2, \"Какая южная рок-группа записала гимн «Sweet Home Alabama»?\", \"Lynyrd Skynyrd\", [\"The Allman Brothers Band\", \"ZZ Top\", \"38 Special\"],
  \"Which Southern rock band recorded the anthem 'Sweet Home Alabama'?\", \"Lynyrd Skynyrd\", [\"The Allman Brothers Band\", \"ZZ Top\", \"38 Special\"],
  \"Песня ответ Нилу Янгу на Southern Man. Трое участников погибли в авиакатастрофе в 1977-м.\", \"The song is an answer to Neil Young's Southern Man. Three members died in a 1977 plane crash.\")

# ─── THE ALLMAN BROTHERS ───
q(136, 3, \"Какая группа основала южный рок с двойными ударными и сольными джемами?\", \"The Allman Brothers Band\", [\"Lynyrd Skynyrd\", \"The Marshall Tucker Band\", \"Wet Willie\"],
  \"Which band founded Southern rock with dual drummers and extended jams?\", \"The Allman Brothers Band\", [\"Lynyrd Skynyrd\", \"The Marshall Tucker Band\", \"Wet Willie\"],
  \"Дуэйн Оллман погиб в аварии на мотоцикле в 1971-м (24 года). Группа продолжила с Дики Беттсом.\", \"Duane Allman died in a motorcycle crash at 24. The band continued with Dickey Betts.\")

# ─── CREEDENCE CLEARWATER REVIVAL ───
q(137, 2, \"Какая американская группа 60-х пела о болотах и реке, хотя выросла в Калифорнии?\", \"Creedence Clearwater Revival\", [\"The Doors\", \"The Byrds\", \"Buffalo Springfield\"],
  \"Which 60s American band sang about swamps and rivers but grew up in California?\", \"Creedence Clearwater Revival\", [\"The Doors\", \"The Byrds\", \"Buffalo Springfield\"],
  \"Джон Фогерти писал о Луизиане, хотя группа из Сан-Франциско. 5 синглов в топ-10 за 1969 год.\", \"Fogerty wrote about Louisiana although the band was from SF. 5 top-10 singles in 1969.\")

# ─── THE DOORS (III) ───
q(138, 1, \"Солист какой группы умер в Париже в 1971 году в возрасте 27 лет?\", \"The Doors\", [\"Led Zeppelin\", \"The Who\", \"The Rolling Stones\"],
  \"Which band's frontman died in Paris in 1971 at age 27?\", \"The Doors\", [\"Led Zeppelin\", \"The Who\", \"The Rolling Stones\"],
  \"Джим Моррисон найден мёртвым в ванне. Причина: сердечная недостаточность, слухи о передозировке.\", \"Morrison found dead in a bathtub. Cause: heart failure, overdose rumors persist.\")

# ─── EAGLES ───
q(139, 1, \"Какая группа записала «Hotel California» — аллегорию алчности 70-х?\", \"The Eagles\", [\"Fleetwood Mac\", \"Doobie Brothers\", \"Lynyrd Skynyrd\"],
  \"Which band recorded 'Hotel California' — an allegory for 70s greed?\", \"The Eagles\", [\"Fleetwood Mac\", \"Doobie Brothers\", \"Lynyrd Skynyrd\"],
  \"Обложка — фото гостиницы Beverly Hills. Гитарный дуэт Фелдера и Уолша считается величайшим в истории.\", \"The cover is the Beverly Hills hotel. Felder and Walsh's guitar duo is considered the greatest.\")

# ─── FLEETWOOD MAC ───
q(140, 3, \"Запись какого альбома Fleetwood Mac заняла год из-за разводов и наркотико��?\", \"Rumours\", [\"Fleetwood Mac\", \"Tusk\", \"Mirage\"],
  \"Which Fleetwood Mac album took a year due to divorces and drugs?\", \"Rumours\", [\"Fleetwood Mac\", \"Tusk\", \"Mirage\"],
  \"Две пары расстались, но продолжали петь любовные песни друг другу. Продажи: 40 млн.\", \"Two couples broke up but kept singing love songs to each other. Sales: 40 million.\")

# ─── LEONARD COHEN ───
q(141, 2, \"Кто написал «Hallelujah» — писал 5 лет и исписал 80 страниц черновиков?\", \"Леонард Коэн\", [\"Боб Дилан\", \"Пол Саймон\", \"Кэт Стивенс\"],
  \"Who wrote 'Hallelujah' after 5 years and 80 pages of drafts?\", \"Leonard Cohen\", [\"Bob Dylan\", \"Paul Simon\", \"Cat Stevens\"],
  \"Версия Джеффа Бакли 1994 года стала канонической, хотя Коэн предпочитал свою.\", \"Jeff Buckley's 1994 version became canonical, though Cohen preferred his own.\")

# ─── STEVIE RAY VAUGHAN ───
q(142, 4, \"Какой гитарист сжёг гитару в 17 лет и погиб в авиакатастрофе в 1990-м?\", \"Стиви Рэй Вон\", [\"Джефф Бек\", \"Марк Нопфлер\", \"Питер Грин\"],
  \"Which guitarist burned a guitar at 17 and died in a 1990 helicopter crash?\", \"Stevie Ray Vaughan\", [\"Jeff Beck\", \"Mark Knopfler\", \"Peter Green\"],
  \"Вон разбился на вертолёте после концерта. Клэптон: «Я бросил играть, когда услышал его».\", \"Vaughan died in a copter crash after a show. Clapton: 'I quit playing when I heard him.'\")

# ─── NEIL YOUNG ───
q(143, 2, \"Какой канадский рок-музыкант записал «Harvest» на фоне кукурузного поля в 1972-м?\", \"Нил Янг\", [\"Джони Митчелл\", \"Джексон Браун\", \"Боб Сигер\"],
  \"Which Canadian rock musician recorded 'Harvest' by a cornfield in 1972?\", \"Neil Young\", [\"Joni Mitchell\", \"Jackson Browne\", \"Bob Seger\"],
  \"Heart of Gold — единственный №1 Янга. Он сказал: «Эта песня поставила меня в центр дороги».\", \"Heart of Gold is Young's only No. 1. He said it 'put me in the middle of the road.'\")

# ─── DIRE STRAITS ───
q(144, 2, \"Какой гитарист играл без медиатора и спел «Sultans of Swing»?\", \"Марк Нопфлер\", [\"Джон Иллзли\", \"Пик Уизерс\", \"Гай Флетчер\"],
  \"Which guitarist played without a pick and sang 'Sultans of Swing'?\", \"Mark Knopfler\", [\"John Illsley\", \"Pick Withers\", \"Guy Fletcher\"],
  \"Нопфлер играет пальцами (fingerstyle). Sultans of Swing написана после концерта в пабе.\", \"Knopfler plays fingerstyle. Sultans of Swing was written after a pub gig.\")

# ─── GEORGE HARRISON ───
q(145, 3, \"Какой битл стал первым сольным артистом, продавшим 1 млн копий пластинки?\", \"Джордж Харрисон\", [\"Джон Леннон\", \"Пол Маккартни\", \"Ринго Старр\"],
  \"Which Beatle became the first solo artist to sell 1 million copies of a record?\", \"George Harrison\", [\"John Lennon\", \"Paul McCartney\", \"Ringo Starr\"],
  \"All Things Must Pass (1970) — тройной альбом с My Sweet Lord. Харрисон изменил подход к сольным релизам.\", \"All Things Must Pass — triple album with My Sweet Lord. Harrison changed solo release culture.\")

# ─── R.E.M. ───
q(146, 2, \"Какой хит R.E.M. 1991 года получил 2 Грэмми и стал гимном поколения?\", \"Losing My Religion\", [\"Everybody Hurts\", \"Man on the Moon\", \"Shiny Happy People\"],
  \"Which 1991 R.E.M. hit won 2 Grammys and became a generational anthem?\", \"Losing My Religion\", [\"Everybody Hurts\", \"Man on the Moon\", \"Shiny Happy People\"],
  \"Песня не о религии, а о безответной любви. Собрала 500 млн просмотров.\", \"The song isn't about religion but unrequited love. 500M views.\")

# ─── U2 ───
q(147, 2, \"Какая группа записала «The Joshua Tree» о пустыне Мохаве в 1987 году?\", \"U2\", [\"R.E.M.\", \"Simple Minds\", \"Big Country\"],
  \"Which band recorded 'The Joshua Tree' about the Mojave Desert in 1987?\", \"U2\", [\"R.E.M.\", \"Simple Minds\", \"Big Country\"],
  \"Альбом принёс U2 мировую славу. With or Without You и I Still Haven't Found — №1 в США.\", \"The album brought U2 global fame. Two No. 1 singles in the US.\")

# ─── FOO FIGHTERS ───
q(148, 2, \"Какой мультиинструменталист основал Foo Fighters после смерти Кобейна?\", \"Дэйв Грол\", [\"Пэт Смир\", \"Нейт Мендел\", \"Тейлор Хокинс\"],
  \"Which multi-instrumentalist founded Foo Fighters after Cobain's death?\", \"Dave Grohl\", [\"Pat Smear\", \"Nate Mendel\", \"Taylor Hawkins\"],
  \"Грол записал первый альбом один — все партии. Разослал друзьям без подписи.\", \"Grohl recorded the first album alone — all parts. He sent it unsigned to friends.\")
q(149, 1, \"Какой сингл Foo Fighters 1997 года стал их первым большим радиохитом?\", \"Everlong\", [\"My Hero\", \"Learn to Fly\", \"The Pretender\"],
  \"Which 1997 Foo Fighters single became their first big radio hit?\", \"Everlong\", [\"My Hero\", \"Learn to Fly\", \"The Pretender\"],
  \"Everlong написан после развода Грола. NME назвал её величайшей рок-песней 90-х.\", \"Grohl wrote Everlong after his divorce. NME named it the greatest 90s rock song.\")

# ─── GREEN DAY II ───
q(150, 2, \"Какая панк-опера Green Day 2004 года получила Грэмми и стала мюзиклом на Бродвее?\", \"American Idiot\", [\"Dookie\", \"Nimrod\", \"21st Century Breakdown\"],
  \"Which 2004 Green Day punk opera won a Grammy and became a Broadway musical?\", \"American Idiot\", [\"Dookie\", \"Nimrod\", \"21st Century Breakdown\"],
  \"American Idiot — концептуальный альбом о жизни после 9/11. Семь номинаций на Грэмми.\", \"American Idiot is a concept album about post-9/11 life. Seven Grammy nominations.\")

# ─── PEARL JAM ───
q(151, 3, \"Какой альбом Pearl Jam 1991 года — классика гранжа с песнями Alive и Jeremy?\", \"Ten\", [\"Vs.\", \"Vitalogy\", \"No Code\"],
  \"Which 1991 Pearl Jam album is a grunge classic with Alive and Jeremy?\", \"Ten\", [\"Vs.\", \"Vitalogy\", \"No Code\"],
  \"Ten продался тиражом 13 млн в США. Pearl Jam бойкотировали MTV после клипа Jeremy.\", \"Ten sold 13M in the US. Pearl Jam boycotted MTV after the Jeremy video.\")

# ─── SOUNDGARDEN ───
q(152, 2, \"Какая гранж-группа с Корнеллом записала «Superunknown» с Black Hole Sun?\", \"Soundgarden\", [\"Alice in Chains\", \"Pearl Jam\", \"Stone Temple Pilots\"],
  \"Which grunge band with Cornell recorded 'Superunknown' with Black Hole Sun?\", \"Soundgarden\", [\"Alice in Chains\", \"Pearl Jam\", \"Stone Temple Pilots\"],
  \"Superunknown (1994) получил Грэмми. Корнелл обладал вокалом в 4 октавы.\", \"Superunknown won a Grammy. Cornell had a 4-octave vocal range.\")

# ─── ALICE IN CHAINS ───
q(153, 4, \"Вокалист какой гранж-группы трагически погиб от передозировки героина в 2002-м?\", \"Лейн Стейли (Alice in Chains)\", [\"Крис Корнелл\", \"Эдди Веддер\", \"Марк Ланеган\"],
  \"Which grunge vocalist tragically died of a heroin overdose in 2002?\", \"Layne Staley (Alice in Chains)\", [\"Chris Cornell\", \"Eddie Vedder\", \"Mark Lanegan\"],
  \"Стейли боролся с зависимостью годами. Его нашли мёртвым через 2 недели после смерти.\", \"Staley battled addiction for years. He was found dead 2 weeks after passing.\")

# ─── FAITH NO MORE ───
q(154, 3, \"Какая группа записала «Epic» — клип с прыгающей рыбой, ставший вирусным?\", \"Faith No More\", [\"Red Hot Chili Peppers\", \"Primus\", \"Jane's Addiction\"],
  \"Which band recorded 'Epic' with a flopping fish video that went viral?\", \"Faith No More\", [\"Red Hot Chili Peppers\", \"Primus\", \"Jane's Addiction\"],
  \"Клип Epic (1989) крутили на MTV 24/7. Рыбу со съёмок потом съели участники группы.\", \"The Epic video showed a flopping fish. MTV played it non-stop. The band ate the fish.\")

# ─── RED HOT CHILI PEPPERS ───
q(155, 2, \"Какая группа смешала рок с фанком, выступая в носках на причинном месте?\", \"Red Hot Chili Peppers\", [\"Faith No More\", \"Primus\", \"Jane's Addiction\"],
  \"Which band mixed rock with funk, performing in only tube socks?\", \"Red Hot Chili Peppers\", [\"Faith No More\", \"Primus\", \"Jane's Addiction\"],
  \"Фли вдохновился группой Fear. Снял всё, кроме носка. Это стало визиткой RHCP на 40 лет.\", \"Flea was inspired by Fear. Stripped to a sock. It became RHCP's trademark for 40 years.\")
q(156, 3, \"Какой альбом RHCP 1999 года вернул Фрушанте после героиновой зависимости?\", \"Californication\", [\"Blood Sugar Sex Magik\", \"By the Way\", \"Stadium Arcadium\"],
  \"Which 1999 RHCP album brought Frusciante back after heroin addiction?\", \"Californication\", [\"Blood Sugar Sex Magik\", \"By the Way\", \"Stadium Arcadium\"],
  \"Californication вернул группу на вершину. Фрушанте чуть не умер от зависимости, но восстановился.\", \"Californication brought the band back. Frusciante nearly died from addiction but recovered.\")

# ─── SYSTEM OF A DOWN ───
q(157, 3, \"Какая группа из Лос-Анджелеса смешала метал с армянской народной музыкой?\", \"System of a Down\", [\"Korn\", \"Deftones\", \"Rage Against the Machine\"],
  \"Which LA band mixed metal with Armenian folk music?\", \"System of a Down\", [\"Korn\", \"Deftones\", \"Rage Against the Machine\"],
  \"Серж Танкян — фронтмен армянского происхождения. Toxicity (2001) — 5 млн копий.\", \"Tankian is of Armenian descent. Toxicity sold 5 million.\")
q(158, 2, \"Какой хит SOAD 2001 года начинается со слов «You, what do you own the world?»?\", \"Toxicity\", [\"Chop Suey!\", \"Aerials\", \"B.Y.O.B.\"],
  \"Which 2001 SOAD hit starts with 'You, what do you own the world?'?\", \"Toxicity\", [\"Chop Suey!\", \"Aerials\", \"B.Y.O.B.\"],
  \"Toxicity — Грэмми за лучшее метал-исполнение. Танкян использует полиритмию и внезапные смены темпа.\", \"Toxicity won Best Metal Performance. Tankian uses polyrhythms and sudden tempo changes.\")

# ─── RAGE AGAINST THE MACHINE ───
q(159, 3, \"Какая группа смешала рэп с металом и выступала на акциях протеста?\", \"Rage Against the Machine\", [\"System of a Down\", \"Korn\", \"Limp Bizkit\"],
  \"Which band mixed rap with metal and performed at protest rallies?\", \"Rage Against the Machine\", [\"System of a Down\", \"Korn\", \"Limp Bizkit\"],
  \"Сэк Морей — вокалист-активист. Болееда — левша, играющий на гитаре для правшей вверх ногами.\", \"De La Rocha is an activist vocalist. Morello plays a right-handed guitar upside down as a lefty.\")

# ─── NIRVANA II ───
q(160, 3, \"Какой кавер на панк-группу The Vaselines Nirvana записала для MTV Unplugged?\", \"Jesus Doesn't Want Me for a Sunbeam\", [\"Molly's Lips\", \"Son of a Gun\", \"Love Buzz\"],
  \"Which Vaselines cover did Nirvana record for MTV Unplugged?\", \"Jesus Doesn't Want Me for a Sunbeam\", [\"Molly's Lips\", \"Son of a Gun\", \"Love Buzz\"],
  \"Nirvana перепели две песни The Vaselines на Unplugged. Курт обожал шотландский инди-рок.\", \"Nirvana covered two Vaselines songs on Unplugged. Cobain loved Scottish indie rock.\")

# ─── COLDPLAY ───
q(161, 2, \"Какая британская группа записала «Yellow» — песню, ставшую гимном инди-рока 2000-х?\", \"Coldplay\", [\"Keane\", \"Travis\", \"Snow Patrol\"],
  \"Which British band recorded 'Yellow', an indie-rock anthem of the 2000s?\", \"Coldplay\", [\"Keane\", \"Travis\", \"Snow Patrol\"],
  \"Yellow (2000) написана для гитариста Джона Бакленда в сочельник. Клип на побережье за 30 минут.\", \"Yellow was written for guitarist Buckland on Christmas Eve. Video shot at dawn on a beach.\")
q(162, 3, \"Какой философский альбом Coldplay 2021 года с участием BTS покорил соцсети?\", \"Music of the Spheres\", [\"Everyday Life\", \"A Head Full of Dreams\", \"Viva la Vida\"],
  \"Which 2021 philosophical Coldplay album featuring BTS conquered social media?\", \"Music of the Spheres\", [\"Everyday Life\", \"A Head Full of Dreams\", \"Viva la Vida\"],
  \"Билли Айлиш, BTS и Coldplay на одной пластинке. Альбом о космосе и экологии.\", \"Billie Eilish, BTS and Coldplay on one record. An album about space and ecology.\")

# ─── ARCTIC MONKEYS ───
q(163, 3, \"Какая группа из Шеффилда взорвала интернет в 2005-м: дебютные песни раздавали бесплатно на MySpace?\", \"Arctic Monkeys\", [\"The Libertines\", \"Franz Ferdinand\", \"Kaiser Chiefs\"],
  \"Which Sheffield band blew up in 2005: debut songs for free on MySpace?\", \"Arctic Monkeys\", [\"The Libertines\", \"Franz Ferdinand\", \"Kaiser Chiefs\"],
  \"Дебютный альбом Arctic Monkeys (2006) — самый быстро продаваемый дебют в истории Британии.\", \"Arctic Monkeys' debut became the fastest-selling debut in UK history.\")
q(164, 4, \"Какой гитарист Arctic Monkeys играет сложные партии, не зная теории музыки?\", \"Джейми Кук\", [\"Алекс Тёрнер\", \"Мэтт Хелдерс\", \"Ник О'Мэлли\"],
  \"Which Arctic Monkeys guitarist plays complex parts without knowing music theory?\", \"Jamie Cook\", [\"Alex Turner\", \"Matt Helders\", \"Nick O'Malley\"],
  \"Кук — самоучка. Играет только на слух. Не читает ноты, не знает названия аккордов.\", \"Cook is self-taught. He plays by ear only. Doesn't read music or know chord names.\")

# ─── THE STROKES ───
q(165, 3, \"Какая нью-йоркская группа 2001 года возродила гаражный рок с альбомом «Is This It»?\", \"The Strokes\", [\"The White Stripes\", \"The Libertines\", \"Interpol\"],
  \"Which 2001 NYC band revived garage rock with 'Is This It'?\", \"The Strokes\", [\"The White Stripes\", \"The Libertines\", \"Interpol\"],
  \"Is This It — один из величайших дебютов всех времён. Джулиан Касабланкас — голос поколения.\", \"Is This It is among the greatest debuts ever. Casablancas became a generational voice.\")

# ─── THE WHITE STRIPES ───
q(166, 3, \"Какая группа состояла из бывших супругов и играла минималистичный блюз-рок?\", \"The White Stripes\", [\"The Strokes\", \"The Kills\", \"The Black Keys\"],
  \"Which band consisted of ex-spouses and played minimalist blues-rock?\", \"The White Stripes\", [\"The Strokes\", \"The Kills\", \"The Black Keys\"],
  \"Джек Уайт утверждал что они брат и сестра. 7 Grammys. Seven Nation Army — стадионный гимн.\", \"White claimed they were siblings. 7 Grammys. Seven Nation Army became a stadium anthem.\")

# ─── THE BLACK KEYS ───
q(167, 3, \"Какая американская группа из двух человек (гитара+ударные) записала «Lonely Boy»?\", \"The Black Keys\", [\"The White Stripes\", \"The Kills\", \"Death From Above 1979\"],
  \"Which American duo (guitar+drums) recorded 'Lonely Boy'?\", \"The Black Keys\", [\"The White Stripes\", \"The Kills\", \"Death From Above 1979\"],
  \"Дэн Ауэрбах и Патрик Карни. El Camino (2011) — 3 Grammy. Ауэрбах продюсирует многих артистов.\", \"Auerbach and Carney. El Camino — 3 Grammys. Auerbach produces many artists.\")

# ─── KINGS OF LEON ───
q(168, 2, \"Какая семейная группа из трёх братьев и кузена записала «Use Somebody»?\", \"Kings of Leon\", [\"The Strokes\", \"Vampire Weekend\", \"The Killers\"],
  \"Which family band of three brothers and a cousin recorded 'Use Somebody'?\", \"Kings of Leon\", [\"The Strokes\", \"Vampire Weekend\", \"The Killers\"],
  \"Братья Followill (Калеб, Джаред, Натан) с кузеном Мэттью. Sex on Fire — 4 Grammy.\", \"The Followill brothers and cousin Matthew. Sex on Fire — 4 Grammys.\")

# ─── THE KILLERS ───
q(169, 2, \"Какая группа из Лас-Вегаса записала «Mr. Brightside» — самый долгоиграющий хит в чартах UK?\", \"The Killers\", [\"Interpol\", \"Editors\", \"Franz Ferdinand\"],
  \"Which Las Vegas band recorded 'Mr. Brightside', the longest-charting hit in UK history?\", \"The Killers\", [\"Interpol\", \"Editors\", \"Franz Ferdinand\"],
  \"Mr. Brightside провёл 260+ недель в британских чартах. Брендон Флауэрс — фронтмен.\", \"Mr. Brightside spent 260+ weeks on UK charts. Brandon Flowers is the frontman.\")

# ─── VAMPIRE WEEKEND ───
q(170, 4, \"Какая группа привнесла африканское звучание и академические тексты в инди-рок?\", \"Vampire Weekend\", [\"Arcade Fire\", \"Fleet Foxes\", \"The Shins\"],
  \"Which band brought African-influenced sound and academic lyrics to indie rock?\", \"Vampire Weekend\", [\"Arcade Fire\", \"Fleet Foxes\", \"The Shins\"],
  \"Участники закончили Колумбийский университет. Ezra Koenig — вокалист. A-Punk — их прорыв.\", \"Members graduated from Columbia University. Ezra Koenig is the vocalist.\")

# ─── ARCADE FIRE ───
q(171, 4, \"Какая инди-группа из Монреаля выпустила «Funeral» — альбом, посвящённый умершим родственникам?\", \"Arcade Fire\", [\"Broken Social Scene\", \"Wolf Parade\", \"The New Pornographers\"],
  \"Which Montreal indie band released 'Funeral', dedicated to deceased relatives?\", \"Arcade Fire\", [\"Broken Social Scene\", \"Wolf Parade\", \"The New Pornographers\"],
  \"Четверо участников потеряли близких за год до записи. Wake Up стала стадионным гимном.\", \"Four members lost relatives the year before recording.\")

# ─── FRANZ FERDINAND ───
q(172, 3, \"Какая шотландская группа записала «Take Me Out» с резким переходом из куплета в припев?\", \"Franz Ferdinand\", [\"Bloc Party\", \"Maximo Park\", \"Editors\"],
  \"Which Scottish band recorded 'Take Me Out' with its abrupt verse-chorus shift?\", \"Franz Ferdinand\", [\"Bloc Party\", \"Maximo Park\", \"Editors\"],
  \"Песня разделена пополам — резкий гитарный рифф меняется на танцевальный бит.\", \"The song splits in half — a sharp guitar riff shifts into a dance beat.\")

# ─── INTERPOL ───
q(173, 4, \"Какая нью-йоркская пост-панк группа записала мрачный альбом «Turn on the Bright Lights»?\", \"Interpol\", [\"The National\", \"Editors\", \"She Wants Revenge\"],
  \"Which NYC post-punk band recorded the dark album 'Turn on the Bright Lights'?\", \"Interpol\", [\"The National\", \"Editors\", \"She Wants Revenge\"],
  \"Дебют Interpol (2002) — мрачные басы, гитарные переливы и глубокий вокал Бэнкса.\", \"Interpol's debut features dark basslines, guitar arpeggios and Banks' deep vocals.\")

# ─── THE NATIONAL ───
q(174, 4, \"Какая американская группа записала депрессивный альбом «Boxer» с баритоном Бернингера?\", \"The National\", [\"Interpol\", \"Editors\", \"The Walkmen\"],
  \"Which American band recorded the depressive 'Boxer' with Berninger's baritone?\", \"The National\", [\"Interpol\", \"Editors\", \"The Walkmen\"],
  \"Тексты Мэтта Бернингера — размышления о взрослении. Fake Empire — их визитка.\", \"Berninger's lyrics reflect on growing up. Fake Empire is their signature.\")

# ─── MODEST MOUSE ───
q(175, 3, \"Какая инди-группа из Орегона спела «Float On» — оптимистичный гимн 2004 года?\", \"Modest Mouse\", [\"Death Cab for Cutie\", \"Pavement\", \"Built to Spill\"],
  \"Which Oregon indie band sang 'Float On', an optimistic 2004 anthem?\", \"Modest Mouse\", [\"Death Cab for Cutie\", \"Pavement\", \"Built to Spill\"],
  \"Брок Бранилья — вокалист. Float On написана после череды неудач группы.\", \"Brock Braniliya is the vocalist. Float On was written after a string of failures.\")

# ─── DEATH CAB FOR CUTIE ───
q(176, 3, \"Какая инди-группа из Сиэтла записала «I Will Follow You into the Dark» — песню о смерти?\", \"Death Cab for Cutie\", [\"Ben Folds Five\", \"Bright Eyes\", \"Neutral Milk Hotel\"],
  \"Which Seattle indie band recorded 'I Will Follow You into the Dark' about death?\", \"Death Cab for Cutie\", [\"Ben Folds Five\", \"Bright Eyes\", \"Neutral Milk Hotel\"],
  \"Бен Гиббард написал акустический трек за один дубль. Песня без единого аккорда на гитаре — только перебор.\", \"Gibbard wrote the acoustic track in one take. The song has no chords — only fingerpicking.\")

# ─── NEUTRAL MILK HOTEL ───
q(177, 4, \"Какой концептуальный альбом 1998 года — дикая смесь цирка, духовых и текстов о Холокосте?\", \"In the Aeroplane Over the Sea\", [\"The Soft Bulletin\", \"Yoshimi Battles the Pink Robots\", \"Funeral\"],
  \"Which 1998 concept album mixes circus sounds, brass and lyrics about the Holocaust?\", \"In the Aeroplane Over the Sea\", [\"The Soft Bulletin\", \"Yoshimi Battles the Pink Robots\", \"Funeral\"],
  \"Джефф Мэнгам писал о дневнике Анны Франк. Альбом стал культовым спустя 10 лет.\", \"Mangum wrote about Anne Frank's diary. The album became a cult classic 10 years later.\")

# ─── WEZER ───
q(178, 3, \"Какая поп-рок группа 90-х носила очки и пела «Buddy Holly» с синтезатором?\", \"Weezer\", [\"Fountains of Wayne\", \"Ben Folds Five\", \"The Rentals\"],
  \"Which 90s pop-rock band wore glasses and sang 'Buddy Holly' with a synth?\", \"Weezer\", [\"Fountains of Wayne\", \"Ben Folds Five\", \"The Rentals\"],
  \"Риверс Куомо — вокалист. Дебютный альбом (Белая альбом) — 3 хита. Видео Buddy Holly снял Спайк Джонс.\", \"Cuomo is the vocalist. Debut (Blue Album) — 3 hits. Spike Jonze directed the Buddy Holly video.\")

# ─── THE OFFSPRING ───
q(179, 2, \"Какая панк-группа записала «Pretty Fly (for a White Guy)» и высмеяла поп-культуру?\", \"The Offspring\", [\"Green Day\", \"NOFX\", \"Blink-182\"],
  \"Which punk band recorded 'Pretty Fly (for a White Guy)' mocking pop culture?\", \"The Offspring\", [\"Green Day\", \"NOFX\", \"Blink-182\"],
  \"Декстер Холланд — вокалист с PhD в биологии. The Kids Aren't Alright — их социальный комментарий.\", \"Dexter Holland has a PhD in biology. The Kids Aren't Alright is their social commentary.\")

# ─── BLINK-182 ───
q(180, 2, \"Какая поп-панк группа 90-х пела о подростковых проблемах и шутила с обнажением?\", \"Blink-182\", [\"Green Day\", \"The Offspring\", \"Sum 41\"],
  \"Which 90s pop-punk band sang about teenage issues and made naked jokes?\", \"Blink-182\", [\"Green Day\", \"The Offspring\", \"Sum 41\"],
  \"Том ДеЛонг, Марк Хоппус, Трэвис Баркер. All the Small Things — гимн поп-панка.\", \"DeLonge, Hoppus, Barker. All the Small Things — pop-punk anthem.\")
q(181, 3, \"Какой барабанщик Blink-182 пережил авиакатастрофу и стал самым известным техно-барабанщиком?\", \"Трэвис Баркер\", [\"Том ДеЛонг\", \"Марк Хоппус\", \"Скотт Рейнор\"],
  \"Which Blink-182 drummer survived a plane crash and became the most famous tech-drummer?\", \"Travis Barker\", [\"Tom DeLonge\", \"Mark Hoppus\", \"Scott Raynor\"],
  \"Баркер разбился на самолёте в 2008-м (4 погибли). Он выжил с ожогами 50% тела.\", \"Barker survived a 2008 plane crash killing 4. He suffered 50% body burns.\")

# ─── SUM 41 ───
q(182, 3, \"Какая канадская поп-панк группа высмеивала американскую внешнюю политику в «Fat Lip»?\", \"Sum 41\", [\"Blink-182\", \"Simple Plan\", \"Good Charlotte\"],
  \"Which Canadian pop-punk band mocked US foreign policy in 'Fat Lip'?\", \"Sum 41\", [\"Blink-182\", \"Simple Plan\", \"Good Charlotte\"],
  \"Все треки на дебюте сочинил гитарист Дэйв Бэкш (Brow Sound). Панк с элементами металла.\", \"Guitarist Dave Baksh wrote all debut tracks. Punk with metal elements.\")

# ─── TRAVIS ───
q(183, 3, \"Какая шотландская инди-группа 90-х прославилась песней «Why Does It Always Rain on Me?»?\", \"Travis\", [\"Keane\", \"Snow Patrol\", \"Coldplay\"],
  \"Which Scottish 90s indie band became famous for 'Why Does It Always Rain on Me?'?\", \"Travis\", [\"Keane\", \"Snow Patrol\", \"Coldplay\"],
  \"Фрэн Хипи заявил, что каждый раз, когда они играют на фестивалях, идёт дождь. Метеорологи подтвердили случайность.\", \"Healy claimed it always rains during their sets. Meteorologists confirmed coincidence.\")

# ─── SNOW PATROL ───
q(184, 3, \"Какая ирландско-шотландская группа написала «Chasing Cars» — самую играемую песню на похоронах в UK?\", \"Snow Patrol\", [\"Keane\", \"Travis\", \"The Fray\"],
  \"Which Irish-Scots band wrote 'Chasing Cars', the most played song at UK funerals?\", \"Snow Patrol\", [\"Keane\", \"Travis\", \"The Fray\"],
  \"Песня из Greys Anatomy. Гэри Лайтбоди написал текст за 10 минут.\", \"Song from Grey's Anatomy. Lightbody wrote lyrics in 10 minutes.\")

# ─── MUSE ───
q(185, 3, \"Какая британская группа смешала прог-рок с оркестром и спела «Uprising»?\", \"Muse\", [\"Radiohead\", \"Keane\", \"Placebo\"],
  \"Which British band mixed prog-rock with orchestra and sang 'Uprising'?\", \"Muse\", [\"Radiohead\", \"Keane\", \"Placebo\"],
  \"Мэтт Беллами — фальцет, искажённые гитары, космические темы. Uprising — антиутопический гимн.\", \"Bellamy — falsetto, distorted guitars, space themes. Uprising — dystopian anthem.\")
q(186, 4, \"Какой гитарист Muse спроектировал собственную гитару с встроенным синтезатором и экраном?\", \"Мэтт Беллами\", [\"Крис Уолстенхоум\", \"Доминик Ховард\", \"Морган Николлс\"],
  \"Which Muse guitarist designed his own guitar with a built-in synth and screen?\", \"Matt Bellamy\", [\"Chris Wolstenholme\", \"Dominic Howard\", \"Morgan Nicholls\"],
  \"Гитара Manson MB-1 Signature с MIDI-контроллером, спектр-анализатором и Z-vex Fuzz Factory.\", \"Manson MB-1 Signature with MIDI controller, spectrum analyzer and Z-vex Fuzz Factory.\")

# ─── PLACEBO ───
q(187, 3, \"Какая британская группа с андрогинным вокалистом записала «The Bitter End»?\", \"Placebo\", [\"Muse\", \"The Smashing Pumpkins\", \"Garbage\"],
  \"Which British band with an androgynous vocalist recorded 'The Bitter End'?\", \"Placebo\", [\"Muse\", \"The Smashing Pumpkins\", \"Garbage\"],
  \"Брайан Молко — вокалист. Placebo известны мрачными текстами и андрогинным стилем.\", \"Molko is the vocalist. Placebo known for dark lyrics and androgynous style.\")

# ─── THE SMASHING PUMPKINS ───
q(188, 3, \"Какая чикагская группа 90-х с Билли Корганом записала двойной альбом «Mellon Collie and the Infinite Sadness»?\", \"The Smashing Pumpkins\", [\"Nine Inch Nails\", \"Tool\", \"Jane's Addiction\"],
  \"Which 90s Chicago band with Billy Corgan recorded the double album 'Mellon Collie'?\", \"The Smashing Pumpkins\", [\"Nine Inch Nails\", \"Tool\", \"Jane's Addiction\"],
  \"Альбом номинировался на 7 Грэмми. 1979 — их самый известный хит.\", \"The album was nominated for 7 Grammys. 1979 is their most famous hit.\")

# ─── NINE INCH NAILS ───
q(189, 3, \"Какой индустриальный проект Трента Резнора записал «Closer» с провокационным текстом?\", \"Nine Inch Nails\", [\"Ministry\", \"KMFDM\", \"Rammstein\"],
  \"Which Trent Reznor industrial project recorded 'Closer' with provocative lyrics?\", \"Nine Inch Nails\", [\"Ministry\", \"KMFDM\", \"Rammstein\"],
  \"The Downward Spiral (1994) — концептуальный альбом о самоубийстве. Hurt перепел Джонни Кэш.\", \"The Downward Spiral is a concept album about suicide. Johnny Cash covered Hurt.\")

# ─── RUSH ───
q(190, 4, \"Какая канадская прог-рок группа записала «Tom Sawyer» и известна высоким вокалом Гедди Ли?\", \"Rush\", [\"Yes\", \"Genesis\", \"King Crimson\"],
  \"Which Canadian prog-rock band recorded 'Tom Sawyer' with Geddy Lee's high vocals?\", \"Rush\", [\"Yes\", \"Genesis\", \"King Crimson\"],
  \"Трио — Гедди Ли, Алекс Лайфсон, Нил Пирт. Пирт считается величайшим рок-барабанщиком.\", \"Trio — Lee, Lifeson, Peart. Peart is considered rock's greatest drummer.\")

# ─── THE PSYCHEDELIC FURS ───
q(191, 4, \"Какая британская пост-панк группа записала «Pretty in Pink», давшую название фильму?\", \"The Psychedelic Furs\", [\"Echo & the Bunnymen\", \"The Teardrop Explodes\", \"The Sound\"],
  \"Which British post-punk band recorded 'Pretty in Pink', the namesake of the film?\", \"The Psychedelic Furs\", [\"Echo & the Bunnymen\", \"The Teardrop Explodes\", \"The Sound\"],
  \"Рик Батлер — вокалист. Pretty in Pink изначально была саркастической, а не романтической.\", \"Butler vocalist. Pretty in Pink was originally sarcastic, not romantic.\")

# ─── ECHO & THE BUNNYMEN ───
q(192, 4, \"Какая ливерпульская пост-панк группа записала «The Killing Moon» с поэтичными текстами?\", \"Echo & the Bunnymen\", [\"The Psychedelic Furs\", \"The Sound\", \"The Chameleons\"],
  \"Which Liverpool post-punk band recorded 'The Killing Moon' with poetic lyrics?\", \"Echo & the Bunnymen\", [\"The Psychedelic Furs\", \"The Sound\", \"The Chameleons\"],
  \"Иэн Маккаллох — вокалист. The Killing Moon звучала в Donnie Darko.\", \"McCulloch is the vocalist. The Killing Moon appeared in Donnie Darko.\")

# ─── CAKE ───
q(193, 3, \"Какая американская группа использует трубу, гитару без дисторшна и странные темы?\", \"Cake\", [\"They Might Be Giants\", \"The Presidents of the United States of America\", \"Barenaked Ladies\"],
  \"Which American band uses trumpet, clean guitar and weird themes?\", \"Cake\", [\"They Might Be Giants\", \"The Presidents of the USA\", \"Barenaked Ladies\"],
  \"Джон МакКри — вокалист-монотон. The Distance (1996) — их самый известный хит.\", \"John McCrea — monotone vocalist. The Distance is their best-known hit.\")

# ─── PRIMUS ───
q(194, 4, \"Какая группа с уродливым звуком баса и безумными текстами Леса Клейпула?\", \"Primus\", [\"Mr. Bungle\", \"Faith No More\", \"Ween\"],
  \"Which band has ugly bass tone and insane lyrics by Les Claypool?\", \"Primus\", [\"Mr. Bungle\", \"Faith No More\", \"Ween\"],
  \"Клэйпул — бас-виртуоз, играет слэпом. Primus sucks! — их лозунг.\", \"Claypool is a bass virtuoso who plays slap. Primus sucks! is their slogan.\")

# ─── WEEN ───
q(195, 4, \"Какая группа смешивает поп, кантри, метал вроде бы нелепо, но гениально?\", \"Ween\", [\"Primus\", \"Mr. Bungle\", \"Butthole Surfers\"],
  \"Which band mixes pop, country, metal absurdly yet geniusly?\", \"Ween\", [\"Primus\", \"Mr. Bungle\", \"Butthole Surfers\"],
  \"Джин Вин (Аарон Фриман) и Дин Вин (Мики Мелошино). Chocolate and Cheese — их шедевр.\", \"Gene and Dean Ween. Chocolate and Cheese is their masterpiece.\")

# ─── MR. BUNGLE ───
q(196, 4, \"Какая группа Майка Паттона смешивает все жанры мира на одном альбоме?\", \"Mr. Bungle\", [\"Faith No More\", \"Fantomas\", \"Tomahawk\"],
  \"Which Mike Patton band mixes every genre in existence on one album?\", \"Mr. Bungle\", [\"Faith No More\", \"Fantomas\", \"Tomahawk\"],
  \"California (1999) — от сёрфа до джаза, от металла до диско. Паттон — вокалист с 6 октавами.\", \"California (1999) — surf to jazz, metal to disco. Patton — 6-octave vocalist.\")

# ─── GORILLAZ ───
q(197, 3, \"Какая виртуальная группа создана Деймоном Албарном с мультяшными персонажами?\", \"Gorillaz\", [\"The Gorillaz\", \"Blur\", \"Damon Albarn\"],
  \"Which virtual band was created by Damon Albarn with cartoon characters?\", \"Gorillaz\", [\"The Gorillaz\", \"Blur\", \"Damon Albarn\"],
  \"2D, Мёрдок, Нудл и Рассел — персонажи. Альбом Demon Days (2005) — 6 млн копий.\", \"2D, Murdoc, Noodle and Russell are the characters. Demon Days sold 6 million.\")
q(198, 3, \"Какой альбом Gorillaz 2005 года содержит Feel Good Inc. с De La Soul?\", \"Demon Days\", [\"Plastic Beach\", \"Gorillaz\", \"The Now Now\"],
  \"Which 2005 Gorillaz album contains Feel Good Inc. with De La Soul?\", \"Demon Days\", [\"Plastic Beach\", \"Gorillaz\", \"The Now Now\"],
  \"Feel Good Inc.— 3 номинации на Грэмми. Альбом записан с гостями: MF DOOM, Bootie Brown.\", \"Feel Good Inc. — 3 Grammy nominations. Guests include MF DOOM and Bootie Brown.\")

# ─── THE PRODIGY ───
q(199, 2, \"Какая британская группа названа в честь синтезатора и смешала панк с электроникой?\", \"The Prodigy\", [\"The Chemical Brothers\", \"Fatboy Slim\", \"The Crystal Method\"],
  \"Which British band named after a synth mixed punk with electronica?\", \"The Prodigy\", [\"The Chemical Brothers\", \"Fatboy Slim\", \"The Crystal Method\"],
  \"Создана продюсером Лиамом Хоулеттом. Firestarter (1996) — взрывной транс-панк-гимн.\", \"Founded by producer Liam Howlett. Firestarter — explosive trance-punk anthem.\")

# ─── NICK CAVE ───
q(200, 3, \"Какой австралийский певец в чёрном костюме записал «Where the Wild Roses Grow» с Кайли Миноуг?\", \"Ник Кейв\", [\"Том Уэйтс\", \"Марк Ланеган\", \"Джарвис Кокер\"],
  \"Which Australian singer in black suit recorded 'Where the Wild Roses Grow' with Kylie Minogue?\", \"Nick Cave\", [\"Tom Waits\", \"Mark Lanegan\", \"Jarvis Cocker\"],
  \"Nick Cave and the Bad Seeds. Murder Ballads — альбом песен об убийствах. Розы — дуэт.\", \"Nick Cave and the Bad Seeds. Murder Ballads is an album of murder songs.\")

# ─── TOM WAITS ───
q(201, 4, \"Какой хриплый голос с песком и наждачкой записал «The Piano Has Been Drinking»?\", \"Том Уэйтс\", [\"Ник Кейв\", \"Леонард Коэн\", \"Марк Ланеган\"],
  \"Which gravelly voice with sand and sandpaper recorded 'The Piano Has Been Drinking'?\", \"Tom Waits\", [\"Nick Cave\", \"Leonard Cohen\", \"Mark Lanegan\"],
  \"Уэйтс создал уникальный стиль: клошар-блюз с индастриал-перкуссией. Rain Dogs (1985) — шедевр.\", \"Waits created a unique hobo-blues-industrial style. Rain Dogs is a masterpiece.\")

# ─── ROCK: HARD ROCK 70-80s ───
q(202, 2, \"Какая американская группа записала «Dream On» на пустой студии с оркестром?\", \"Aerosmith\", [\"Journey\", \"Boston\", \"Foreigner\"],
  \"Which American band recorded 'Dream On' in an empty studio with an orchestra?\", \"Aerosmith\", [\"Journey\", \"Boston\", \"Foreigner\"],
  \"Dream On (1973) — первая баллада Aerosmith. Тайлер спел её в 16 лет, потом перезаписал.\", \"Dream On is Aerosmith's first ballad. Tyler first sang it at 16 then re-recorded it.\")
q(203, 2, \"Какая супергруппа 80-х состояла из бывших участников Emerson, Lake & Palmer и Asia?\", \"Asia\", [\"YES\", \"Emerson, Lake & Palmer\", \"Strawbs\"],
  \"Which 80s supergroup consisted of ex-Emerson, Lake & Palmer and Asia members?\", \"Asia\", [\"YES\", \"Emerson, Lake & Palmer\", \"Strawbs\"],
  \"Asia — супергруппа прог-рока. Heat of the Moment — их главный хит.\", \"Asia was a prog-rock supergroup. Heat of the Moment is their main hit.\")

# ─── SAMMY HAGAR ───
q(204, 3, \"Какой певец заменил Дэвида Ли Рота в Van Halen и продолжил хит-парады?\", \"Сэмми Хагар\", [\"Майкл Энтони\", \"Гэри Шерон\", \"Дэвид Ли Рот\"],
  \"Which singer replaced David Lee Roth in Van Halen and continued hit-making?\", \"Sammy Hagar\", [\"Michael Anthony\", \"Gary Cherone\", \"David Lee Roth\"],
  \"Хагар с Van Halen записал Why Can't This Be Love и Dreams. Ушёл в 1996-м после ссоры с Эдди.\", \"Hagar recorded Why Can't This Be Love and Dreams with Van Halen.\")

# ─── SCORPIONS ───
q(205, 2, \"Какая немецкая группа записала «Wind of Change» — гимн падения Берлинской стены?\", \"Scorpions\", [\"Accept\", \"Rammstein\", \"Helloween\"],
  \"Which German band recorded 'Wind of Change', the anthem of the Berlin Wall fall?\", \"Scorpions\", [\"Accept\", \"Rammstein\", \"Helloween\"],
  \"Wind of Change (1991) — самая продаваемая песня немецкой группы. Клаус Майне написал под впечатлением от поездки в СССР.\", \"Wind of Change is the best-selling German band song. Meine wrote it after visiting the USSR.\")
q(206, 2, \"Какой гитарист Scorpions играет на Flying V и известен пронзительным звуком?\", \"Маттиас Ябс\", [\"Рудольф Шенкер\", \"Михаэль Шенкер\", \"Вольф Хоффманн\"],
  \"Which Scorpions guitarist plays a Flying V and has a piercing sound?\", \"Matthias Jabs\", [\"Rudolf Schenker\", \"Michael Schenker\", \"Wolf Hoffmann\"],
  \"Ябс присоединился к Scorpions в 1978-м. Его Flying V — визитка группы.\", \"Jabs joined Scorpions in 1978. His Flying V is the band's trademark.\")

# ─── EUROPE ───
q(207, 2, \"Какая шведская хард-рок группа записала «The Final Countdown» — гимн 80-х?\", \"Europe\", [\"Scorpions\", \"Yngwie Malmsteen\", \"Rainbow\"],
  \"Which Swedish hard-rock band recorded 'The Final Countdown', a 80s anthem?\", \"Europe\", [\"Scorpions\", \"Yngwie Malmsteen\", \"Rainbow\"],
  \"Рифф из 5 нот написан Джоуи Темпестом. Песня использована NASA в рекламе.\", \"The 5-note riff was written by Joey Tempest. NASA used the song in ads.\")

# ─── RAINBOW ───
q(208, 3, \"С какой группой Ричи Блэкмор записал «Since You Been Gone» уйдя из Deep Purple?\", \"Rainbow\", [\"Dio\", \"Black Sabbath\", \"Whitesnake\"],
  \"With which band did Ritchie Blackmore record 'Since You Been Gone' after Deep Purple?\", \"Rainbow\", [\"Dio\", \"Black Sabbath\", \"Whitesnake\"],
  \"Rainbow — проект Блэкмора. Ронни Джеймс Дио пел на первых альбомах.\", \"Rainbow was Blackmore's project. Ronnie James Dio sang on early albums.\")

# ─── DIO ───
q(209, 3, \"Какой рок-музыкант популяризовал жест «коза» и спел «Holy Diver»?\", \"Ронни Джеймс Дио\", [\"Оззи Осборн\", \"Роб Хэлфорд\", \"Брюс Дикинсон\"],
  \"Which rock musician popularized the 'devil horns' and sang 'Holy Diver'?\", \"Ronnie James Dio\", [\"Ozzy Osbourne\", \"Rob Halford\", \"Bruce Dickinson\"],
  \"Жест «коза» Дио принёс из итальянской традиции (защита от сглаза). Holy Diver — его классика.\", \"Dio brought 'horns' from Italian tradition (malocchio protection). Holy Diver is a classic.\")

# ─── WHITESNAKE ───
q(210, 2, \"Какую группу основал Дэвид Ковердэйл после Deep Purple, записав «Here I Go Again»?\", \"Whitesnake\", [\"Rainbow\", \"Dio\", \"Thin Lizzy\"],
  \"Which band did David Coverdale found after Deep Purple, recording 'Here I Go Again'?\", \"Whitesnake\", [\"Rainbow\", \"Dio\", \"Thin Lizzy\"],
  \"Ковердэйл собрал Whitesnake в 1978-м. Here I Go Again — №1 в 1987-м.\", \"Coverdale formed Whitesnake in 1978. Here I Go Again hit No. 1 in 1987.\")

# ─── THIN LIZZY ───
q(211, 3, \"Какая ирландская хард-рок группа с двумя гитаристами записала «The Boys Are Back in Town»?\", \"Thin Lizzy\", [\"Scorpions\", \"Whitesnake\", \"UFO\"],
  \"Which Irish hard-rock band with twin guitars recorded 'The Boys Are Back in Town'?\", \"Thin Lizzy\", [\"Scorpions\", \"Whitesnake\", \"UFO\"],
  \"Фил Лайнотт — вокалист. Две гитары — Брайан Робертсон и Скотт Горэм. Лайнотт умер в 1986-м.\", \"Lynott was the vocalist. Dual guitars — Robertson and Gorham. Lynott died in 1986.\")

# ─── UFO ───
q(212, 3, \"Какая британск��я группа с Майклом Шенкером записала «Doctor Doctor»?\", \"UFO\", [\"Scorpions\", \"Thin Lizzy\", \"Whitesnake\"],
  \"Which British band with Michael Schenker recorded 'Doctor Doctor'?\", \"UFO\", [\"Scorpions\", \"Thin Lizzy\", \"Whitesnake\"],
  \"Фил Могг — вокалист. Doctor Doctor — гимн хард-рока 1974 года.\", \"Phil Mogg — vocalist. Doctor Doctor — 1974 hard-rock anthem.\")

# ─── KISS ───
q(213, 1, \"Какая группа выступала в гриме и с фейерверками, скрывая лица?\", \"KISS\", [\"Alice Cooper\", \"Twisted Sister\", \"Mötley Crüe\"],
  \"Which band performed in face paint with fireworks, hiding their faces?\", \"KISS\", [\"Alice Cooper\", \"Twisted Sister\", \"Mötley Crüe\"],
  \"Джин Симмонс (Демон), Пол Стэнли (Звёздный ребёнок), Эйс Фрили (Космический), Питер Крис (Кот).\tKISS sold 100M albums.\",
  \"Simmons (Demon), Stanley (Starchild), Frehley (Spaceman), Criss (Cat). KISS — 100M albums.\")
q(214, 3, \"Какая группа выступила на разогреве у KISS и стала звездой после записи песни «1979»?\", \"The Smashing Pumpkins\", [\"Nirvana\", \"Pearl Jam\", \"Soundgarden\"],
  \"Which band opened for KISS and became stars after '1979'?\", \"The Smashing Pumpkins\", [\"Nirvana\", \"Pearl Jam\", \"Soundgarden\"],
  \"Корган: «KISS — это всё, что я знал о роке в детстве». 1979 — их самый известный хит.\", \"Corgan: 'KISS was all I knew about rock as a kid.' 1979 is their most famous hit.\")

# ─── MÖTLEY CRÜE ───
q(215, 2, \"Какая глэм-метал группа написала «Kickstart My Heart» о передозировке героином вокалиста?\", \"Mötley Crüe\", [\"Poison\", \"Warrant\", \"Skid Row\"],
  \"Which glam metal band wrote 'Kickstart My Heart' about the singer's heroin overdose?\", \"Mötley Crüe\", [\"Poison\", \"Warrant\", \"Skid Row\"],
  \"Винс Нил «умирал» от передозировки в 1987-м, но его откачали адреналином. Песня — о том дне.\", \"Neil 'died' from an OD in 1987, revived by adrenaline. The song tells that story.\")

# ─── ALICE COOPER ───
q(216, 3, \"Какой шок-рокер отрубал головы куклам и использовал гильотину на сцене?\", \"Элис Купер\", [\"Мэрилин Мэнсон\", \"KISS\", \"Twisted Sister\"],
  \"Which shock-rocker chopped dolls' heads off and used a guillotine on stage?\", \"Alice Cooper\", [\"Marilyn Manson\", \"KISS\", \"Twisted Sister\"],
  \"Элис Купер — пионер шок-рока. Отрубание головы кукле — часть шоу. Настоящее имя: Винсент Фурнье.\", \"Alice Cooper pioneered shock rock. Beheading dolls is part of the act. Real name: Vincent Furnier.\")

# ─── TWISTED SISTER ───
q(217, 3, \"Какая группа носила женский макияж и одежду, но пела «We're Not Gonna Take It»?\", \"Twisted Sister\", [\"Mötley Crüe\", \"Poison\", \"Alice Cooper\"],
  \"Which band wore women's makeup and clothes but sang 'We're Not Gonna Take It'?\", \"Twisted Sister\", [\"Mötley Crüe\", \"Poison\", \"Alice Cooper\"],
  \"Ди Снайдер — вокалист. Песня — протест против старшего поколения. Стала гимном протестов.\", \"Dee Snider — vocalist. The song protests the older generation. Became a protest anthem.\")

# ─── POISON ───
q(218, 2, \"Какая глэм-метал группа спела «Every Rose Has Its Thorn» — балладу о расставании?\", \"Poison\", [\"Warrant\", \"Skid Row\", \"Whitesnake\"],
  \"Which glam metal band sang 'Every Rose Has Its Thorn', a breakup ballad?\", \"Poison\", [\"Warrant\", \"Skid Row\", \"Whitesnake\"],
  \"Бретт Майклс написал песню после расставания с актрисой. Плакал, записывая демо.\", \"Bret Michaels wrote the song after a breakup with an actress. He cried recording the demo.\")

# ─── VII ───
q(219, 2, \"Какая группа записала «November Rain» — 9-минутную балладу с оркестром?\", \"Guns N' Roses\", [\"Aerosmith\", \"Bon Jovi\", \"Skid Row\"],
  \"Which band recorded 'November Rain', a 9-minute ballad with orchestra?\", \"Guns N' Roses\", [\"Aerosmith\", \"Bon Jovi\", \"Skid Row\"],
  \"Эксл Роуз написал песню в 1986-м, выпустили в 1991-м. Клип — самый дорогой на тот момент ($1.5M).\", \"Rose wrote it in 1986, released 1991. The video was the most expensive ever ($1.5M).\")
q(220, 3, \"Какой солист Guns N' Roses известен своим скандальным поведением и опозданиями на концерты на 2-3 часа?\", \"Эксл Роуз\", [\"Слэш\", \"Дафф Маккаган\", \"Иззи Стрэдлин\"],
  \"Which Guns N' Roses singer is known for scandalous behavior and 2-3 hour concert delays?\", \"Axl Rose\", [\"Slash\", \"Duff McKagan\", \"Izzy Stradlin\"],
  \"Роуз опаздывал до 2 часов. Фанаты ждали, толпа скандировала. В 1991-м в Сент-Луисе начался бунт.\", \"Rose arrived up to 2 hours late. Fans waited. A 1991 St. Louis riot ensued.\")

# ─── BON JOVI ───
q(221, 1, \"Какая группа записала «Livin' on a Prayer» — гимн рабочего класса 80-х?\", \"Bon Jovi\", [\"Journey\", \"Whitesnake\", \"Foreigner\"],
  \"Which band recorded 'Livin' on a Prayer', a working-class 80s anthem?\", \"Bon Jovi\", [\"Journey\", \"Whitesnake\", \"Foreigner\"],
  \"Джон Бон Джови — фронтмен. Песня о Томми и Джинни, борющихся с кредитами.\", \"Jon Bon Jovi — frontman. The song about Tommy and Gina struggling with debt.\")
q(222, 3, \"Какой бест-оф-рок-вокалист Bon Jovi застраховал свой голос на $1 млн?\", \"Джон Бон Джови\", [\"Ричи Самбора\", \"Тико Торес\", \"Дэвид Брайан\"],
  \"Which Bon Jovi vocalist insured his voice for $1M?\", \"Jon Bon Jovi\", [\"Richie Sambora\", \"Tico Torres\", \"David Bryan\"],
  \"Бон Джови застраховал голосовой аппарат. Полис покрывал повреждения голосовых связок.\", \"Bon Jovi insured his vocal apparatus. The policy covered vocal cord damage.\")

# ─── TOOL ───
q(223, 4, \"Какая прогрессив-метал группа записала 10-минутную «Schism» и получила Грэмми?\", \"Tool\", [\"A Perfect Circle\", \"Deftones\", \"Korn\"],
  \"Which progressive metal band recorded the 10-minute 'Schism' and won a Grammy?\", \"Tool\", [\"A Perfect Circle\", \"Deftones\", \"Korn\"],
  \"Мейнард Джеймс Кинэн — вокалист. Lateralus (2001) — альбом в нестандартных временных подписях.\", \"Maynard James Keenan — vocalist. Lateralus uses unusual time signatures.\")
q(224, 4, \"Какой басист Tool играет на 2-струнном басе с эффектом Wah?\", \"Джастин Ченселлор\", [\"Адам Джонс\", \"Мейнард Кинэн\", \"Дэнни Кэри\"],
  \"Which Tool bassist plays a 2-string bass with wah effect?\", \"Justin Chancellor\", [\"Adam Jones\", \"Maynard Keenan\", \"Danny Carey\"],
  \"Ченселлор — бас-гитарист, купленный в ломбарде. Его 2-струнный бас создаёт уникальный звук Tool.\", \"Chancellor plays a pawnshop 2-string bass creating Tool's unique sound.\")

# ─── DREAM THEATER ───
q(225, 4, \"Какая прогрессив-метал группа выпустила 24-минутную песню «A Change of Seasons»?\", \"Dream Theater\", [\"Symphony X\", \"Opeth\", \"Fates Warning\"],
  \"Which progressive-metal band released the 24-minute song 'A Change of Seasons'?\", \"Dream Theater\", [\"Symphony X\", \"Opeth\", \"Fates Warning\"],
  \"Майк Портной — барабанщик, показавший технику мирового уровня. Песня смены настроений за 24 минуты.\", \"Portnoy showed world-class technique. A mood-shifting epic in 24 minutes.\")
q(226, 4, \"Какой гитарист Dream Theater известен скоростными неоклассическими соло?\", \"Джон Петруччи\", [\"Джордан Рудесс\", \"Майк Портной\", \"Джеймс ЛаБри\"],
  \"Which Dream Theater guitarist is known for fast neoclassical solos?\", \"John Petrucci\", [\"Jordan Rudess\", \"Mike Portnoy\", \"James LaBrie\"],
  \"Петруччи — виртуоз обучения в Беркли. Играет на Music Man JP модели.\", \"Petrucci is a Berklee virtuoso. Plays Music Man JP model.\")

# ─── SEVENDUST ───
q(227, 3, \"Какая пост-гранж группа из Атланты записала «Wishing Well»?\", \"Sevendust\", [\"Creed\", \"Alter Bridge\", \"Staind\"],
  \"Which post-grunge band from Atlanta recorded 'Wishing Well'?\", \"Sevendust\", [\"Creed\", \"Alter Bridge\", \"Staind\"],
  \"Ладжон Уизерспун — во��алист. Sevendust известны энергичными выступлениями.\", \"Witherspoon — vocalist. Sevendust known for energetic shows.\")

# ─── CREED ───
q(228, 3, \"Какая пост-гранж группа 90-х из Флориды продала 28 млн альбомов с песней «My Sacrifice»?\", \"Creed\", [\"Nickelback\", \"3 Doors Down\", \"Daughtry\"],
  \"Which 90s Florida post-grunge band sold 28M albums with 'My Sacrifice'?\", \"Creed\", [\"Nickelback\", \"3 Doors Down\", \"Daughtry\"],
  \"Скотт Степп — вокалист. Creed обвиняли в подражании Pearl Jam, но продажи — рекордные.\", \"Stapp — vocalist. Creed was accused of imitating Pearl Jam but had record sales.\")

# ─── 3 DOORS DOWN ───
q(229, 3, \"Какая группа из Миссисипи записала «Kryptonite» — хит 2000 года?\", \"3 Doors Down\", [\"Creed\", \"Nickelback\", \"Staind\"],
  \"Which Mississippi band recorded 'Kryptonite', a 2000 hit?\", \"3 Doors Down\", [\"Creed\", \"Nickelback\", \"Staind\"],
  \"Брэд Арнольд — вокалист. Kryptonite написана за 15 минут.\", \"Arnold — vocalist. Kryptonite was written in 15 minutes.\")

# ─── STAINED ───
q(230, 3, \"Какая пост-гранж группа с Аароном Льюисом записала «It's Been Awhile»?\", \"Staind\", [\"Creed\", \"3 Doors Down\", \"Seether\"],
  \"Which post-grunge band with Aaron Lewis recorded 'It's Been Awhile'?\", \"Staind\", [\"Creed\", \"3 Doors Down\", \"Seether\"],
  \"Льюис — вокалист. Песня о злоупотреблении наркотиками. Break the Cycle (2001) — 5 млн копий.\", \"Lewis — vocalist. Song about drug abuse. Break the Cycle — 5M copies.\")

# ─── SEETHER ───
q(231, 3, \"Какая южноафриканская пост-гранж группа записала кавер «Careless Whisper»?\", \"Seether\", [\"Theory of a Deadman\", \"Breaking Benjamin\", \"Three Days Grace\"],
  \"Which South African post-grunge band recorded a cover of 'Careless Whisper'?\", \"Seether\", [\"Theory of a Deadman\", \"Breaking Benjamin\", \"Three Days Grace\"],
  \"Шон Морган — вокалист. Broken с участием Эми Ли (Evanescence) — их самый известный хит.\", \"Morgan — vocalist. Broken with Amy Lee is their most famous hit.\")

# ─── BREAKING BENJAMIN ───
q(232, 3, \"Какая пост-гранж группа известна мрачными текстами и песней «The Diary of Jane»?\", \"Breaking Benjamin\", [\"Three Days Grace\", \"Seether\", \"Chevelle\"],
  \"Which post-grunge band is known for dark lyrics and 'The Diary of Jane'?\", \"Breaking Benjamin\", [\"Three Days Grace\", \"Seether\", \"Chevelle\"],
  \"Бенджамин Бернли — вокалист. The Diary of Jane — имитация романа Брэма Стокера.\", \"Burnley — vocalist. The Diary of Jane is inspired by a Bram Stoker novel.\")

# ─── THREE DAYS GRACE ───
q(233, 2, \"Какая канадская пост-гранж группа запис��ла «Animal I Have Become»?\", \"Three Days Grace\", [\"Breaking Benjamin\", \"Seether\", \"Chevelle\"],
  \"Which Canadian post-grunge band recorded 'Animal I Have Become'?\", \"Three Days Grace\", [\"Breaking Benjamin\", \"Seether\", \"Chevelle\"],
  \"Адам Гонтье — вокалист. Песня о борьбе с внутренними демонами.\", \"Gontier — vocalist. Song about battling inner demons.\")

# ─── CHEVELLE ───
q(234, 4, \"Какая группа из Чикаго с братьями Лоффлер записала «The Red»?\", \"Chevelle\", [\"Breaking Benjamin\", \"Three Days Grace\", \"Seether\"],
  \"Which Chicago band with the Loeffler brothers recorded 'The Red'?\", \"Chevelle\", [\"Breaking Benjamin\", \"Three Days Grace\", \"Seether\"],
  \"Сэм Лоффлер — брат-вокалист. Питер — гитара. The Red о гневе и подавлении.\", \"Loeffler brothers. The Red is about anger and suppression.\")

# ─── GODSMACK ───
q(235, 3, \"Какая группа записала «I Stand Alone» для саундтрека «The Scorpion King»?\", \"Godsmack\", [\"Disturbed\", \"Seether\", \"Staind\"],
  \"Which band recorded 'I Stand Alone' for 'The Scorpion King' soundtrack?\", \"Godsmack\", [\"Disturbed\", \"Seether\", \"Staind\"],
  \"Салли Эрна — вокалист. Название группы из песни Alice in Chains.\", \"Erna — vocalist. The name comes from an Alice in Chains song.\")

# ─── DISTURBED ───
q(236, 2, \"Какая чикагская группа в маске записала «Down with the Sickness»?\", \"Disturbed\", [\"Godsmack\", \"Slipknot\", \"Mudvayne\"],
  \"Which Chicago band with a masked singer recorded 'Down with the Sickness'?\", \"Disturbed\", [\"Godsmack\", \"Slipknot\", \"Mudvayne\"],
  \"Дэвид Дрейман — вокалист. The Sickness (2000) — 5 млн копий. Скульптура 'The Guy' — лицо Disturbed.\", \"Draiman — vocalist. The Sickness — 5M copies. 'The Guy' sculpture is Disturbed's face.\")
q(237, 3, \"Какой кавер Disturbed на песню Саймона & Гарфанкела стал хитом?\", \"The Sound of Silence\", [\"Bridge Over Troubled Water\", \"Mrs. Robinson\", \"Homeward Bound\"],
  \"Which Disturbed cover of a Simon & Garfunkel song became a hit?\", \"The Sound of Silence\", [\"Bridge Over Troubled Water\", \"Mrs. Robinson\", \"Homeward Bound\"],
  \"Кавер 2015 года с оркестром. Дрейман спел в полный голос, показав неожиданную глубину.\", \"The 2015 orchestral cover showed Draiman's unexpected vocal depth.\")

# ─── AVENGED SEVENFOLD ───
q(238, 3, \"Какая метал-группа из Калифорнии записала «Afterlife» и «A Little Piece of Heaven»?\", \"Avenged Sevenfold\", [\"Bullet for My Valentine\", \"Trivium\", \"Killswitch Engage\"],
  \"Which California metal band recorded 'Afterlife' and 'A Little Piece of Heaven'?\", \"Avenged Sevenfold\", [\"Bullet for My Valentine\", \"Trivium\", \"Killswitch Engage\"],
  \"М. Шэдоус — вокалист. Deathbat — их логотип. City of Evil (2005) — платиновый.\", \"M. Shadows — vocalist. Deathbat is their logo. City of Evil went platinum.\")

# ─── RISE AGAINST ───
q(239, 3, \"Какая чикагская панк-группа записала «Prayer of the Refugee» о правах человека?\", \"Rise Against\", [\"Anti-Flag\", \"Bad Religion\", \"Pennywise\"],
  \"Which Chicago punk band recorded 'Prayer of the Refugee' about human rights?\", \"Rise Against\", [\"Anti-Flag\", \"Bad Religion\", \"Pennywise\"],
  \"Тим Макилрот — вокалист. Rise Against известны социальными текстами.\", \"McIlrath — vocalist. Rise Against known for social lyrics.\")

# ─── BAD RELIGION ───
q(240, 4, \"Какая панк-группа с докторами наук написала «Infected»?\", \"Bad Religion\", [\"NOFX\", \"Pennywise\", \"The Offspring\"],
  \"Which punk band with PhDs wrote 'Infected'?\", \"Bad Religion\", [\"NOFX\", \"Pennywise\", \"The Offspring\"],
  \"Грег Граффин — вокалист с PhD в эволюционной биологии. Бретт Гуревиц — гитарист-продюсер.\", \"Graffin has a PhD in evolutionary biology. Gurewitz is guitarist-producer.\")

# ─── NOFX ───
q(241, 4, \"Какая панк-группа из Лос-Анджелеса названа в честь коктейля и записала «The Decline» длиной 18 минут?\", \"NOFX\", [\"Bad Religion\", \"Pennywise\", \"Lagwagon\"],
  \"Which LA punk band named after a cocktail recorded the 18-minute 'The Decline'?\", \"NOFX\", [\"Bad Religion\", \"Pennywise\", \"Lagwagon\"],
  \"Фэт Майк — вокалист. The Decline — эпос о проблемах общества.\", \"Fat Mike — vocalist. The Decline is an epic about society's problems.\")

# ─── LZZY HALE ───
q(242, 3, \"Какая рок-группа с вокалисткой Лиззи Хейл записала «Going Under»?\", \"Halestorm\", [\"Paramore\", \"Evanescence\", \"The Pretty Reckless\"],
  \"Which rock band with Lzzy Hale recorded 'Going Under'?\", \"Halestorm\", [\"Paramore\", \"Evanescence\", \"The Pretty Reckless\"],
  \"Лиззи Хейл — вокалистка, играющая на гитаре. Halestorm получили Грэмми в 2013-м.\", \"Lzzy Hale — vocalist and guitarist. Halestorm won a Grammy in 2013.\")

# ─── PARAMORE ───
q(243, 2, \"Какая поп-рок группа с Хейли Уильямс записала «Misery Business»?\", \"Paramore\", [\"Halestorm\", \"The Pretty Reckless\", \"Flyleaf\"],
  \"Which pop-rock band with Hayley Williams recorded 'Misery Business'?\", \"Paramore\", [\"Halestorm\", \"The Pretty Reckless\", \"Flyleaf\"],
  \"Уильямс — вокалистка c ярко-оранжевыми волосами. Riot! (2007) — их прорывной альбом.\", \"Williams — vocalist with bright orange hair. Riot! was their breakthrough.\")

# ─── EVANESCENCE ───
q(244, 2, \"Какая группа с Эми Ли записала «Bring Me to Life» с рэп-вставкой?\", \"Evanescence\", [\"Paramore\", \"Halestorm\", \"Within Temptation\"],
  \"Which band with Amy Lee recorded 'Bring Me to Life' with rap verse?\", \"Evanescence\", [\"Paramore\", \"Halestorm\", \"Within Temptation\"],
  \"Эми Ли — вокалистка. Рэп-вставку добавил Пол Маккой (12 Stones) без её согласия.\", \"Amy Lee — vocalist. The rap verse was added by Paul McCoy without her consent.\")
q(245, 3, \"Какой альбом Evanescence 2003 года разошёлся тиражом 17 млн?\", \"Fallen\", [\"The Open Door\", \"Evanescence\", \"Synthesis\"],
  \"Which 2003 Evanescence album sold 17 million copies?\", \"Fallen\", [\"The Open Door\", \"Evanescence\", \"Synthesis\"],
  \"Fallen — Грэмми за лучший новый артист. Bring Me to Life стала готик-рок гимном.\", \"Fallen — Grammy for Best New Artist. Bring Me to Life became a gothic-rock anthem.\")

# ─── FLYLEAF ───
q(246, 3, \"Какая христианская рок-группа с вокалисткой Лейси Штурм записала «All Around Me»?\", \"Flyleaf\", [\"Evanescence\", \"Paramore\", \"Fireflight\"],
  \"Which Christian rock band with Lacey Sturm recorded 'All Around Me'?\", \"Flyleaf\", [\"Evanescence\", \"Paramore\", \"Fireflight\"],
  \"Штурм — вокалистка с хриплым голосом. Flyleaf продали 1 млн копий дебюта.\", \"Sturm — vocalist with a raspy voice. Flyleaf sold 1M debut copies.\")

# ─── GARBAGE ───
q(247, 3, \"Какая группа с вокалисткой Ширли Мэнсон записала «Only Happy When It Rains»?\", \"Garbage\", [\"Evanescence\", \"The Cranberries\", \"The Cardigans\"],
  \"Which band with Shirley Manson recorded 'Only Happy When It Rains'?\", \"Garbage\", [\"Evanescence\", \"The Cranberries\", \"The Cardigans\"],
  \"Garbage — супергруппа продюсеров и Ширли Мэнсон. Version 2.0 (1998) — 4 млн копий.\", \"Garbage is a supergroup of producers plus Shirley Manson. Version 2.0 sold 4M.\")

# ─── HOLE ───
q(248, 3, \"Какая группа Курта Кобейна и Кортни Лав записала «Celebrity Skin»?\", \"Hole\", [\"The Distillers\", \"L7\", \"Babes in Toyland\"],
  \"Which Kurt Cobain and Courtney Love band recorded 'Celebrity Skin'?\", \"Hole\", [\"The Distillers\", \"L7\", \"Babes in Toyland\"],
  \"Кортни Лав — вокалистка. Кобейн участвовал в Live Through This (1994).\", \"Courtney Love — vocalist. Cobain contributed to Live Through This.\")

# ─── MARILYN MANSON ───
q(249, 3, \"Какой шок-рокер сменил множество линз и костюмов, записав «The Beautiful People»?\", \"Мэрилин Мэнсон\", [\"Роб Зомби\", \"Игги Поп\", \"Трент Резнор\"],
  \"Which shock-rocker wore many contact lenses and costumes, recording 'The Beautiful People'?\", \"Marilyn Manson\", [\"Rob Zombie\", \"Iggy Pop\", \"Trent Reznor\"],
  \"Мэнсон — проект Трента Резнора. Antichrist Superstar (1996) — концептуальный альбом.\", \"Manson was Trent Reznor's project. Antichrist Superstar is a concept album.\")

# ─── IGGY POP ───
q(250, 3, \"Какой панк-крестный отец сбросил рубашку, вымазался арахисовым маслом и скакал по сцене?\", \"Игги Поп\", [\"Дэвид Боуи\", \"Лу Рид\", \"Стив Тайлер\"],
  \"Which punk godfather removed his shirt, smeared peanut butter and jumped around the stage?\", \"Iggy Pop\", [\"David Bowie\", \"Lou Reed\", \"Steven Tyler\"],
  \"Игги — фронтмен The Stooges. David Bowie продюсировал его сольный альбом The Idiot.\", \"Iggy is The Stooges' frontman. Bowie produced his solo album The Idiot.\")

# ─── LOU REED ───
q(251, 3, \"Какой фронтмен Velvet Underground записал альбом «Transformer» с продюсером Боуи?\", \"Лу Рид\", [\"Джон Кейл\", \"Игги Поп\", \"Дэвид Боуи\"],
  \"Which Velvet Underground frontman recorded 'Transformer' with producer Bowie?\", \"Lou Reed\", [\"John Cale\", \"Iggy Pop\", \"David Bowie\"],
  \"Transformer (1972) — сольный прорыв Рида. Walk on the Wild Side — о трансгендерной актрисе Холли Вудлон.\", \"Transformer is Reed's solo breakthrough. Walk on the Wild Side is about trans actress Holly Woodlawn.\")

# ─── PAUL SIMON ───
q(252, 3, \"Какой музыкант Simon & Garfunkel записал «Graceland» после поездки в ЮАР?\", \"Пол Саймон\", [\"Арт Гарфанкел\", \"Ладисмит Блэк Мамбазо\", \"Пол Маккартни\"],
  \"Which Simon & Garfunkel member recorded 'Graceland' after a South Africa trip?\", \"Paul Simon\", [\"Art Garfunkel\", \"Ladysmith Black Mambazo\", \"Paul McCartney\"],
  \"Graceland (1986) смешал афро-ритмы с фолком. Бойкотирован за нарушение санкций UN против апартеида.\", \"Graceland blended African rhythms with folk. Boycotted for breaking UN sanctions.\")

# ─── CAT STEVENS ───
q(253, 3, \"Какой британский фолк-рок певец оставил карьеру ради ислама и взял имя Юсуф Ислам?\", \"Кэт Стивенс\", [\"Крис де Бург\", \"Донован\", \"Эл Стюарт\"],
  \"Which British folk-rock singer quit music for Islam and became Yusuf Islam?\", \"Cat Stevens\", [\"Chris de Burgh\", \"Donovan\", \"Al Stewart\"],
  \"Стивенс принял ислам в 1977-м. Father and Son (70) — его шедевр.\", \"Stevens converted to Islam in 1977. Father and Son is his masterpiece.\")

# ─── DONOVAN ───
q(254, 4, \"Какой фолк-музыкант записал «Sunshine Superman» и «Mellow Yellow»?\", \"Донован\", [\"Кэт Стивенс\", \"Эл Стюарт\", \"Джексон Браун\"],
  \"Which folk musician recorded 'Sunshine Superman' and 'Mellow Yellow'?\", \"Donovan\", [\"Cat Stevens\", \"Al Stewart\", \"Jackson Browne\"],
  \"Донован — шотландский фолк-певец, друг Битлз. Учился игре на гитаре у Боба Дилана.\", \"Donovan is a Scottish folk singer, friend of the Beatles. Learned from Bob Dylan.\")

# ─── JACKSON BROWNE ───
q(255, 3, \"Какой фолк-рок певец написал «Running on Empty» и выступает за защиту окружающей среды?\", \"Джексон Браун\", [\"Джеймс Тейлор\", \"Кэт Стивенс\", \"Джон Мелленкамп\"],
  \"Which folk-rock singer wrote 'Running on Empty' and advocates for the environment?\", \"Jackson Browne\", [\"James Taylor\", \"Cat Stevens\", \"John Mellencamp\"],
  \"Running on Empty (1977) записан во время тура — прямо на концертах, сценах и в автобусах.\", \"Running on Empty was recorded on tour — at shows, backstage and on the bus.\")

# ─── JAMES TAYLOR ───
q(256, 2, \"Какой фолк-рок гитарист записал «Fire and Rain» — песню о друге, покончившем с собой?\", \"Джеймс Тейлор\", [\"Джексон Браун\", \"Джим Кроче\", \"Кэт Стивенс\"],
  \"Which folk-rock guitarist recorded 'Fire and Rain' about a friend's suicide?\", \"James Taylor\", [\"Jackson Browne\", \"Jim Croce\", \"Cat Stevens\"],
  \"Тейлор — первый артист Apple Records. Fire and Rain — о смерти друга Сюзанны и борьбе с героином.\", \"Taylor was Apple Records' first artist. Fire and Rain is about a friend's death and heroin addiction.\")

# ─── JIM CROCE ───
q(257, 3, \"Какой певец записал «Time in a Bottle» и погиб в авиакатастрофе в 30 лет?\", \"Джим Кроче\", [\"Джеймс Тейлор\", \"Кэт Стивенс\", \"Гордон Лайтфут\"],
  \"Which singer recorded 'Time in a Bottle' and died in a plane crash at 30?\", \"Jim Croce\", [\"James Taylor\", \"Cat Stevens\", \"Gordon Lightfoot\"],
  \"Кроче разбился на самолёте после концерта в Луизиане. Time in a Bottle стала хитом после смерти.\", \"Croce died after a Louisiana concert. Time in a Bottle became a posthumous hit.\")

# ─── GORDON LIGHTFOOT ───
q(258, 3, \"Какой канадский фолк-певец записал «The Wreck of the Edmund Fitzgerald» о крушении корабля?\", \"Гордон Лайтфут\", [\"Джим Кроче\", \"Нил Янг\", \"Джони Митчелл\"],
  \"Which Canadian folk singer recorded 'The Wreck of the Edmund Fitzgerald' about a shipwreck?\", \"Gordon Lightfoot\", [\"Jim Croce\", \"Neil Young\", \"Joni Mitchell\"],
  \"Песня 1976 года — журналистский отчёт о крушении рудовоза в Верхнем озере. Строчка «The legend lives on» стала бессмертной.\", \"The 1976 song reports the ore carrier sinking in Lake Superior.\")

# ─── JONI MITCHELL ───
q(259, 3, \"Какая канадская певица записала «Big Yellow Taxi» и альбом «Blue»?\", \"Джони Митчелл\", [\"Кэрол Кинг\", \"Дженис Джоплин\", \"Кейт Буш\"],
  \"Which Canadian singer recorded 'Big Yellow Taxi' and the album 'Blue'?\", \"Joni Mitchell\", [\"Carole King\", \"Janis Joplin\", \"Kate Bush\"],
  \"Blue (1971) — интимный альбом о разрыве, изоляции и творчестве. Признан величайшим альбомом женщин.\", \"Blue is an intimate album about breakup, isolation and art. Named the greatest female album.\")

# ─── CAROLE KING ───
q(260, 2, \"Какая певица записала «Tapestry» — один из самых продаваемых альбомов всех времён?\", \"Кэрол Кинг\", [\"Джони Митчелл\", \"Арета Франклин\", \"Кейт Буш\"],
  \"Which singer recorded 'Tapestry', one of the best-selling albums ever?\", \"Carole King\", [\"Joni Mitchell\", \"Aretha Franklin\", \"Kate Bush\"],
  \"Tapestry (1971) — 25 млн копий. It's Too Late — №1. Кинг написала хиты для Aretha Franklin, The Shirelles.\", \"Tapestry sold 25M copies. King wrote hits for Aretha Franklin and The Shirelles.\")

# ─── JANIS JOPLIN ───
q(261, 2, \"Какая певица с мощным голосом записала «Piece of My Heart» и умерла в 27 лет?\", \"Дженис Джоплин\", [\"Кэрол Кинг\", \"Джони Митчелл\", \"Грейс Слик\"],
  \"Which powerful-voiced singer recorded 'Piece of My Heart' and died at 27?\", \"Janis Joplin\", [\"Carole King\", \"Joni Mitchell\", \"Grace Slick\"],
  \"Джоплин — королева рока 60-х. Умерла от передозировки героина в 1970-м. Pearl (1971) вышел посмертно.\", \"Joplin was the queen of 60s rock. Died of heroin overdose. Pearl was released posthumously.\")

# ─── GRACE SLICK ───
q(262, 4, \"Какая вокалистка Jefferson Airplane пела «White Rabbit» под влиянием Льюиса Кэрролла?\", \"Грейс Слик\", [\"Дженис Джоплин\", \"Мадонна\", \"Дебби Харри\"],
  \"Which Jefferson Airplane vocalist sang 'White Rabbit' inspired by Lewis Carroll?\", \"Grace Slick\", [\"Janis Joplin\", \"Madonna\", \"Debbie Harry\"],
  \"Слик: «White Rabbit — это ва�� не сказка, это ЛСД». Песня запрещена на радио за пропаганду наркотиков.\", \"Slick: 'White Rabbit isn't a fairy tale, it's LSD.' Banned for drug advocacy.\")

# ─── CARLY SIMON ───
q(263, 3, \"Какая певица записала «You're So Vain» — о том, кого называют «самом тщеславным человеком»?\", \"Карли Саймон\", [\"Кэрол Кинг\", \"Джони Митчелл\", \"Кейт Буш\"],
  \"Which singer recorded 'You're So Vain' about the most vain person?\", \"Carly Simon\", [\"Carole King\", \"Joni Mitchell\", \"Kate Bush\"],
  \"Саймон так и не раскрыла, о ком песня. Кандидаты: Мик Джаггер, Уоррен Битти, Джеймс Тейлор.\", \"Simon never revealed the subject. Candidates: Jagger, Beatty, James Taylor.\")

# ─── KATE BUSH ───
q(264, 3, \"Какая британская певица записала «Wuthering Heights» — песню от лица Кэтрин Эрншо?\", \"Кейт Буш\", [\"Кэрол Кинг\", \"Джони Митчелл\", \"Карли Саймон\"],
  \"Which British singer recorded 'Wuthering Heights' from Catherine Earnshaw's perspective?\", \"Kate Bush\", [\"Carole King\", \"Joni Mitchell\", \"Carly Simon\"],
  \"Буш — 19 лет, когда записала дебют. Вокал в 4 октавы. Running Up That Hill пережила ренессанс в Stranger Things.\", \"Bush was 19 recording her debut. 4-octave range. Running Up That Hill revived by Stranger Things.\")

# ─── TORI AMOS ───
q(265, 4, \"Какая пианистка-певица записала альбом «Little Earthquakes» — откровенный дневник?\", \"Тори Амос\", [\"Кейт Буш\", \"Фиона Эппл\", \"Пи Джей Харви\"],
  \"Which pianist-singer recorded the confessional diary album 'Little Earthquakes'?\", \"Tori Amos\", [\"Kate Bush\", \"Fiona Apple\", \"PJ Harvey\"],
  \"Амос пережила изнасилование, отразив травму в Me and a Gun. Little Earthquakes — её одиночный прорыв.\", \"Amos survived rape, reflecting trauma in Me and a Gun. Little Earthquakes is her solo breakthrough.\")

# ─── PJ HARVEY ───
q(266, 4, \"Какая британская певица-гитаристка записала агрессивный «Rid of Me»?\", \"Пи Джей Харви\", [\"Тори Амос\", \"Фиона Эппл\", \"Кейт Буш\"],
  \"Which British guitarist-singer recorded the aggressive 'Rid of Me'?\", \"PJ Harvey\", [\"Tori Amos\", \"Fiona Apple\", \"Kate Bush\"],
  \"Харви — 2-кратная обладательница Mercury Prize. Rid of Me (1993) — сырой, гитарный панк-блюз.\", \"Harvey is a 2-time Mercury Prize winner. Rid of Me is raw, guitar-punk-blues.\")

# ─── FIONA APPLE ───
q(267, 4, \"Какая пианистка-певица записала «Criminal» в 19 лет и борется с пищевыми расстройствами?\", \"Фиона Эппл\", [\"Тори Амос\", \"Пи Джей Харви\", \"Аланис Мориссетт\"],
  \"Which pianist-singer recorded 'Criminal' at 19 and battles eating disorders?\", \"Fiona Apple\", [\"Tori Amos\", \"PJ Harvey\", \"Alanis Morissette\"],
  \"Tidal (1996) — дебют Эппл. Criminal о сексе и стыде. Она 7 лет не выпускала альбом после спора с лейблом.\", \"Tidal is Apple's debut. Criminal is about sex and shame. She didn't release for 7 years after label dispute.\")

# ─── ALANIS MORISSETTE ───
q(268, 2, \"Какая певица записала «You Oughta Know» — гневный гимн о расставании?\", \"Аланис Мориссетт\", [\"Тори Амос\", \"Фиона Эппл\", \"Шинейд О'Коннор\"],
  \"Which singer recorded the angry breakup anthem 'You Oughta Know'?\", \"Alanis Morissette\", [\"Tori Amos\", \"Fiona Apple\", \"Sinead O'Connor\"],
  \"Jagged Little Pill (1995) — 33 млн копий. 5 Грэмми. Мориссетт начала как поп-звезда, перешла в альтернативу.\", \"Jagged Little Pill — 33M copies, 5 Grammys. Morissette started as pop star, moved to alternative.\")

# ─── SINÉAD O'CONNOR ───
q(269, 3, \"Какая ирландская певица разорвала фото папы римского на телевидении и спела «Nothing Compares 2 U»?\", \"Шинейд О'Коннор\", [\"Аланис Мориссетт\", \"Кейт Буш\", \"Энни Леннокс\"],
  \"Which Irish singer tore a photo of the Pope on TV and sang 'Nothing Compares 2 U'?\", \"Sinead O'Connor\", [\"Alanis Morissette\", \"Kate Bush\", \"Annie Lennox\"],
  \"Песня Принса. О'Коннор разорвала фото папы 1992-м, карьера рухнула. Никто не слушал её правоту — скандал в церкви доказал.\", \"Prince's song. O'Connor tore the Pope's photo in 1992 ending her career. Later proven right by the church scandal.\")

# ─── ANNIE LENNOX ───
q(270, 3, \"Какая вокалистка Eurythmics записала «Sweet Dreams (Are Made of This)»?\", \"Энни Леннокс\", [\"Кейт Буш\", \"Шинейд О'Коннор\", \"Мадонна\"],
  \"Which Eurythmics vocalist recorded 'Sweet Dreams (Are Made of This)'?\", \"Annie Lennox\", [\"Kate Bush\", \"Sinead O'Connor\", \"Madonna\"],
  \"Леннокс — 4 Грэмми. Sweet Dreams построен на синтезаторе и её андрогинном образе.\", \"Lennox — 4 Grammys. Sweet Dreams built on her synth and androgynous look.\")

# ─── CYNDI LAUPER ───
q(271, 2, \"Какая певица с разноцветными волосами записала «Time After Time»?\", \"Синди Лаупер\", [\"Мадонна\", \"Энни Леннокс\", \"Тина Тёрнер\"],
  \"Which singer with colorful hair recorded 'Time After Time'?\", \"Cyndi Lauper\", [\"Madonna\", \"Annie Lennox\", \"Tina Turner\"],
  \"She's So Unusual (1983) — 4 хита. Time After Time написана с гитаристом Робом Хайманом.\", \"She's So Unusual — 4 hits. Time After Time co-written with guitarist Rob Hyman.\")

# ─── TINA TURNER ───
q(272, 2, \"Какая певица пережила насилие Ike Turner, возродила карьеру �� записала «What's Love Got to Do with It»?\", \"Тина Тёрнер\", [\"Арета Франклин\", \"Этта Джеймс\", \"Синди Лаупер\"],
  \"Which singer survived Ike Turner's abuse, revived her career and recorded 'What's Love Got to Do with It'?\", \"Tina Turner\", [\"Aretha Franklin\", \"Etta James\", \"Cyndi Lauper\"],
  \"Turner сбежала от Ike с долгами. Private Dancer (1984) — 5 Грэмми. Она перестала бояться сцены.\", \"Turner fled Ike with debts. Private Dancer — 5 Grammys. She stopped fearing the stage.\")

# ─── ARETHA FRANKLIN ───
q(273, 1, \"Какую певицу называют «Королевой соула» и записала «Respect»?\", \"Арета Франклин\", [\"Тина Тёрнер\", \"Этта Джеймс\", \"Глэдис Найт\"],
  \"Which singer is called the 'Queen of Soul' and recorded 'Respect'?\", \"Aretha Franklin\", [\"Tina Turner\", \"Etta James\", \"Gladys Knight\"],
  \"Respect — песня Отиса Реддинга. Франклин изменила аранжировку, сделав гимном прав женщин и чёрных.\", \"Respect is an Otis Redding cover. Franklin rearranged it into a women's and civil rights anthem.\")

# ─── OTIS REDDING ───
q(274, 3, \"Какой соул-певец записал «(Sittin' On) The Dock of the Bay» — посмертный хит?\", \"Отис Реддинг\", [\"Сэм Кук\", \"Уилсон Пикетт\", \"Арета Франклин\"],
  \"Which soul singer recorded '(Sittin' On) The Dock of the Bay', a posthumous hit?\", \"Otis Redding\", [\"Sam Cooke\", \"Wilson Pickett\", \"Aretha Franklin\"],
  \"Реддинг написал песню на лодке. Через 3 дня разбился на самолёте. Песня стала первым посмертным №1.\", \"Redding wrote it on a boat. 3 days later his plane crashed. It became the first posthumous No. 1.\")

# ─── SAM COOKE ───
q(275, 3, \"Какой пионер соула записал «A Change Is Gonna Come» — гимн гражданских прав?\", \"Сэм Кук\", [\"Отис Реддинг\", \"Джеймс Браун\", \"Рэй Чарльз\"],
  \"Which soul pioneer recorded 'A Change Is Gonna Come', a civil rights anthem?\", \"Sam Cooke\", [\"Otis Redding\", \"James Brown\", \"Ray Charles\"],
  \"Кук написал песню после отказа в гостинице для белых. Убит в 33 года при загадочных обстоятельствах.\", \"Cooke wrote it after being denied a whites-only hotel. Killed at 33 under mysterious circumstances.\")

# ─── RAY CHARLES ───
q(276, 2, \"Какой слепой певец смешал госпел, блюз и джаз, записав «Georgia on My Mind»?\", \"Рэй Чарльз\", [\"Стиви Уандер\", \"Джеймс Браун\", \"Сэм Кук\"],
  \"Which blind singer blended gospel, blues and jazz, recording 'Georgia on My Mind'?\", \"Ray Charles\", [\"Stevie Wonder\", \"James Brown\", \"Sam Cooke\"],
  \"Чарльз ослеп в 7 лет. Он отказался выступать в сегрегированных клубах. Georgia �� гимн штата Джорджия.\", \"Blind at 7. Refused to play segregated clubs. Georgia became the state song.\")

# ─── JAMES BROWN ───
q(277, 2, \"Какого музыканта называют «Крестным отцом соула» за запись «I Got You (I Feel Good)»?\", \"Джеймс Браун\", [\"Рэй Чарльз\", \"Отис Реддинг\", \"Стиви Уандер\"],
  \"Which musician is called 'The Godfather of Soul' for 'I Got You (I Feel Good)'?\", \"James Brown\", [\"Ray Charles\", \"Otis Redding\", \"Stevie Wonder\"],
  \"Браун — самый сэмплируемый артист. Его джэм-сейшны рождали песни на ходу. Барабанный брейк из Funky Drummer — основа хип-хопа.\", \"Brown is the most sampled artist. The Funky Drummer break is hip-hop's foundation.\")

# ─── STEVIE WONDER ───
q(278, 1, \"Какой слепой музыкант записал «Superstition» и «I Just Called to Say I Love You»?\", \"Стиви Уандер\", [\"Рэй Чарльз\", \"Джеймс Браун\", \"Марвин Гэй\"],
  \"Which blind musician recorded 'Superstition' and 'I Just Called to Say I Love You'?\", \"Stevie Wonder\", [\"Ray Charles\", \"James Brown\", \"Marvin Gaye\"],
  \"Уандер слеп от рождения. 25 Грэмми. Signed, Sealed, Delivered — его 70-й хит.\", \"Blind from birth. 25 Grammys. Signed, Sealed, Delivered is his 70th hit.\")

# ─── MARVIN GAYE ───
q(279, 2, \"Какой певец записал «What's Going On» — протест против войны во Вьетнаме?\", \"Марвин Гэй\", [\"Стиви Уандер\", \"Смоки Робинсон\", \"Джеймс Браун\"],
  \"Which singer recorded 'What's Going On', a protest against the Vietnam War?\", \"Marvin Gaye\", [\"Stevie Wonder\", \"Smokey Robinson\", \"James Brown\"],
  \"Лейбл Motown не хотел выпускать What's Going On — песня о войне. Гэй пригрозил уйти. Она стала хитом.\", \"Motown refused to release What's Going On. Gaye threatened to quit. It became a hit.\")

# ─── SMOKEY ROBINSON ───
q(280, 3, \"Какой вокалист The Miracles записал «The Tracks of My Tears» и стал вице-президентом Motown?\", \"Смоки Робинсон\", [\"Марвин Гэй\", \"Стиви Уандер\", \"Лайонел Ричи\"],
  \"Which Miracles vocalist recorded 'The Tracks of My Tears' and became Motown VP?\", \"Smokey Robinson\", [\"Marvin Gaye\", \"Stevie Wonder\", \"Lionel Richie\"],
  \"Робинсон — автор хитов для всей Motown. Tracks of My Tears — его лучшая баллада.\", \"Robinson wrote hits for all Motown. Tracks of My Tears is his best ballad.\")

# ─── LIONEL RICHIE ───
q(281, 2, \"Какой певец записал «Hello» и возглавлял группу Commodores?\", \"Лайонел Ричи\", [\"Марвин Гэй\", \"Смоки Робинсон\", \"Стиви Уандер\"],
  \"Which singer recorded 'Hello' and led the Commodores?\", \"Lionel Richie\", [\"Marvin Gaye\", \"Smokey Robinson\", \"Stevie Wonder\"],
  \"Richie — один из самых продаваемых артистов. Hello — клип о слепой поклоннице.\", \"Richie is one of the best-selling artists. Hello's video is about a blind fan.\")

# ─── DIANA ROSS ───
q(282, 2, \"Какая вокалистка The Supremes записала «Ain't No Mountain High Enough» сольно?\", \"Дайана Росс\", [\"Глэдис Найт\", \"Тина Тёрнер\", \"Мэри Уэллс\"],
  \"Which Supremes vocalist recorded 'Ain't No Mountain High Enough' as a solo?\", \"Diana Ross\", [\"Gladys Knight\", \"Tina Turner\", \"Mary Wells\"],
  \"The Supremes — самая успешная женская группа 60-х. Ross покинула группу в 1970-м.\", \"The Supremes are the most successful 60s female group. Ross left in 1970.\")

# ─── GLADYS KNIGHT ───
q(283, 3, \"Какая певица с группой The Pips записала «Midnight Train to Georgia»?\", \"Глэдис Найт\", [\"Дайана Росс\", \"Тина Тёрнер\", \"Пэтти Лабелль\"],
  \"Which singer with The Pips recorded 'Midnight Train to Georgia'?\", \"Gladys Knight\", [\"Diana Ross\", \"Tina Turner\", \"Patti LaBelle\"],
  \"Группа The Pips — братья и кузен. Midnight Train — №1 в 1973-м.\", \"The Pips were brothers and cousin. Midnight Train hit No. 1 in 1973.\")

# ─── MARY WELLS ───
q(284, 3, \"Какая певица Motown записала «My Guy» — хит 1964 года?\", \"Мэри Уэллс\", [\"Дайана Росс\", \"Марвин Гэй\", \"Глэдис Найт\"],
  \"Which Motown singer recorded 'My Guy', a 1964 hit?\", \"Mary Wells\", [\"Diana Ross\", \"Marvin Gaye\", \"Gladys Knight\"],
  \"Уэллс — первая звезда Motown. Smokey Robinson написал My Guy для неё.\", \"Wells was Motown's first star. Smokey Robinson wrote My Guy for her.\")

# ─── MARTHA REEVES ───
q(285, 4, \"Какая певица с группой The Vandellas записала «Dancing in the Street»?\", \"Марта Ривз\", [\"Дайана Росс\", \"Глэдис Найт\", \"Тина Тёрнер\"],
  \"Which singer with the Vandellas recorded 'Dancing in the Street'?\", \"Martha Reeves\", [\"Diana Ross\", \"Gladys Knight\", \"Tina Turner\"],
  \"Dancing in the Street (1964) — гимн движения за гражданские права. Ривз до Motown работала в совете Детройта.\", \"Dancing in the Street (1964) — a civil rights movement anthem. Reeves worked for Detroit City Council.\")

# ─── THE TEMPTATIONS ───
q(286, 2, \"Какая вокальная группа Motown записала «My Girl» с басовой линией Джеймса Джемерсона?\", \"The Temptations\", [\"The Four Tops\", \"The Miracles\", \"The Supremes\"],
  \"Which Motown vocal group recorded 'My Girl' with James Jamerson's bass line?\", \"The Temptations\", [\"The Four Tops\", \"The Miracles\", \"The Supremes\"],
  \"My Girl — №1 в 1964-м. Джемерсон играл бас одной рукой, пока пил пиво другой.\", \"My Girl hit No. 1 in 1964. Jamerson played bass with one hand while drinking beer with the other.\")

# ─── THE FOUR TOPS ───
q(287, 3, \"Какая группа Motown записала «I Can't Help Myself (Sugar Pie, Honey Bunch)»?\", \"The Four Tops\", [\"The Temptations\", \"The Miracles\", \"The Supremes\"],
  \"Which Motown group recorded 'I Can't Help Myself (Sugar Pie, Honey Bunch)'?\", \"The Four Tops\", [\"The Temptations\", \"The Miracles\", \"The Supremes\"],
  \"Леви Стуббс — вокалист. Песня написана Холландом — Дозиером — Холландом.\", \"Stubbs — vocalist. Song by Holland-Dozier-Holland.\")

# ─── BOOKER T. & THE MG'S ───
q(288, 4, \"Какая инструментальная группа Stax записала «Green Onions»?\", \"Booker T. & the M.G.'s\", [\"The Bar-Kays\", \"The Mar-Keys\", \"The Memphis Horns\"],
  \"Which Stax instrumental group recorded 'Green Onions'?\", \"Booker T. & the M.G.'s\", [\"The Bar-Kays\", \"The Mar-Keys\", \"The Memphis Horns\"],
  \"Green Onions (1962) — органная классика. Booker T. Jones — продюсер Stax.\", \"Green Onions is organ-driven classic. Jones was a Stax producer.\")

# ─── OTIS REDDING (II) ───
q(289, 2, \"Где прошёл легендарный концерт Отиса Реддинга, записанный посмертно?\", \"Monterey Pop Festival 1967\", [\"Woodstock\", \"Apollo Theater\", \"Fillmore West\"],
  \"Where did Otis Redding's legendary posthumous concert take place?\", \"Monterey Pop Festival 1967\", [\"Woodstock\", \"Apollo Theater\", \"Fillmore West\"],
  \"Реддинг выступил в Монтерее за 2 месяца до смерти. Сказал толпе: «Это аудитория любви».\", \"Redding played Monterey 2 months before his death. He told the crowd: 'This is the love crowd.'\")

# ─── SAM & DAVE ───
q(290, 3, \"Какой дуэт Stax записал «Soul Man», позже возрождённый Blues Brothers?\", \"Sam & Dave\", [\"Otis & Carla\", \"Johnnie Taylor\", \"Rufus Thomas\"],
  \"Which Stax duo recorded 'Soul Man', later revived by the Blues Brothers?\", \"Sam & Dave\", [\"Otis & Carla\", \"Johnnie Taylor\", \"Rufus Thomas\"],
  \"Сэм Мур и Дэйв Пратер — короли соула. Soul Man — о гордости быть чёрным в 60-х.\", \"Moore and Prater — kings of soul. Soul Man is about Black pride in the 60s.\")

# ─── WILSON PICKETT ───
q(291, 3, \"Какой певец записал «In the Midnight Hour» — соул-классику 1965 го��а?\", \"Уилсон Пикетт\", [\"Отис Реддинг\", \"Сэм Кук\", \"Рэй Чарльз\"],
  \"Which singer recorded 'In the Midnight Hour', a 1965 soul classic?\", \"Wilson Pickett\", [\"Otis Redding\", \"Sam Cooke\", \"Ray Charles\"],
  \"Пикетт — «Wicked Pickett». Песня написана в 3 часа ночи в студии — откуда и название.\", \"Pickett — 'Wicked Pickett.' Written at 3am in the studio — hence the title.\")

# ─── QUINCY JONES ───
q(292, 3, \"Какой джазовый аранжировщик продюсировал Thriller Майкла Джексона?\", \"Куинси Джонс\", [\"Берри Горди\", \"Принс\", \"Стиви Уандер\"],
  \"Which jazz arranger produced Michael Jackson's Thriller?\", \"Quincy Jones\", [\"Berry Gordy\", \"Prince\", \"Stevie Wonder\"],
  \"Джонс работал с Синатрой, Дэвисом, Джексоном. Thriller (1982) — самый продаваемый альбом.\", \"Jones worked with Sinatra, Davis, Jackson. Thriller is the best-selling album.\")

# ─── HANK WILLIAMS ───
q(293, 3, \"Какой кантри-легенда записала «Your Cheatin' Heart» и умерла в 29 лет от сердечной недостаточности?\", \"Хэнк Уильямс\", [\"Джонни Кэш\", \"Вилли Нельсон\", \"Джордж Джонс\"],
  \"Which country legend recorded 'Your Cheatin' Heart' and died at 29?\", \"Hank Williams\", [\"Johnny Cash\", \"Willie Nelson\", \"George Jones\"],
  \"Уильямс — отец современного кантри. Умер на заднем сиденье машины по пути в концерт.\", \"Williams is the father of modern country. Died in a backseat on the way to a show.\")
q(294, 4, \"Какой кантри-певец записал «I Walk the Line» и «Ring of Fire»?\", \"Джонни Кэш\", [\"Хэнк Уильямс\", \"Вилли Нельсон\", \"Мерл Хаггард\"],
  \"Which country singer recorded 'I Walk the Line' and 'Ring of Fire'?\", \"Johnny Cash\", [\"Hank Williams\", \"Willie Nelson\", \"Merle Haggard\"],
  \"Ring of Fire написала Джун Картер, жена Кэша. Песня о страстной любви.\", \"Ring of Fire was written by June Carter, Cash's wife. It's about passionate love.\")

# ─── WILLIE NELSON ───
q(295, 2, \"Какой кантри-музыкант с длинной косой и гитарой Trigger записал «On the Road Again»?\", \"Вилли Нельсон\", [\"Джонни Кэш\", \"Хэнк Уильямс\", \"Уэйлон Дженнингс\"],
  \"Which country musician with long braids and guitar Trigger recorded 'On the Road Again'?\", \"Willie Nelson\", [\"Johnny Cash\", \"Hank Williams\", \"Waylon Jennings\"],
  \"Trigger — гитара Nelson с 1969 года. Он писал песни на туалетной бумаге в туалете.\", \"Trigger has been Nelson's guitar since 1969. He wrote songs on toilet paper in the bathroom.\")

# ─── DOLLY PARTON ───
q(296, 1, \"Какая кантри-певица записала «Jolene» и написала «I Will Always Love You»?\", \"Долли Партон\", [\"Пэтси Клайн\", \"Лоретта Линн\", \"Тэмми Уайнетт\"],
  \"Which country singer recorded 'Jolene' and wrote 'I Will Always Love You'?\", \"Dolly Parton\", [\"Patsy Cline\", \"Loretta Lynn\", \"Tammy Wynette\"],
  \"Jolene — о рыжеволосой красавице, флиртующей с мужем. I Will Always Love You перепела Уитни Хьюстон.\", \"Jolene is about a redhead flirting with her husband. Houston covered I Will Always Love You.\")

# ─── PATSY CLINE ───
q(297, 3, \"Какая певица записала «Crazy» (автор Вилли Нельсон) и погибла в авиакатастрофе?\", \"Пэтси Клайн\", [\"Долли Партон\", \"Лоретта Линн\", \"Тэмми Уайнетт\"],
  \"Which singer recorded 'Crazy' (by Willie Nelson) and died in a plane crash?\", \"Patsy Cline\", [\"Dolly Parton\", \"Loretta Lynn\", \"Tammy Wynette\"],
  \"Клайн разбилась в 1963-м в 30 лет. Crazy — её визитка, до №2 в поп-чартах.\", \"Cline died in a 1963 crash at 30. Crazy is her signature, reaching No. 2 on pop charts.\")

# ─── ELVIS PRESLEY ───
q(298, 1, \"Какого певца называют «Королём рок-н-ролла» за запись «Jailhouse Rock»?\", \"Элвис Пресли\", [\"Чак Берри\", \"Литл Ричард\", \"Джерри Льюис\"],
  \"Which singer is called the 'King of Rock and Roll' for 'Jailhouse Rock'?\", \"Elvis Presley\", [\"Chuck Berry\", \"Little Richard\", \"Jerry Lee Lewis\"],
  \"Пресли продал 500 млн пластинок. 18 синглов №1. Его движения бёдрами сочли непристойными.\", \"Presley sold 500M records. 18 No. 1 singles. His hip movements were deemed obscene.\")
q(299, 2, \"Где Элвис Пресли записал свой первый сингл «That's All Right» в 1954-м?\", \"Sun Studio в Мемфисе\", [\"Abbey Road\", \"Stax Studio\", \"Motown Studio\"],
  \"Where did Elvis Presley record his first single 'That's All Right' in 1954?\", \"Sun Studio in Memphis\", [\"Abbey Road\", \"Stax Studio\", \"Motown Studio\"],
  \"Сэм Филлипс из Sun Records искал «белого певца с чёрным голосом». Элвис нашёлся.\", \"Sam Phillips at Sun Records sought 'a white singer with a black voice.' He found Elvis.\")

# ─── CHUCK BERRY ───
q(300, 2, \"Какой гитарист записал «Johnny B. Goode» — песню о мальчике, играющем на гитаре?\", \"Чак Берри\", [\"Элвис Пресли\", \"Литл Ричард\", \"Фэтс Домино\"],
  \"Which guitarist recorded 'Johnny B. Goode' about a boy playing guitar?\", \"Chuck Berry\", [\"Elvis Presley\", \"Little Richard\", \"Fats Domino\"],
  \"Берри — отец рок-н-ролла. Рифф Johnny B. Goode — один из самых цитируемых. Включён в Золотую пластинку Вояджера.\", \"Berry is the father of rock. Johnny B. Goode's riff is among the most sampled. Sent on Voyager's Golden Record.\")

# ─── LITTLE RICHARD ───
q(301, 2, \"Какой крикливый пианист в страз��х записал «Tutti Frutti» — песню с шипящим текстом?\", \"Литл Ричард\", [\"Чак Берри\", \"Фэтс Домино\", \"Джерри Ли Льюис\"],
  \"Which screeching pianist in rhinestones recorded 'Tutti Frutti'?\", \"Little Richard\", [\"Chuck Berry\", \"Fats Domino\", \"Jerry Lee Lewis\"],
  \"Tutti Frutti (1955) начался как грязная поговорка, переписанная для приличия. Ричард — пионер, повлиявший на The Beatles.\", \"Tutti Frutti started as a dirty limerick cleaned up. Richard influenced The Beatles.\")

# ─── JERRY LEE LEWIS ───
q(302, 3, \"Какой пианист записал «Great Balls of Fire» и играл ногами на клавишах?\", \"Джерри Ли Льюис\", [\"Литл Ричард\", \"Фэтс Домино\", \"Рэй Чарльз\"],
  \"Which pianist recorded 'Great Balls of Fire' and played the keys with his feet?\", \"Jerry Lee Lewis\", [\"Little Richard\", \"Fats Domino\", \"Ray Charles\"],
  \"Льюис — «Убийца». Его брак с 13-летней кузиной разрушил карьеру в 1958-м, но он остался звездой.\", \"Lewis — 'The Killer.' His marriage to a 13yo cousin ruined his career but he remained a star.\")

# ─── FATS DOMINO ───
q(303, 3, \"Какой улыбчивый певец записал «Blueberry Hill» и продал 65 млн пластинок?\", \"Фэтс Домино\", [\"Литл Ричард\", \"Чак Берри\", \"Элвис Пресли\"],
  \"Which smiling singer recorded 'Blueberry Hill' and sold 65M records?\", \"Fats Domino\", [\"Little Richard\", \"Chuck Berry\", \"Elvis Presley\"],
  \"Домино — пионер новоорлеанского рока. Ураган Катрина уничтожил его дом, но он выжил.\", \"Domino was a New Orleans rock pioneer. Hurricane Katrina destroyed his home but he survived.\")

# ─── BUDDY HOLLY ───
q(304, 3, \"Какой певец в очках записал «Peggy Sue» и погиб в авиакатастрофе в 1959-м?\", \"Бадди Холли\", [\"Элвис Пресли\", \"Чак Берри\", \"Эдди Кокран\"],
  \"Which singer with glasses recorded 'Peggy Sue' and died in a 1959 plane crash?\", \"Buddy Holly\", [\"Elvis Presley\", \"Chuck Berry\", \"Eddie Cochran\"],
  \"Авиакатастрофа 3 февраля 1959-го — «День, когда умерла музыка» (по песне Маклина). Холли повлиял на The Beatles.\", \"The Feb 3, 1959 crash is 'The Day the Music Died.' Holly influenced The Beatles.\")

# ─── EDDIE COCHRAN ───
q(305, 3, \"Какой певец записал «Summertime Blues» и погиб в аварии в 21 год?\", \"Эдди Кокран\", [\"Бадди Холли\", \"Джин Винсент\", \"Билл Хейли\"],
  \"Which singer recorded 'Summertime Blues' and died in a crash at 21?\", \"Eddie Cochran\", [\"Buddy Holly\", \"Gene Vincent\", \"Bill Haley\"],
  \"Кокран — икона рокабилли. Summertime Blues — о подростковой тоске. Умер в такси в Англии.\", \"Cochran is a rockabilly icon. Summertime Blues is about teen angst.\")

# ─── BILL HALEY ───
q(306, 3, \"Какой��группа записала «Rock Around the Clock» — первый рок-хит №1?\", \"Bill Haley & His Comets\", [\"Элвис Пресли\", \"Чак Берри\", \"Литл Ричард\"],
  \"Which band recorded 'Rock Around the Clock', the first rock No. 1?\", \"Bill Haley & His Comets\", [\"Elvis Presley\", \"Chuck Berry\", \"Little Richard\"],
  \"Песня 1954 года была в фильме «Школьные джунгли». Подростки бесновались в залах — началась эра рока.\", \"The 1954 song appeared in 'Blackboard Jungle.' Teens rioted in theaters — the rock era began.\")

# ─── THE EVERLY BROTHERS ───
q(307, 2, \"Какой дуэт братьев записал «Cathy's Clown» и «All I Have to Do Is Dream»?\", \"The Everly Brothers\", [\"Simon & Garfunkel\", \"The Righteous Brothers\", \"The Carpenters\"],
  \"Which brother duo recorded 'Cathy's Clown' and 'All I Have to Do Is Dream'?\", \"The Everly Brothers\", [\"Simon & Garfunkel\", \"The Righteous Brothers\", \"The Carpenters\"],
  \"Дон и Фил Эверли. Их двухголосие повлияло на The Beatles и The Byrds.\", \"Don and Phil Everly. Their harmonies influenced The Beatles and The Byrds.\")

# ─── ROY ORBISON ───
q(308, 2, \"Какой певец в чёрных очках записал «Oh, Pretty Woman»?\", \"Рой Орбисон\", [\"Элвис Пресли\", \"Джонни Кэш\", \"Карл Перкинс\"],
  \"Which singer in black shades recorded 'Oh, Pretty Woman'?\", \"Roy Orbison\", [\"Elvis Presley\", \"Johnny Cash\", \"Carl Perkins\"],
  \"Орбисон — «The Big O». Его вокал охватывал 3 октавы. Pretty Woman — №1 в мире в 1964-м.\", \"Orbison — 'The Big O.' His voice spanned 3 octaves. Pretty Woman was a global No. 1.\")

# ─── CARL PERKINS ───
q(309, 3, \"Какой гитарист записал «Blue Suede Shoes», позже перепетую Элвисом?\", \"Карл Перкинс\", [\"Рой Орбисон\", \"Эдди Кокран\", \"Джин Винсент\"],
  \"Which guitarist recorded 'Blue Suede Shoes', later covered by Elvis?\", \"Carl Perkins\", [\"Roy Orbison\", \"Eddie Cochran\", \"Gene Vincent\"],
  \"Перкинс — король рокабилли. Авария в 1956-м сломала карьеру. Он играл с Джонни Кэшем.\", \"Perkins — king of rockabilly. A 1956 crash hindered his career. He played with Johnny Cash.\")

# ─── GENE VINCENT ───
q(310, 4, \"Какой певец в кожаном прикиде записал «Be-Bop-a-Lula»?\", \"Джин Винсент\", [\"Карл Перкинс\", \"Эдди Кокран\", \"Бадди Холли\"],
  \"Which singer in leather gear recorded 'Be-Bop-a-Lula'?\", \"Gene Vincent\", [\"Carl Perkins\", \"Eddie Cochran\", \"Buddy Holly\"],
  \"Винсент — рокабилли-бунтарь с протезом ноги. Be-Bop-a-Lula — классика 1956-го.\", \"Vincent was a rockabilly rebel with a leg brace.\")

# ─── THE BYRDS ───
q(311, 3, \"Какая группа из Лос-Анджелеса основала фолк-рок с кавером Дилана «Mr. Tambourine Man»?\", \"The Byrds\", [\"The Turtles\", \"Buffalo Springfield\", \"The Mamas & the Papas\"],
  \"Which LA band founded folk-rock with a Dylan cover 'Mr. Tambourine Man'?\", \"The Byrds\", [\"The Turtles\", \"Buffalo Springfield\", \"The Mamas & the Papas\"],
  \"The Byrds с 12-струнной гитарой Rickenbacker создали звук фолк-рока. Дилан сам подпевал на записи.\", \"The Byrds' 12-string Rickenbacker created folk-rock sound. Dylan sang backup on the track.\")

# ─── BUFFALO SPRINGFIELD ───
q(312, 4, \"Какая группа состояла из Стивенса, Янга и Фурэя и записала «For What It's Worth»?\", \"Buffalo Springfield\", [\"The Byrds\", \"Crosby, Stills, Nash & Young\", \"Poco\"],
  \"Which band featured Stills, Young and Furay and recorded 'For What It's Worth'?\", \"Buffalo Springfield\", [\"The Byrds\", \"Crosby, Stills, Nash & Young\", \"Poco\"],
  \"Песня — о протесте Sunset Strip в 1966-м. Стивенс написал её за час.\", \"The song is about the 1966 Sunset Strip curfew protests. Stills wrote it in an hour.\")

# ─── CROSBY, STILLS, NASH & YOUNG ───
q(313, 3, \"Какая супергруппа записала «Suite: Judy Blue Eyes» и «Ohio»?\", \"Crosby, Stills, Nash & Young\", [\"Buffalo Springfield\", \"The Byrds\", \"CSN\"],
  \"Which supergroup recorded 'Suite: Judy Blue Eyes' and 'Ohio'?\", \"Crosby, Stills, Nash & Young\", [\"Buffalo Springfield\", \"The Byrds\", \"CSN\"],
  \"Stills написал Judy Blue Eyes о Джони Митчелл. Ohio — о расстреле студентов в Кентском университете.\", \"Stills wrote Judy Blue Eyes about Joni Mitchell. Ohio is about the Kent State shootings.\")

# ─── THE MAMAS & THE PAPAS ───
q(314, 2, \"Какая группа записала «California Dreamin'» — ностальгическую песню о солнце?\", \"The Mamas & the Papas\", [\"The Byrds\", \"The Turtles\", \"CSNY\"],
  \"Which band recorded 'California Dreamin'' — a nostalgic song about the sun?\", \"The Mamas & the Papas\", [\"The Byrds\", \"The Turtles\", \"CSNY\"],
  \"Песня написана Филлипсом в Нью-Йорке зимой. Он тосковал по калифорнийскому теплу.\", \"The song was written by Phillips in NYC winter, longing for California warmth.\")

# ─── THE TURTLES ───
q(315, 3, \"Какая группа записала «Happy Together» — гимн любви 1967 года?\", \"The Turtles\", [\"The Byrds\", \"The Lovin' Spoonful\", \"The Mamas & the Papas\"],
  \"Which band recorded 'Happy Together', a 1967 love anthem?\", \"The Turtles\", [\"The Byrds\", \"The Lovin' Spoonful\", \"The Mamas & the Papas\"],
  \"Песня победила Beatles' Penny Lane и разошлась тиражом 5 млн.\", \"The song beat the Beatles' Penny Lane and sold 5 million.\")

# ─── THE LOVIN' SPOONFUL ───
q(316, 3, \"Какая группа записала «Summer in the City» — о городской жаре и роке?\", \"The Lovin' Spoonful\", [\"The Turtles\", \"The Mamas & the Papas\", \"The Byrds\"],
  \"Which band recorded 'Summer in the City', about urban heat and rock?\", \"The Lovin' Spoonful\", [\"The Turtles\", \"The Mamas & the Papas\", \"The Byrds\"],
  \"Песня использовала звук отбойного молотка. Это их единственный №1.\", \"The song used a jackhammer sound. It's their only No. 1.\")

# ─── THE ASSOCIATION ───
q(317, 4, \"Какая группа записала «Windy» и «Cherish»?\", \"The Association\", [\"The Turtles\", \"The Lovin' Spoonful\", \"The Mamas & the Papas\"],
  \"Which band recorded 'Windy' and 'Cherish'?\", \"The Association\", [\"The Turtles\", \"The Lovin' Spoonful\", \"The Mamas & the Papas\"],
  \"The Association — 6 участников с мягкими гармониями, пик 1966-67.\", \"The Association had 6 members with soft harmonies, peaking in 1966-67.\")

# ─── THREE DOG NIGHT ───
q(318, 2, \"Какая группа записала «Joy to the World» — песню с иероглифом «Jeremiah was a bullfrog»?\", \"Three Dog Night\", [\"Steppenwolf\", \"Grand Funk Railroad\", \"The Hollies\"],
  \"Which band recorded 'Joy to the World' with 'Jeremiah was a bullfrog'?\", \"Three Dog Night\", [\"Steppenwolf\", \"Grand Funk Railroad\", \"The Hollies\"],
  \"Группа записала 21 хит в топ-10. Название — температура сна: 3 собаки = −10°C.\", \"The band had 21 top-10 hits. The name refers to a −10°C sleeping temperature.\")

# ─── STEPPENWOLF ───
q(319, 2, \"Какая канадско-американская группа записала «Born to Be Wild» — байкерский гимн?\", \"Steppenwolf\", [\"Three Dog Night\", \"Grand Funk Railroad\", \"The Amboy Dukes\"],
  \"Which Canadian-American band recorded 'Born to Be Wild', a biker anthem?\", \"Steppenwolf\", [\"Three Dog Night\", \"Grand Funk Railroad\", \"The Amboy Dukes\"],
  \"Песня из Easy Rider. Строка «heavy metal thunder» дала название жанру метал.\", \"The song appeared in Easy Rider. The line 'heavy metal thunder' named the metal genre.\")

# ─── GRAND FUNK RAILROAD ───
q(320, 3, \"Какая группа записала «We're an American Band» и «Some Kind of Wonderful»?\", \"Grand Funk Railroad\", [\"Steppenwolf\", \"Three Dog Night\", \"The Guess Who\"],
  \"Which band recorded 'We're an American Band' and 'Some Kind of Wonderful'?\", \"Grand Funk Railroad\", [\"Steppenwolf\", \"Three Dog Night\", \"The Guess Who\"],
  \"Группа Фарнера. В 1970-м побила рекорд The Beatles по скорости продажи билетов в Shea Stadium.\", \"Farner's band. In 1970 they beat The Beatles' Shea Stadium ticket sales record.\")

# ─── THE GUESS WHO ───
q(321, 3, \"Какая канадская группа записала «American Woman» и «These Eyes»?\", \"The Guess Who\", [\"Steppenwolf\", \"Grand Funk Railroad\", \"Bachman-Turner Overdrive\"],
  \"Which Canadian band recorded 'American Woman' and 'These Eyes'?\", \"The Guess Who\", [\"Steppenwolf\", \"Grand Funk Railroad\", \"Bachman-Turner Overdrive\"],
  \"American Woman — песня о пацифизме. Группа запретила использовать её Трампу.\", \"American Woman is a pacifist song. The band banned Trump from using it.\")

# ─── BACHMAN-TURNER OVERDRIVE ───
q(322, 3, \"Какая канадская группа записала «You Ain't Seen Nothing Yet»?\", \"Bachman-Turner Overdrive\", [\"The Guess Who\", \"Rush\", \"The Band\"],
  \"Which Canadian band recorded 'You Ain't Seen Nothing Yet'?\", \"Bachman-Turner Overdrive\", [\"The Guess Who\", \"Rush\", \"The Band\"],
  \"Песня написана гитаристом Бахманом. Заикание в припеве — случайность.\", \"The song was written by guitarist Bachman. The stutter in the chorus was accidental.\")

# ─── THE BAND ───
q(323, 3, \"Какая группа записала «The Weight» и была аккомпаниатором Боба Дилана?\", \"The Band\", [\"The Byrds\", \"Creedence Clearwater Revival\", \"Buffalo Springfield\"],
  \"Which band recorded 'The Weight' and backed Bob Dylan?\", \"The Band\", [\"The Byrds\", \"Creedence Clearwater Revival\", \"Buffalo Springfield\"],
  \"The Weight — культовая песня 1968-го, из The Big Lebowski. Группа Дилана записала Basement Tapes.\", \"The Weight is a cult song from The Big Lebowski. Dylan's band recorded the Basement Tapes.\")

# ─── JOE COCKER ───
q(324, 3, \"Какой хриплый певец записал «With a Little Help from My Friends» (кавер Битлз) на Вудстоке?\", \"Джо Кокер\", [\"Дженис Джоплин\", \"Тина Тёрнер\", \"Рэй Чарльз\"],
  \"Which gravelly-voiced singer covered the Beatles' 'With a Little Help from My Friends' at Woodstock?\", \"Joe Cocker\", [\"Janis Joplin\", \"Tina Turner\", \"Ray Charles\"],
  \"Кокер качался и делал рукой «самолётик». Его соул-вер��ия переплясала оригинал.\", \"Cocker swayed and made airplane gestures. His soul version outdid the original.\")

# ─── SLY AND THE FAMILY STONE ───
q(325, 3, \"Какая смешанная группа (расы/полы) записала «Family Affair» и «Everyday People»?\", \"Sly and the Family Stone\", [\"Earth, Wind & Fire\", \"Parliament-Funkadelic\", \"The Temptations\"],
  \"Which mixed-race/mixed-gender band recorded 'Family Affair' and 'Everyday People'?\", \"Sly and the Family Stone\", [\"Earth, Wind & Fire\", \"Parliament-Funkadelic\", \"The Temptations\"],
  \"Слай Стоун — вокалист. Они первыми объединили белых и черных, мужчин и женщин в одной группе.\", \"Sly Stone broke racial and gender barriers in a single band.\")

# ─── EARTH, WIND & FIRE ───
q(326, 2, \"Какая группа с духовыми и африканскими ритмами записала «September»?\", \"Earth, Wind & Fire\", [\"Sly and the Family Stone\", \"Parliament-Funkadelic\", \"Kool & the Gang\"],
  \"Which band with horns and African rhythms recorded 'September'?\", \"Earth, Wind & Fire\", [\"Sly and the Family Stone\", \"Parliament-Funkadelic\", \"Kool & the Gang\"],
  \"September — 21 сентября 1978 года. Запись 21-го дубля случайно стала хитом.\", \"September is Sept 21, 1978. The 21st take accidentally became a hit.\")

# ─── PARLIAMENT-FUNKADELIC ───
q(327, 4, \"Какая фанк-армия Джорджа Клинтона записала «Flash Light» и «One Nation Under a Groove»?\", \"Parliament-Funkadelic\", [\"Earth, Wind & Fire\", \"Sly and the Family Stone\", \"Bootsy's Rubber Band\"],
  \"Which George Clinton funk army recorded 'Flash Light' and 'One Nation Under a Groove'?\", \"Parliament-Funkadelic\", [\"Earth, Wind & Fire\", \"Sly and the Family Stone\", \"Bootsy's Rubber Band\"],
  \"П‑Фанк — вселенная Клинтона. Космические костюмы, социальная сатира и бас-бочка.\", \"P-Funk is Clinton's universe. Space costumes, social satire and bass bombs.\")

# ─── BOOTSY COLLINS ───
q(328, 4, \"Какой басист П-Фанка играет на звездчатом басе и носит космические очки?\", \"Бутси Коллинз\", [\"Джордж Клинтон\", \"Берни Уоррелл\", \"Эдди Хазел\"],
  \"Which P-Funk bassist plays a star-shaped bass and wears space glasses?\", \"Bootsy Collins\", [\"George Clinton\", \"Bernie Worrell\", \"Eddie Hazel\"],
  \"Бутси — бас-виртуоз с космической персоной. Его слэп-стиль вдохновил Flea.\", \"Bootsy is a bass virtuoso with a cosmic persona. His slap style inspired Flea.\")

# ─── KOOL & THE GANG ───
q(329, 2, \"Какая фанк-группа записала «Celebration» и «Ladies' Night»?\", \"Kool & the Gang\", [\"Earth, Wind & Fire\", \"Parliament\", \"The Isley Brothers\"],
  \"Which funk band recorded 'Celebration' and 'Ladies' Night'?\", \"Kool & the Gang\", [\"Earth, Wind & Fire\", \"Parliament\", \"The Isley Brothers\"],
  \"Celebration — самая узнаваемая праздничная песня. Рональд Белл — басист.\", \"Celebration is the most recognizable party song. Bell is the bassist.\")

# ─── THE ISLEY BROTHERS ───
q(330, 3, \"Какая группа трёх братьев записала «Twist and Shout» (оригинал) и «Shout»?\", \"The Isley Brothers\", [\"The Temptations\", \"The Four Tops\", \"The Miracles\"],
  \"Which three-brother band recorded the original 'Twist and Shout' and 'Shout'?\", \"The Isley Brothers\", [\"The Temptations\", \"The Four Tops\", \"The Miracles\"],
  \"The Beatles перепели Twist and Shout. Shout — гимн вечеринок с 1959 года.\", \"The Beatles covered Twist and Shout. Shout has been a party anthem since 1959.\")

# ─── CURTIS MAYFIELD ───
q(331, 3, \"Какой певец записал «Superfly» — саундтрек о наркобароне, и Movin' On Up?\", \"Кёртис Мэйфилд\", [\"Марвин Гэй\", \"Стиви Уандер\", \"Джеймс Браун\"],
  \"Which singer recorded 'Superfly' — a drug dealer soundtrack — and 'Move On Up'?\", \"Curtis Mayfield\", [\"Marvin Gaye\", \"Stevie Wonder\", \"James Brown\"],
  \"Mayfield — голос сознания. Superfly — критика наркоторговли, а не гимн ей.\", \"Mayfield was a voice of consciousness. Superfly criticized drug dealing, not glorified it.\")

# ─── DONNY HATHAWAY ───
q(332, 4, \"Какой соул-певец и пианист записал «A Song for You» и покончил с собой?\", \"Донни Хатауэй\", [\"Кёртис Мэйфилд\", \"Билли Пол\", \"Тедди Пендерграсс\"],
  \"Which soul singer and pianist recorded 'A Song for You' and took his own life?\", \"Donny Hathaway\", [\"Curtis Mayfield\", \"Billy Paul\", \"Teddy Pendergrass\"],
  \"Hathaway страдал от шизофрении. Выпал из окна гостиницы в 1979-м.\", \"Hathaway suffered from schizophrenia. He fell from a hotel window in 1979.\")

# ─── BILL WITHERS ───
q(333, 2, \"Какой певец записал «Lean on Me», «Ain't No Sunshine» и «Lovely Day»?\", \"Билл Уизерс\", [\"Донни Хатауэй\", \"Стиви Уандер\", \"Кёртис Мэйфилд\"],
  \"Which singer recorded 'Lean on Me', 'Ain't No Sunshine' and 'Lovely Day'?\", \"Bill Withers\", [\"Donny Hathaway\", \"Stevie Wonder\", \"Curtis Mayfield\"],
  \"Уизерс — голос надежды. Ain't No Sunshine написана после ссоры с женой.\", \"Withers is the voice of hope. Ain't No Sunshine was written after a fight with his wife.\")

# ─── AL GREEN ───
q(334, 2, \"Какой певец с шелковым фальцетом записал «Let's Stay Together»?\", \"Эл Грин\", [\"Марвин Гэй\", \"Арета Франклин\", \"Отис Реддинг\"],
  \"Which singer with silky falsetto recorded 'Let's Stay Together'?\", \"Al Green\", [\"Marvin Gaye\", \"Aretha Franklin\", \"Otis Redding\"],
  \"Грин — последний великий соул-певец 70-х. Стал проповедником после того, как его сжег ревнивый сосед.\", \"Green became a preacher after being burned by a jealous lover.\")

# ─── ROBERTA FLACK ───
q(335, 3, \"Какая певица записала «Killing Me Softly with His Song» — о песне, написанной о ней?\", \"Роберта Флэк\", [\"Арета Франклин\", \"Глэдис Найт\", \"Дайана Росс\"],
  \"Which singer recorded 'Killing Me Softly with His Song'?\", \"Roberta Flack\", [\"Aretha Franklin\", \"Gladys Knight\", \"Diana Ross\"],
  \"Песня — о Дон Маклине (American Pie). Флэк — 4 Грэмми. The Fugees сделали кавер в 1996-м.\", \"The song is about Don McLean. Flack won 4 Grammys. The Fugees covered it in 1996.\")

# ─── DON MCLEAN ───
q(336, 3, \"Какой певец записал «American Pie» — 8-минутную эпопею о гибели Бадди Холли?\", \"Дон Маклин\", [\"Боб Дилан\", \"Гордон Лайтфут\", \"Джим Кроче\"],
  \"Which singer recorded 'American Pie', an 8-minute epic about Buddy Holly's death?\", \"Don McLean\", [\"Bob Dylan\", \"Gordon Lightfoot\", \"Jim Croce\"],
  \"American Pie (1971) — аллегория истории рока. «The Day the Music Died» — 3 февраля 1959 года.\", \"American Pie is a rock history allegory. 'The Day the Music Died' — Feb 3, 1959.\")

# ─── HARRY NILSSON ───
q(337, 3, \"Какой певец записал «Without You» (кавер Badfinger) и «Everybody's Talkin'»?\", \"Гарри Нилссон\", [\"Дон Маклин\", \"Джим Кроче\", \"Кэт Стивенс\"],
  \"Which singer recorded 'Without You' (Badfinger cover) and 'Everybody's Talkin''?\", \"Harry Nilsson\", [\"Don McLean\", \"Jim Croce\", \"Cat Stevens\"],
  \"Нилссон — «Битл с лучшим голосом». The Beatles обожали его. Умер в 52 от инфаркта.\", \"Nilsson — 'the Beatle with the best voice.' The Beatles adored him. Died at 52 of a heart attack.\")

# ─── BADFINGER ───
q(338, 4, \"Какая группа записала «Without You» и «No Matter What», все члены трагически погибли?\", \"Badfinger\", [\"The Raspberries\", \"Big Star\", \"The Left Banke\"],
  \"Which band recorded 'Without You' and 'No Matter What', all members died tragically?\", \"Badfinger\", [\"The Raspberries\", \"Big Star\", \"The Left Banke\"],
  \"Badfinger — протеже The Beatles. Два гитариста покончили с собой. Проклятие группы преследует их.\", \"Badfinger were Beatles proteges. Two guitarists took their own lives. A cursed band.\")

# ─── BIG STAR ───
q(339, 4, \"Какая группа записала «September Gurls» и «Thirteen», став культовой спустя годы?\", \"Big Star\", [\"Badfinger\", \"The Raspberries\", \"The Knack\"],
  \"Which band recorded 'September Gurls' and 'Thirteen', becoming cult classics?\", \"Big Star\", [\"Badfinger\", \"The Raspberries\", \"The Knack\"],
  \"Big Star Алекса Чилтона — кумир инди-рокеров. Не продавались в 70-х, повлияли на REM и The Replacements.\", \"Chilton's Big Star were indie darlings. Didn't sell in the 70s, influenced REM and The Replacements.\")

# ─── THE RASPBERRY ───
q(340, 4, \"Какая поп-рок группа записала «Go All the Way» и носила клёши?\", \"The Raspberries\", [\"Big Star\", \"Badfinger\", \"The Turtles\"],
  \"Which pop-rock band recorded 'Go All the Way' and wore flared pants?\", \"The Raspberries\", [\"Big Star\", \"Badfinger\", \"The Turtles\"],
  \"Эрик Кармен — фронтмен. Go All the Way — №1 в 1972-м, позже в саундтреке Almost Famous.\", \"Carmen was frontman. Go All the Way hit No. 1 in 1972, later in Almost Famous.\")

# ─── TODD RUNDGREN ───
q(341, 4, \"Какой музыкант записал сольный альбом «Something/Anything?» — 20 песен за 2 недели?\", \"Тодд Рандгрен\", [\"Пол Маккартни\", \"Брайан Уилсон\", \"Джефф Линн\"],
  \"Which musician recorded 'Something/Anything?' — 20 songs in 2 weeks?\", \"Todd Rundgren\", [\"Paul McCartney\", \"Brian Wilson\", \"Jeff Lynne\"],
  \"Рандгрен — продюсер и мультиинструменталист. Hello It's Me — его хит.\", \"Rundgren is a producer and multi-instrumentalist. Hello It's Me is his hit.\")

# ─── JEFF BECK ───
q(342, 4, \"Какой гитарист не поёт, но считается гитаристом гитаристов?\", \"Джефф Бек\", [\"Эрик Клэптон\", \"Джимми Пейдж\", \"Марк Нопфлер\"],
  \"Which guitarist doesn't sing but is called the guitarist's guitarist?\", \"Jeff Beck\", [\"Eric Clapton\", \"Jimmy Page\", \"Mark Knopfler\"],
  \"Бек — 8 Грэмми. Играл в Yardbirds. Использует тремоло-ручку как голос.\", \"Beck has 8 Grammys. Played in the Yardbirds. Uses his tremolo arm as a voice.\")

# ─── RITCHIE BLACKMORE ───
q(343, 4, \"Какой гитарист Deep Purple играл на гитаре с вырезом и носил чёрную шляпу?\", \"Ричи Блэкмор\", [\"Джефф Бек\", \"Тони Айомми\", \"Джимми Пейдж\"],
  \"Which Deep Purple guitarist played a scalloped-fretboard guitar and wore a black hat?\", \"Ritchie Blackmore\", [\"Jeff Beck\", \"Tony Iommi\", \"Jimmy Page\"],
  \"Блэкмор заказал гитару Fender с уникальным вырезанным грифом для лёгкости бендов.\", \"Blackmore ordered a Fender with scalloped fretboard for easier string bending.\")

# ─── RANDY RHOADS ───
q(344, 4, \"Какой неоклассический гитарист играл с Оззи и погиб в авиакатастрофе в 25 лет?\", \"Рэнди Роудс\", [\"Эдди Ван Хален\", \"Джон Петруччи\", \"Стив Вай\"],
  \"Which neoclassical guitarist played with Ozzy and died in a plane crash at 25?\", \"Randy Rhoads\", [\"Eddie Van Halen\", \"John Petrucci\", \"Steve Vai\"],
  \"Роудс — из Quiet Riot. Обучался классике. Погиб, когда самолёт врезался в автобус.\", \"Rhoads was from Quiet Riot. Classically trained. Died when a plane hit their tour bus.\")

# ─── FRANK ZAPPA ───
q(345, 3, \"Какой музыкант, не игравший с хитами, выпустил 100 альбомов и смешивал джаз с роком?\", \"Фрэнк Заппа\", [\"Тодд Рандгрен\", \"Капитан Бифхарт\", \"Сан Ра\"],
  \"Which musician with no hit singles released 100 albums blending jazz with rock?\", \"Frank Zappa\", [\"Todd Rundgren\", \"Captain Beefheart\", \"Sun Ra\"],
  \"Заппа — композитор, гитарист, сатирик. Mothers of Invention. Don't Eat the Yellow Snow.\", \"Zappa was a composer, guitarist, satirist. Mothers of Invention.\")

# ─── CAPTAIN BEEFHEART ───
q(346, 4, \"Какой экспериментальный музыкант записал «Safe as Milk» и «Trout Mask Replica»?\", \"Капитан Бифхарт\", [\"Фрэнк Заппа\", \"Сан Ра\", \"Брайан Ино\"],
  \"Which experimental musician recorded 'Safe as Milk' and 'Trout Mask Replica'?\", \"Captain Beefheart\", [\"Frank Zappa\", \"Sun Ra\", \"Brian Eno\"],
  \"Бифхарт — Ван Влит. Trout Mask Replica — атональный блюз, записан в 8 часов под гипнозом.\", \"Beefheart — Van Vliet. Trout Mask Replica is atonal blues recorded in 8 hours under hypnosis.\")

# ─── BRIAN ENO ───
q(347, 4, \"Какой музыкант из Roxy Music стал отцом эмбиента и продюсировал U2?\", \"Брайан Ино\", [\"Фрэнк Заппа\", \"Тодд Рандгрен\", \"Куинси Джонс\"],
  \"Which Roxy Music member became the father of ambient and produced U2?\", \"Brian Eno\", [\"Frank Zappa\", \"Todd Rundgren\", \"Quincy Jones\"],
  \"Ино — создатель эмбиент-музыки (Music for Airports). Продюсировал U2, Coldplay, Bowie.\", \"Eno coined ambient music with Music for Airports. Produced U2, Coldplay, Bowie.\")

# ─── ROBERT FRIPP ───
q(348, 4, \"Какой гитарист King Crimson изобрёл Frippertronics — бесконечные гитарные петли?\", \"Роберт Фрипп\", [\"Брайан Ино\", \"Фрэнк Заппа\", \"Алан Холдсуорт\"],
  \"Which King Crimson guitarist invented Frippertronics — infinite guitar loops?\", \"Robert Fripp\", [\"Brian Eno\", \"Frank Zappa\", \"Allan Holdsworth\"],
  \"Фрипп использует 2 магнитофона для создания бесконечного звукового слоя. Техника влияла на эмбиент и пост-рок.\", \"Fripp uses two tape machines to create infinite sound layers. Influenced ambient and post-rock.\")

# ─── MIKE OLDFIELD ───
q(349, 4, \"Какой мультиинструменталист записал «Tubular Bells» — тему из «Изгоняющего дьявола»?\", \"Майк Олдфилд\", [\"Вангелис\", \"Жан-Мишель Жарр\", \"Клаус Шульце\"],
  \"Which multi-instrumentalist recorded 'Tubular Bells' — The Exorcist theme?\", \"Mike Oldfield\", [\"Vangelis\", \"Jean-Michel Jarre\", \"Klaus Schulze\"],
  \"Олдфилд в 17 лет записал Tubular Bells, играя на 15 инст��ументах. Альбом — 15 млн копий.\", \"Oldfield recorded Tubular Bells at 17 playing 15 instruments. 15M copies sold.\")

# ─── VAN MORRISON ───
q(350, 3, \"Какой ирландский певец записал «Moondance» и «Brown Eyed Girl»?\", \"Ван Моррисон\", [\"Боб Дилан\", \"Кэт Стивенс\", \"Джони Митчелл\"],
  \"Which Irish singer recorded 'Moondance' and 'Brown Eyed Girl'?\", \"Van Morrison\", [\"Bob Dylan\", \"Cat Stevens\", \"Joni Mitchell\"],
  \"Morrison — поэт ирландского рока. Brown Eyed Girl написана за 15 минут.\", \"Morrison is a poet of Irish rock. Brown Eyed Girl was written in 15 minutes.\")

# ─── PAUL MCCARTNEY (solo) ───
q(351, 2, \"Какой сольный альбом Маккартни 1971 года содержит заглавную песню, посвящённую матери?\", \"Ram\", [\"McCartney\", \"Band on the Run\", \"Flowers in the Dirt\"],
  \"Which 1971 McCartney solo album's title track is dedicated to his mother?\", \"Ram\", [\"McCartney\", \"Band on the Run\", \"Flowers in the Dirt\"],
  \"Ram — совместный с Линдой. Uncle Albert/Admiral Halsey — №1 в США.\", \"Ram was co-credited to Linda. Uncle Albert/Admiral Halsey hit No. 1 in the US.\")

# ─── JOHN LENNON ───
q(352, 1, \"Какая песня Джона Леннона стала гимном мира: «All we are saying is give peace a chance»?\", \"Give Peace a Chance\", [\"Imagine\", \"Happy Xmas (War Is Over)\", \"Power to the People\"],
  \"Which John Lennon song became a peace anthem: 'All we are saying is give peace a chance'?\", \"Give Peace a Chance\", [\"Imagine\", \"Happy Xmas (War Is Over)\", \"Power to the People\"],
  \"Записана в Монреале во время Bed-In. Йоко Оно пела подушку. Стала гимном антивоенного движения.\", \"Recorded in Montreal during a Bed-In. Yoko Ono sang from a pillow case. Became the anti-war anthem.\")
q(353, 1, \"Какая песня Леннона 1971 года мечтает о мире без религии и границ?\", \"Imagine\", [\"Give Peace a Chance\", \"Jealous Guy\", \"Happy Xmas\"],
  \"Which 1971 Lennon song dreams of a world without religion and borders?\", \"Imagine\", [\"Give Peace a Chance\", \"Jealous Guy\", \"Happy Xmas\"],
  \"Imagine — самая исполняемая песня на похоронах. Леннон назвал её «рабочей песней для мира».\", \"Imagine is the most played funeral song. Lennon called it 'working-class song about peace.'\")
q(354, 2, \"Где был убит Джон Леннон 8 декабря 1980 года?\", \"Нью-Йорк, у входа в Dakota Building\", [\"Лос-Анджелес, Capitol Records\", \"Лондон, Abbey Road\", \"Гавайи\"],
  \"Where was John Lennon killed on December 8, 1980?\", \"NYC, outside the Dakota Building\", [\"Los Angeles, Capitol Records\", \"London, Abbey Road\", \"Hawaii\"],
  \"Марк Чепмен выстрелил 5 раз в спину. Мир потерял одного из величайших музыкантов.\", \"Mark Chapman shot Lennon 5 times in the back. The world lost one of its greatest musicians.\")

# ─── GEORGE HARRISON II ───
q(355, 3, \"Какую супергруппу собрал Джордж Харрисон с Орбисоном, Диланом, Петти и Линном?\", \"Traveling Wilburys\", [\"The Concert for Bangladesh\", \"The Beatles\", \"The Supernaturals\"],
  \"Which supergroup did Harrison form with Orbison, Dylan, Petty and Lynne?\", \"Traveling Wilburys\", [\"The Concert for Bangladesh\", \"The Beatles\", \"The Supernaturals\"],
  \"Traveling Wilburys (1988) — случайно собрались за обедом. Handle with Care — их первый хит.\", \"Traveling Wilburys formed over lunch. Handle with Care was their first hit.\")

# ─── RINGO STARR ───
q(356, 3, \"Какой сольный хит Ринго Старра 1973 года стал его единственным №1?\", \"Photograph\", [\"It Don't Come Easy\", \"You're Sixteen\", \"Back Off Boogaloo\"],
  \"Which 1973 Ringo Starr solo hit became his only No. 1?\", \"Photograph\", [\"It Don't Come Easy\", \"You're Sixteen\", \"Back Off Boogaloo\"],
  \"Photograph написана с Харрисоном. Ринго — единственный битл, повторивший успех с чартами.\", \"Photograph was co-written with Harrison. Ringo is the only Beatle with chart repeats.\")

# ─── PINK FLOYD III ───
q(357, 3, \"Какой альбом Pink Floyd 1983 года — последний с Уотерсом, посвящён войне?\", \"The Final Cut\", [\"The Wall\", \"Animals\", \"A Momentary Lapse of Reason\"],
  \"Which 1983 Pink Floyd album was the last with Waters, about war?\", \"The Final Cut\", [\"The Wall\", \"Animals\", \"A Momentary Lapse of Reason\"],
  \"The Final Cut — мини-опера о Фолклендской войне. Уотерс сказал: «Это похороны The Wall».\", \"The Final Cut is a mini-opera about the Falklands War. Waters called it 'The Wall's funeral.'\")

# ─── ROGER WATERS ───
q(358, 4, \"Какой сольный альбом Уотерса — антивоенная опера с оркестром?\", \"The Pros and Cons of Hitch Hiking\", [\"Amused to Death\", \"Radio K.A.O.S.\", \"Ça Ira\"],
  \"Which Waters solo album is an anti-war opera with orchestra?\", \"The Pros and Cons of Hitch Hiking\", [\"Amused to Death\", \"Radio K.A.O.S.\", \"Ça Ira\"],
  \"Уотерс ненавидит войну. The Wall — тоже антивоенный. Он требует прекратить палестино-израильский конфликт.\", \"Waters hates war. The Wall is also anti-war. He advocates for Palestinian rights.\")

# ─── DAVID GILMOUR ───
q(359, 3, \"Какой сольный альбом Гилмора 2024 года содержит песни о пандемии?\", \"Luck and Strange\", [\"Rattle That Lock\", \"On an Island\", \"David Gilmour\"],
  \"Which 2024 Gilmour solo album contains songs about the pandemic?\", \"Luck and Strange\", [\"Rattle That Lock\", \"On an Island\", \"David Gilmour\"],
  \"Гилмору 78 лет, но его соло не теряют силу. Luck and Strange — размышления о жизни и смерти.\", \"Gilmour is 78 but his solos retain power. Luck and Strange reflects on life and death.\")

# ─── NICK MASON ───
q(360, 4, \"Какой ударник Pink Floyd напи��ал книгу «Inside Out: A Personal History of Pink Floyd»?\", \"Ник Мейсон\", [\"Роджер Уотерс\", \"Дэвид Гилмор\", \"Ричард Райт\"],
  \"Which Pink Floyd drummer wrote 'Inside Out: A Personal History of Pink Floyd'?\", \"Nick Mason\", [\"Roger Waters\", \"David Gilmour\", \"Richard Wright\"],
  \"Мейсон — единственный участник, игравший в каждом альбоме Floyd. Его книга — лучшие мемуары группы.\", \"Mason played on every Floyd album. His book is the band's best memoir.\")

# ─── SYD BARRETT ───
q(361, 4, \"Какой основатель Pink Floyd сошёл с ума от ЛСД и выпустил 2 сольных альбома?\", \"Сид Барретт\", [\"Роджер Уотерс\", \"Дэвид Гилмор\", \"Ник Мейсон\"],
  \"Which Pink Floyd founder went mad on LSD and released 2 solo albums?\", \"Syd Barrett\", [\"Roger Waters\", \"David Gilmour\", \"Nick Mason\"],
  \"Барретт покинул группу в 1968-м. После 30 лет затворничества умер от рака поджелудочной в 2006-м.\", \"Barrett left in 1968. After 30 years of seclusion, he died of pancreatic cancer in 2006.\")

# ─── JEFF BUCKLEY ───
q(362, 3, \"Какой певец записал кавер «Hallelujah» и утонул в 30 лет?\", \"Джефф Бакли\", [\"Леонард Коэн\", \"Джефф Бек\", \"Джон Фогерти\"],
  \"Which singer recorded 'Hallelujah' and drowned at 30?\", \"Jeff Buckley\", [\"Leonard Cohen\", \"Jeff Beck\", \"John Fogerty\"],
  \"Бакли утонул в реке Миссисипи во время купания в одежде. Grace (1994) — его единственный завершённый альбом.\", \"Buckley drowned in the Mississippi while swimming fully clothed. Grace is his only complete album.\")
q(363, 3, \"Какой альбом Джеффа Бакли 1994 года вошёл в список величайших альбомов всех времён?\", \"Grace\", [\"Sketches for My Sweetheart\", \"Live at Sin-é\", \"The Grace EP\"],
  \"Which 1994 Jeff Buckley album is listed among the greatest of all time?\", \"Grace\", [\"Sketches for My Sweetheart\", \"Live at Sin-é\", \"The Grace EP\"],
  \"Grace — визитка Бакли. Вокал от шёпота до рёва. Last Goodbye — хит.\", \"Grace is Buckley's calling card. Vocals from whisper to roar.\")

# ─── NICK DRAKE ───
q(364, 4, \"Какой британский фолк-певец записал «Pink Moon» и умер в 26 лет от антидепрессантов?\", \"Ник Дрейк\", [\"Джон Мартин\", \"Рой Харпер\", \"Берт Джанш\"],
  \"Which British folk singer recorded 'Pink Moon' and died at 26 from antidepressants?\", \"Nick Drake\", [\"John Martyn\", \"Roy Harper\", \"Bert Jansch\"],
  \"Дрейк при жизни продал 4000 копий. Стал культовым после рекламы Volkswagen в 1999-м.\", \"Drake sold 4000 copies in his lifetime. Became cult after a 1999 VW ad.\")

# ─── ELLIOTT SMITH ───
q(365, 4, \"Какой певец записал «Miss Misery» для саундтрека «Умница Уилл Хантинг»?\", \"Эллиотт Смит\", [\"Ник Дрейк\", \"Джефф Бакли\", \"Конор Оберст\"],
  \"Which singer recorded 'Miss Misery' for the Good Will Hunting soundtrack?\", \"Elliott Smith\", [\"Nick Drake\", \"Jeff Buckley\", \"Conor Oberst\"],
  \"Смит номинировался на Оскар. Он боролся с депрессией и умер при загадочных обстоятельствах от ножевых ранений.\", \"Smith was Oscar-nominated. He battled depression and died mysteriously from knife wounds.\")

# ─── THE SMITHS (II) ───
q(366, 2, \"Какой альбом The Smiths открывается строчкой «I am the son and the heir»?\", \"The Queen Is Dead\", [\"Meat Is Murder\", \"Strangeways Here We Come\", \"Hatful of Hollow\"],
  \"Which The Smiths album opens with 'I am the son and the heir'?\", \"The Queen Is Dead\", [\"Meat Is Murder\", \"Strangeways Here We Come\", \"Hatful of Hollow\"],
  \"Третий альбом. There Is a Light That Never Goes Out — их лучшая песня.\", \"Third album. There Is a Light That Never Goes Out is their best song.\")

# ─── NEW MODEL ARMY ───
q(367, 4, \"Какая британская политик��-рок группа поёт о войне, капитализме и анархии?\", \"New Model Army\", [\"The Levellers\", \"The Alarm\", \"The Men They Couldn't Hang\"],
  \"Which British political rock band sings about war, capitalism and anarchy?\", \"New Model Army\", [\"The Levellers\", \"The Alarm\", \"The Men They Couldn't Hang\"],
  \"Джастин Салливан — фронтмен. Vagabonds (1990) — их классика.\", \"Sullivan is frontman. Vagabonds is their classic.\")

# ─── THE LEVELLERS ───
q(368, 4, \"Какая британская группа смешала панк с фолком и записала «One Way»?\", \"The Levellers\", [\"New Model Army\", \"The Prodigy\", \"Oasis\"],
  \"Which British band mixed punk with folk and recorded 'One Way'?\", \"The Levellers\", [\"New Model Army\", \"The Prodigy\", \"Oasis\"],
  \"The Levellers — 5 участников со скрипкой и электрогитарами. Levelling the Land (1991) — их прорыв.\", \"The Levellers play punk-folk with violin and electric guitars.\")

# ─── THE CURE (III) ───
q(369, 1, \"Какой поп-хит The Cure 1992 года стал их самым коммерчески успешным?\", \"Friday I'm in Love\", [\"Lovesong\", \"Just Like Heaven\", \"Boys Don't Cry\"],
  \"Which 1992 Cure pop hit became their most commercially successful?\", \"Friday I'm in Love\", [\"Lovesong\", \"Just Like Heaven\", \"Boys Don't Cry\"],
  \"Friday I'm in Love — №1 в Modern Rock Tracks. Смит написал её как простую поп-песню.\", \"Friday I'm in Love topped Modern Rock Tracks. Smith wrote it as a simple pop song.\")

# ─── DEPECHE MODE ───
q(370, 2, \"Какая британская группа из Бэзилдона записала «Personal Jesus» и «Enjoy the Silence»?\", \"Depeche Mode\", [\"New Order\", \"Pet Shop Boys\", \"The Human League\"],
  \"Which Basildon band recorded 'Personal Jesus' and 'Enjoy the Silence'?\", \"Depeche Mode\", [\"New Order\", \"Pet Shop Boys\", \"The Human League\"],
  \"Depeche Mode — пионеры синт-рока. Violator (1990) — 7 млн копий.\", \"Depeche Mode are synth-rock pioneers. Violator sold 7 million.\")
q(371, 3, \"Какой солист Depeche Mode пил Jack Daniels, нюхал кокаин на сцене и пережил клиническую смерть?\", \"Дэйв Гаан\", [\"Мартин Гор\", \"Энди Флетчер\", \"Алан Уайлдер\"],
  \"Which Depeche Mode vocalist drank Jack Daniels, snorted coke on stage and survived clinical death?\", \"Dave Gahan\", [\"Martin Gore\", \"Andy Fletcher\", \"Alan Wilder\"],
  \"Гаан умер на 2 минуты в 1996-м от передозировки, но выжил. После завязал с наркотиками.\", \"Gahan died for 2 minutes from an OD in 1996 but survived. He quit drugs afterwards.\")
q(372, 3, \"Какой гитарист Depeche Mode пишет все песни группы?\", \"Мартин Гор\", [\"Дэйв Гаан\", \"Энди Флетчер\", \"Алан Уайлдер\"],
  \"Which Depeche Mode guitarist writes all the band's songs?\", \"Martin Gore\", [\"Dave Gahan\", \"Andy Fletcher\", \"Alan Wilder\"],
  \"Гор написал Personal Jesus, Enjoy the Silence, Every You Every Me. Гаан поёт, Гор пишет.\", \"Gore wrote Personal Jesus, Enjoy the Silence. Gahan sings, Gore writes.\")

# ─── NEW ORDER ───
q(373, 3, \"Какая группа, образованная после смерти Иана Кёртиса, записала «Blue Monday»?\", \"New Order\", [\"Joy Division\", \"The Human League\", \"Orchestral Manoeuvres in the Dark\"],
  \"Which band formed after Ian Curtis's death recorded 'Blue Monday'?\", \"New Order\", [\"Joy Division\", \"The Human League\", \"Orchestral Manoeuvres in the Dark\"],
  \"Бернард Самнер (гитара), Питер Хук (бас), Стивен Моррис (барабаны). Blue Monday — самый продаваемый 12-дюймовый сингл.\", \"Sumner, Hook, Morris. Blue Monday is the best-selling 12-inch single.\")

# ─── THE HUMAN LEAGUE ───
q(374, 2, \"Какая группа записала «Don't You Want Me» — №1 1981 года?\", \"The Human League\", [\"Depeche Mode\", \"New Order\", \"Pet Shop Boys\"],
  \"Which band recorded 'Don't You Want Me', a 1981 No. 1?\", \"The Human League\", [\"Depeche Mode\", \"New Order\", \"Pet Shop Boys\"],
  \"Вокалистки Сьюзен Энн Салли и Джоан Катер�лл. Филип Оки — фронтмен.\", \"Solo vocalists Sulley and Catherall. Oakey is frontman.\")

# ─── PET SHOP BOYS ───
q(375, 2, \"Какой дуэт записал «West End Girls» и «It's a Sin»?\", \"Pet Shop Boys\", [\"Depeche Mode\", \"The Human League\", \"Erasure\"],
  \"Which duo recorded 'West End Girls' and 'It's a Sin'?\", \"Pet Shop Boys\", [\"Depeche Mode\", \"The Human League\", \"Erasure\"],
  \"Нил Теннант (вокал) и Крис Лоу (синтезатор). Самый успешный дуэт UK: 22 хита в топ-10.\", \"Tennant (vocals) and Lowe (synth). UK's most successful duo: 22 top-10 hits.\")

# ─── ERASURE ───
q(376, 3, \"Какой дуэт записал «A Little Respect»?\", \"Erasure\", [\"Pet Shop Boys\", \"Yazoo\", \"The Human League\"],
  \"Which duo recorded 'A Little Respect'?\", \"Erasure\", [\"Pet Shop Boys\", \"Yazoo\", \"The Human League\"],
  \"Энди Белл (вокал) и Винс Кларк (синтезатор). Кларк — участник Depeche Mode и Yazoo.\", \"Bell (vocals) and Clarke (synth). Clarke was in Depeche Mode and Yazoo.\")

# ─── YAZOO ───
q(377, 4, \"Какой дуэт записал «Only You» и «Don't Go»?\", \"Yazoo\", [\"Erasure\", \"Pet Shop Boys\", \"Depeche Mode\"],
  \"Which duo recorded 'Only You' and 'Don't Go'?\", \"Yazoo\", [\"Erasure\", \"Pet Shop Boys\", \"Depeche Mode\"],
  \"Алисон Мойе (вокал) и Винс Кларк (синтезатор). Распались после одного альбома.\", \"Moyet (vocals) and Clarke (synth). Broke up after one album.\")

# ─── MASSIVE ATTACK ───
q(378, 4, \"Какая группа из Бристоля создала трип-хоп с альбомом «Blue Lines»?\", \"Massive Attack\", [\"Portishead\", \"Tricky\", \"Morcheeba\"],
  \"Which Bristol band created trip-hop with 'Blue Lines'?\", \"Massive Attack\", [\"Portishead\", \"Tricky\", \"Morcheeba\"],
  \"Blue Lines (1991) — первый трип-хоп альбом. Unfinished Sympathy — гимн.\", \"Blue Lines is the first trip-hop album. Unfinished Symphony is an anthem.\")

# ─── PORTISHEAD ───
q(379, 4, \"Какая группа записала «Glory Box» — смесь трип-хопа с оркестром?\", \"Portishead\", [\"Massive Attack\", \"Tricky\", \"Morcheeba\"],
  \"Which band recorded 'Glory Box', mixing trip-hop with orchestra?\", \"Portishead\", [\"Massive Attack\", \"Tricky\", \"Morcheeba\"],
  \"Бет Гиббонс — вокал. Dummy (1994) — культовый трип-хоп.\", \"Gibbons — vocalist. Dummy is a cult trip-hop classic.\")

# ─── RADIOHEAD (II) ───
q(380, 2, \"Какой альбом Radiohead 1997 года — концептуальный о технологиях и отчуждении?\", \"OK Computer\", [\"Kid A\", \"The Bends\", \"Hail to the Thief\"],
  \"Which 1997 Radiohead album is conceptual about technology and alienation?\", \"OK Computer\", [\"Kid A\", \"The Bends\", \"Hail to the Thief\"],
  \"OK Computer — 3 части. Paranoid Android, Karma Police. Rolling Stone назвал его величайшим альбомом 90-х.\", \"OK Computer has 3 movements. Rolling Stone named it the greatest 90s album.\")
q(381, 1, \"Какой альбом Radiohead 2000 года отказался от гитар в пользу электроники?\", \"Kid A\", [\"Amnesiac\", \"In Rainbows\", \"The King of Limbs\"],
  \"Which 2000 Radiohead album abandoned guitars for electronics?\", \"Kid A\", [\"Amnesiac\", \"In Rainbows\", \"The King of Limbs\"],
  \"Kid A — сломанный радио-вокал, синтезаторы, джазовые барабаны. Грэмми за лучший альтернативный альбом.\", \"Kid A — broken radio vocals, synths, jazz drums. Grammy for Best Alternative Album.\")

# ─── THOM YORKE ───
q(382, 3, \"Какой сольный проект Тома Йорка называется как совместное имя с Найджелом Годричем?\", \"The Smile\", [\"Atoms for Peace\", \"Thom Yorke\", \"Everything\"],
  \"Which Thom Yorke side project is named like he and Nigel Godrich?\", \"The Smile\", [\"Atoms for Peace\", \"Thom Yorke\", \"Everything\"],
  \"The Smile — Йорк, Гринвуд, Скиннер. A Light for Attracting Attention (2022).\", \"The Smile — Yorke, Greenwood, Skinner. A Light for Attracting Attention (2022).\")

# ─── MUSE (II) ───
q(383, 2, \"Какой альбом Muse 2018 года — антиутопия о тоталитарном ИИ?\", \"Simulation Theory\", [\"Drones\", \"The 2nd Law\", \"Black Holes and Revelations\"],
  \"Which 2018 Muse album is a dystopia about a totalitarian AI?\", \"Simulation Theory\", [\"Drones\", \"The 2nd Law\", \"Black Holes and Revelations\"],
  \"Simulation Theory — неон, 80-е, ретро-футуризм. Something Human — разрыв с туровым графиком.\", \"Simulation Theory — neon, 80s, retro-futurism.\")

# ─── THE 1975 ───
q(384, 3, \"Какая британская группа с Мэтти Хили записала «The Sound» и «Chocolate»?\", \"The 1975\", [\"Bastille\", \"Two Door Cinema Club\", \"The Wombats\"],
  \"Which British band with Matty Healy recorded 'The Sound' and 'Chocolate'?\", \"The 1975\", [\"Bastille\", \"Two Door Cinema Club\", \"The Wombats\"],
  \"The 1975 — альбомы с чёрно-белой эстетикой. Хили известен провокационными заявлениями.\", \"The 1975 have black-and-white aesthetics. Healy known for provocative statements.\")

# ─── BASTILLE ───
q(385, 3, \"Какая британская группа с Дэном Смитом записала «Pompeii»?\", \"Bastille\", [\"The 1975\", \"Two Door Cinema Club\", \"London Grammar\"],
  \"Which British band with Dan Smith recorded 'Pompeii'?\", \"Bastille\", [\"The 1975\", \"Two Door Cinema Club\", \"London Grammar\"],
  \"Pompeii — о извержении Везувия. Bad Blood (2013) — 4 млн копий.\", \"Pompeii is about Vesuvius eruption. Bad Blood sold 4 million.\")

# ─── TWO DOOR CINEMA CLUB ───
q(386, 3, \"Какая ирландская инди-группа записала «What You Know» и «Sun»?\", \"Two Door Cinema Club\", [\"Bastille\", \"The Wombats\", \"Foals\"],
  \"Which Irish indie band recorded 'What You Know' and 'Sun'?\", \"Two Door Cinema Club\", [\"Bastille\", \"The Wombats\", \"Foals\"],
  \"Трио из Бангора. Tourist History (2010) — танцевальный инди-рок.\", \"Trio from Bangor. Tourist History is danceable indie rock.\")

# ─── FOALS ───
q(387, 4, \"Какая британская группа записала «Spanish Sahara» — культовую песню для Life is Strange?\", \"Foals\", [\"Two Door Cinema Club\", \"The Wombats\", \"Bastille\"],
  \"Which British band recorded 'Spanish Sahara', cult song from Life is Strange?\", \"Foals\", [\"Two Door Cinema Club\", \"The Wombats\", \"Bastille\"],
  \"Spanish Sahara — драм-машина, крещендо. Total Life Forever (2010) — их прорыв.\", \"Spanish Sahara has a drum machine crescendo. Total Life Forever is their breakthrough.\")

# ─── ALVVAYS ───
q(388, 4, \"Какая канадская инди-группа записала «Dreams Tonite» и «Archie, Marry Me»?\", \"Alvvays\", [\"Best Coast\", \"Snail Mail\", \"Beach House\"],
  \"Which Canadian indie band recorded 'Dreams Tonite' and 'Archie, Marry Me'?\", \"Alvvays\", [\"Best Coast\", \"Snail Mail\", \"Beach House\"],
  \"Молли Рэнкин — вокалистка. Alvvays (2014) — альбом с дрим-попом и шипящим вокалом.\", \"Rankin — vocalist. Debut is dream-pop with hissing vocals.\")

# ─── BEACH HOUSE ───
q(389, 4, \"Какой дуэт из Балтимора записал «Space Song» — мечтательный дрим-поп?\", \"Beach House\", [\"Alvvays\", \"Best Coast\", \"Washed Out\"],
  \"Which Baltimore duo recorded 'Space Song', a dreamy dream-pop track?\", \"Beach House\", [\"Alvvays\", \"Best Coast\", \"Washed Out\"],
  \"Виктория Легран (вокал) и Алекс Скалли (гитара). Depression Cherry (2015) — их пик.\", \"Legrand (vocals) and Scally (guitar). Depression Cherry is their peak.\")

# ─── MAC DEMARCO ───
q(390, 4, \"Какой канадский музыкант записал «Chamber of Reflection» — соул с джазом и lo-fi?\", \"Мак Демарко\", [\"Tame Impala\", \"Unknown Mortal Orchestra\", \"King Gizzard\"],
  \"Which Canadian musician recorded 'Chamber of Reflection' — soul-jazz-lo-fi?\", \"Mac DeMarco\", [\"Tame Impala\", \"Unknown Mortal Orchestra\", \"King Gizzard\"],
  \"Демарко — король slacker-рока. Salad Days (2014) — альбом взросления.\", \"DeMarco is the king of slacker rock. Salad Days has songs about growing up.\")

# ─── TAME IMPALA ───
q(391, 2, \"Какой австралийский проект Кевина Парке��а записал «The Less I Know the Better»?\", \"Tame Impala\", [\"Pond\", \"GUM\", \"Unknown Mortal Orchestra\"],
  \"Which Australian Kevin Parker project recorded 'The Less I Know the Better'?\", \"Tame Impala\", [\"Pond\", \"GUM\", \"Unknown Mortal Orchestra\"],
  \"Паркер — од��н человек, играющий все инструменты. Currents (2015) — психоделический поп.\", \"Parker plays all instruments alone. Currents is psychedelic pop.\")

# ─── KING GIZZARD ───
q(392, 4, \"Какая австралийская группа выпускает 5 альбомов в год и играет метал, джаз, микротональный рок?\", \"King Gizzard & the Lizard Wizard\", [\"Tame Impala\", \"Pond\", \"Unknown Mortal Orchestra\"],
  \"Which Australian band releases 5 albums a year and plays metal, jazz, microtonal rock?\", \"King Gizzard & the Lizard Wizard\", [\"Tame Impala\", \"Pond\", \"Unknown Mortal Orchestra\"],
  \"Stu Mackenzie — фронтмен. 7 участников. Nonagon Infinity — бесконечная петля.\", \"Mackenzie is frontman. 7 members. Nonagon Infinity is an infinite loop.\")

# ─── MGMT ───
q(393, 3, \"Какой дуэт записал «Kids» и «Electric Feel» — два гимна 2008 года?\", \"MGMT\", [\"Empire of the Sun\", \"Passion Pit\", \"Foster the People\"],
  \"Which duo recorded 'Kids' and 'Electric Feel', two 2008 anthems?\", \"MGMT\", [\"Empire of the Sun\", \"Passion Pit\", \"Foster the People\"],
  \"Эндрю Ванвингарден и Бен Голдвассер. Oracular Spectacular (2008) — их прорыв.\", \"VanWyngarden and Goldwasser. Oracular Spectacular is their breakthrough.\")

# ─── EMPIRE OF THE SUN ───
q(394, 3, \"Какой дуэт из Австралии с театральными костюмами записал «Walking on a Dream»?\", \"Empire of the Sun\", [\"MGMT\", \"Passion Pit\", \"Cut Copy\"],
  \"Which Australian duo with theatrical costumes recorded 'Walking on a Dream'?\", \"Empire of the Sun\", [\"MGMT\", \"Passion Pit\", \"Cut Copy\"],
  \"Люк Стил и Ник Литтлмор (из The Sleepy Jackson). Walking on a Dream — №1 в Австралии.\", \"Luke Steele and Nick Littlemore. Walking on a Dream hit No. 1 in Australia.\")

# ─── PASSION PIT ───
q(395, 3, \"Какой проект Майкла Анджелакоса записал «Sleepyhead» с семплом японской песни?\", \"Passion Pit\", [\"MGMT\", \"Foster the People\", \"Crystal Castles\"],
  \"Which Michael Angelakos project recorded 'Sleepyhead' sampling a Japanese song?\", \"Passion Pit\", [\"MGMT\", \"Foster the People\", \"Crystal Castles\"],
  \"Manners (2009) — инди-электроника с фальцетом Анджелакоса и темами биполярного расстройства.\", \"Manners — indie electronica with Angelakos' falsetto about bipolar disorder.\")

# ─── FOSTER THE PEOPLE ───
q(396, 3, \"Какая группа записала «Pumped Up Kicks» — песню о массовом убийце в школе?\", \"Foster the People\", [\"MGMT\", \"Passion Pit\", \"Walk the Moon\"],
  \"Which band recorded 'Pumped Up Kicks', a song about a school shooter?\", \"Foster the People\", [\"MGMT\", \"Passion Pit\", \"Walk the Moon\"],
  \"Марк Фостер написал текст от лица подростка с ружьём. Радио играли, не понимая смысла.\", \"Foster wrote from a teen shooter's perspective. Radio played it oblivious.\")

# ─── FUN. ───
q(397, 3, \"Какая группа записала «We Are Young» — гимн вечеринок 2012 года?\", \"fun.\", [\"Foster the People\", \"Walk the Moon\", \"Imagine Dragons\"],
  \"Which band recorded 'We Are Young', a 2012 party anthem?\", \"fun.\", [\"Foster the People\", \"Walk the Moon\", \"Imagine Dragons\"],
  \"Нейт Ройсс (The Format) и Джек Антонофф (Bleachers). 2 Грэмми за песню года.\", \"Ruess (The Format) and Antonoff (Bleachers). 2 Grammys for Song of the Year.\")

# ─── IMAGINE DRAGONS ───
q(398, 2, \"Какая группа записала «Radioactive» — хит, проведший 87 недель в чартах?\", \"Imagine Dragons\", [\"fun.\", \"Walk the Moon\", \"The Lumineers\"],
  \"Which band recorded 'Radioactive', a hit charting 87 weeks?\", \"Imagine Dragons\", [\"fun.\", \"Walk the Moon\", \"The Lumineers\"],
  \"Дэн Рейнольдс — вокалист. Radioactive — аллюзия на постапокалипсис.\", \"Reynolds is vocalist. Radioactive alludes to a post-apocalyptic world.\")

# ─── WALK THE MOON ───
q(399, 2, \"Какая группа записала «Shut Up and Dance» — заразительный поп-рок 2014 года?\", \"Walk the Moon\", [\"fun.\", \"Foster the People\", \"The 1975\"],
  \"Which band recorded 'Shut Up and Dance', an infectious 2014 pop-rock?\", \"Walk the Moon\", [\"fun.\", \"Foster the People\", \"The 1975\"],
  \"Николас Петрика — вокалист. Песня написана за час.\", \"Petricca is vocalist. Song written in an hour.\")

# ─── THE LUMINEERS ───
q(400, 3, \"Какая фолк-группа из Денвера записала «Ho Hey» с гармониями стомп-футов?\", \"The Lumineers\", [\"Mumford & Sons\", \"Edward Sharpe & the Magnetic Zeros\", \"Of Monsters and Men\"],
  \"Which Denver folk band recorded 'Ho Hey' with stomp-clap harmonies?\", \"The Lumineers\", [\"Mumford & Sons\", \"Edward Sharpe & the Magnetic Zeros\", \"Of Monsters and Men\"],
  \"Wesley Schultz — вокалист. Ho Hey — №1 в Alternative Songs.\", \"Schultz is vocalist. Ho Hey topped Alternative Songs.\")

# ─── MUMFORD & SONS ───
q(401, 2, \"Какая британская группа с банджо записала «I Will Wait» и «Little Lion Man»?\", \"Mumford & Sons\", [\"The Lumineers\", \"The Head and the Heart\", \"Fleet Foxes\"],
  \"Which British banjo-wielding band recorded 'I Will Wait' and 'Little Lion Man'?\", \"Mumford & Sons\", [\"The Lumineers\", \"The Head and the Heart\", \"Fleet Foxes\"],
  \"Маркус Мамфорд — вокалист. Sigh No More (2009) — фолк-рок возрождение.\", \"Mumford is vocalist. Sigh No More revived folk-rock.\")

# ─── FLEET FOXES ───
q(402, 3, \"Какая группа из Сиэтла записала «White Winter Hymnal» — гармоничный фолк-поп?\", \"Fleet Foxes\", [\"Mumford & Sons\", \"The Lumineers\", \"Grizzly Bear\"],
  \"Which Seattle band recorded 'White Winter Hymnal', a harmonic folk-pop?\", \"Fleet Foxes\", [\"Mumford & Sons\", \"The Lumineers\", \"Grizzly Bear\"],
  \"Робин Пекнолд — вокалист. Fleet Foxes (2008) — эпоха возрождения фолка.\", \"Pecknold is vocalist. Debut album revived folk.\")

# ─── OF MONSTERS AND MEN ───
q(403, 3, \"Какая исландская группа записала «Little Talks» с диалогами Нанны и Рагнара?\", \"Of Monsters and Men\", [\"Sigur Rós\", \"Ásgeir\", \"Björk\"],
  \"Which Icelandic band recorded 'Little Talks' with Nanna and Ragnar's dialogue?\", \"Of Monsters and Men\", [\"Sigur Rós\", \"Ásgeir\", \"Björk\"],
  \"Little Talks — об умершем возлюбленном. My Head Is an Animal (2012) — 2 млн копий.\", \"Little Talks is about a deceased lover. My Head Is an Animal sold 2M.\")

# ─── SIGUR RÓS ───
q(404, 4, \"Какая исландская группа поёт на вымышленном языке и записала «Hoppípolla»?\", \"Sigur Rós\", [\"Of Monsters and Men\", \"Björk\", \"Múm\"],
  \"Which Icelandic band sings in a made-up language and recorded 'Hoppípolla'?\", \"Sigur Rós\", [\"Of Monsters and Men\", \"Björk\", \"Múm\"],
  \"Йонси — вокалист c фальцетом. Язык — Hopelandic. Hoppípolla — саундтрек Planet Earth.\", \"Jónsi sings in falsetto in Hopelandic. Hoppípolla is from Planet Earth.\")

# ─── BJÖRK ───
q(405, 3, \"Какая исландская певица записала «Army of Me» — протест против насилия?\", \"Бьорк\", [\"Sigur Rós\", \"Of Monsters and Men\", \"Kælan Mikla\"],
  \"Which Icelandic singer recorded 'Army of Me', a protest against violence?\", \"Björk\", [\"Sigur Rós\", \"Of Monsters and Men\", \"Kælan Mikla\"],
  \"Бьорк — 16 номинаций на Грэмми. Homogenic (1997) — её шедевр с битами и струнными.\", \"Björk has 16 Grammy noms. Homogenic is her masterpiece of beats and strings.\")

# ─── YOKO ONO ───
q(406, 4, \"Какая авангардная художница записала «Walking on Thin Ice» и развалила The Beatles?\", \"Йоко Оно\", [\"Кортни Лав\", \"Синди Шерман\", \"Валери Соланс\"],
  \"Which avant-garde artist recorded 'Walking on Thin Ice' and 'broke up the Beatles'?\", \"Yoko Ono\", [\"Courtney Love\", \"Cindy Sherman\", \"Valerie Solanas\"],
  \"Оно — концептуальная художница. Её присутствие на сессиях Let It Be напрягало участников.\", \"Ono is a conceptual artist. Her presence at Let It Be sessions strained relations.\")

# ─── THE B-52'S ───
q(407, 3, \"Какая группа с причёсками в виде башен и пляжной эстетикой записала «Love Shack»?\", \"The B-52's\", [\"Talking Heads\", \"Devo\", \"The Go-Go's\"],
  \"Which band with beehive hairdos and beach aesthetic recorded 'Love Shack'?\", \"The B-52's\", [\"Talking Heads\", \"Devo\", \"The Go-Go's\"],
  \"Кейт Пирсон и Синди Уилсон — вокалистки. Love Shack — их №1.\", \"Pierson and Wilson are vocalists. Love Shack is their No. 1.\")

# ─── TALKING HEADS ───
q(408, 3, \"Какая нью-йоркская группа с Дэвидом Бирном записала «Once in a Lifetime»?\", \"Talking Heads\", [\"The B-52's\", \"Devo\", \"Blondie\"],
  \"Which NYC band with David Byrne recorded 'Once in a Lifetime'?\", \"Talking Heads\", [\"The B-52's\", \"Devo\", \"Blondie\"],
  \"Бирн — невротический вокал в огромном пиджаке. Remain in Light (1980) — афро-ритмы.\", \"Byrne neurotic vocal in huge suit. Remain in Light uses Afro-rhythms.\")

# ─── DEVO ───
q(409, 4, \"Какая группа в красных конусных шляпах записала «Whip It»?\", \"Devo\", [\"Talking Heads\", \"The B-52's\", \"Oingo Boingo\"],
  \"Which band in red cone hats recorded 'Whip It'?\", \"Devo\", [\"Talking Heads\", \"The B-52's\", \"Oingo Boingo\"],
  \"Devo — концептуальная группа о деэволюции человечества. Whip It — их единственный хит.\", \"Devo is a conceptual band about human devolution. Whip It is their only hit.\")

# ─── BLONDIE ───
q(410, 3, \"Какая нью-йоркская группа с Дебби Харри записала «Heart of Glass»?\", \"Blondie\", [\"Talking Heads\", \"The B-52's\", \"The Go-Go's\"],
  \"Which NYC band with Debbie Harry recorded 'Heart of Glass'?\", \"Blondie\", [\"Talking Heads\", \"The B-52's\", \"The Go-Go's\"],
  \"Дебби Харри — икона стиля. Parallel Lines (1978) — 20 млн копий.\", \"Harry is a style icon. Parallel Lines sold 20M.\")
q(411, 3, \"Какая песня Blondie стала первым синглом №1, содержащим рэп?\", \"Rapture\", [\"Heart of Glass\", \"Call Me\", \"The Tide Is High\"],
  \"Which Blondie song became the first No. 1 single to feature rap?\", \"Rapture\", [\"Heart of Glass\", \"Call Me\", \"The Tide Is High\"],
  \"Дебби Харри читает рэп в Rapture (1981). Grandmaster Flash — фанат.\", \"Harry raps on Rapture. Grandmaster Flash was a fan.\")

# ─── VAMPIRE WEEKEND ───
q(412, 3, \"Какой хит Vampire Weekend 2008 года начинается со звука фортепиано?\", \"Oxford Comma\", [\"A-Punk\", \"Mansard Roof\", \"Who Gives a Hoot\"],
  \"Which 2008 Vampire Weekend hit starts with a piano note?\", \"Oxford Comma\", [\"A-Punk\", \"Mansard Roof\", \"Who Gives a Hoot\"],
  \"Oxford Comma — о том, что серийные з��пятые не важны. Ростам Батманглия — продюсер.\", \"Oxford Comma jokes about the serial comma. Rostam Batmanglij produced.\")

# ─── NORAH JONES ───
q(413, 3, \"Какая джазовая певица записала «Don't Know Why» — кроссовер-хит 2002 года?\", \"Нора Джонс\", [\"Дайана Кролл\", \"Мадлен Пейру\", \"Мелоди Гардо\"],
  \"Which jazz singer recorded 'Don't Know Why', a 2002 crossover hit?\", \"Norah Jones\", [\"Diana Krall\", \"Madeleine Peyroux\", \"Melody Gardot\"],
  \"Джонс — дочь Рави Шанкара. Come Away with Me (2002) — 8 Грэмми.\", \"Jones is Ravi Shankar's daughter. Come Away with Me won 8 Grammys.\")

# ─── REGINA SPEKTOR ───
q(414, 3, \"Какая певица с уникальным голосом записала «Fidelity» — хит 2006 года?\", \"Регина Спектор\", [\"Нора Джонс\", \"Фиона Эппл\", \"Тори Амос\"],
  \"Which unique-voiced singer recorded 'Fidelity', a 2006 hit?\", \"Regina Spektor\", [\"Norah Jones\", \"Fiona Apple\", \"Tori Amos\"],
  \"Spektor — русско-американская. Begin to Hope (2006) — её коммерческий прорыв.\", \"Spektor is a Russian-American. Begin to Hope is her commercial breakthrough.\")

# ─── INGRID MICHAELSON ───
q(415, 3, \"Какая певица записала «The Way I Am» — уютный инди-поп 2007 года?\", \"Ингрид Майклсон\", [\"Регина Спектор\", \"Сара Барелис\", \"Файст\"],
  \"Which singer recorded 'The Way I Am', a cozy 2007 indie-pop?\", \"Ingrid Michaelson\", [\"Regina Spektor\", \"Sara Bareilles\", \"Feist\"],
  \"Майклсон — DIY-артистка. The Way I Am написана за час.\", \"Michaelson is a DIY artist. The Way I Am was written in an hour.\")

# ─── SARA BAREILLES ───
q(416, 2, \"Какая певица записала «Love Song» — песню о нежелании писать любовную песню?\", \"Сара Барелис\", [\"Ингрид Майклсон\", \"Колби Кейллат\", \"Фиона Эппл\"],
  \"Which singer recorded 'Love Song' — a song about not wanting to write a love song?\", \"Sara Bareilles\", [\"Ingrid Michaelson\", \"Colbie Caillat\", \"Fiona Apple\"],
  \"Лейбл требовал хит. Bareilles написала саркастическую «Love Song». Она стала №1.\", \"The label demanded a hit. Bareilles wrote the sarcastic 'Love Song' of defiance.\")

# ─── COLBIE CAILLAT ───
q(417, 3, \"Какая певица записала «Bubbly» — летний хит 2007 года?\", \"Колби Кейллат\", [\"Сара Барелис\", \"Джемма Хейс\", \"Кэти Мелуа\"],
  \"Which singer recorded 'Bubbly', a 2007 summer hit?\", \"Colbie Caillat\", [\"Sara Bareilles\", \"Gemma Hayes\", \"Katie Melua\"],
  \"Кейллат — дочь продюсера Fleetwood Mac. Coco (2007) — дебют №1.\", \"Caillat is Fleetwood Mac producer's daughter. Coco debuted at No. 1.\")

# ─── FEIST ───
q(418, 3, \"Какая канадская певица записала «1234» — песню из iPod nano?\", \"Файст\", [\"Сара Барелис\", \"Нора Джонс\", \"Лесли Файст\"],
  \"Which Canadian singer recorded '1234', song from the iPod nano ad?\", \"Feist\", [\"Sara Bareilles\", \"Norah Jones\", \"Leslie Feist\"],
  \"Файст — солистка Broken Social Scene. The Reminder (2007) — 4 Грэмми.\", \"Feist is in Broken Social Scene. The Reminder won 4 Grammys.\")

# ─── BROKEN SOCIAL SCENE ───
q(419, 4, \"Какая канадская коллективная группа (15+ участников) записала «Anthems for a Seventeen Year-Old Girl»?\", \"Broken Social Scene\", [\"Arcade Fire\", \"The New Pornographers\", \"Wolf Parade\"],
  \"Which Canadian collective (15+ members) recorded 'Anthems for a Seventeen Year-Old Girl'?\", \"Broken Social Scene\", [\"Arcade Fire\", \"The New Pornographers\", \"Wolf Parade\"],
  \"Песня звучала в фильме «Вперёд» (2004). Один из гимнов инди-рока 2000-х.\", \"The song appeared in the film 'The World.' An indie-rock anthem of the 2000s.\")

# ─── THE NEW PORNOGRAPHERS ───
q(420, 4, \"Какая супергруппа с Карлом Ньюманом и Necas Case записала «Mass Romantic»?\", \"The New Pornographers\", [\"Broken Social Scene\", \"The Shins\", \"Wolf Parade\"],
  \"Which supergroup with Carl Newman and Neko Case recorded 'Mass Romantic'?\", \"The New Pornographers\", [\"Broken Social Scene\", \"The Shins\", \"Wolf Parade\"],
  \"Ньюман — фронтмен. Mass Romantic — их дебют, полный попа-инди с лёгкими гармониями.\", \"Newman is frontman. Mass Romantic is their pop-indie debut.\")

# ─── THE SHINS ───
q(421, 3, \"Какая группа из Альбукерке записала «New Slang» — песню из фильма «Страна садов»?\", \"The Shins\", [\"Broken Social Scene\", \"Wolf Parade\", \"Band of Horses\"],
  \"Which Albuquerque band recorded 'New Slang', song from 'Garden State'?\", \"The Shins\", [\"Broken Social Scene\", \"Wolf Parade\", \"Band of Horses\"],
  \"Джеймс Мерсер — вокалист. New Slang — гимн инди-романтиков 2000-х.\", \"Mercer is vocalist. New Slang is an indie-romantic anthem.\")

# ─── BAND OF HORSES ───
q(422, 4, \"Какая группа записала «The Funeral» — песню о смерти и памяти?\", \"Band of Horses\", [\"The Shins\", \"Fleet Foxes\", \"Broken Social Scene\"],
  \"Which band recorded 'The Funeral', a song about death and memory?\", \"Band of Horses\", [\"The Shins\", \"Fleet Foxes\", \"Broken Social Scene\"],
  \"Бен Бридвелл — вокалист. The Funeral — отчий дом, где умерла собака.\", \"Bridwell is vocalist. The Funeral is about the family home where a dog died.\")

# ─── SUFJAN STEVENS ───
q(423, 4, \"Какой мультиинструменталист записал альбом «Illinois» — концептуальный об истории штата?\", \"Сафджан Стивенс\", [\"Joanna Newsom\", \"Andrew Bird\", \"Bon Iver\"],
  \"Which multi-instrumentalist recorded 'Illinois', a concept album about the state?\", \"Sufjan Stevens\", [\"Joanna Newsom\", \"Andrew Bird\", \"Bon Iver\"],
  \"Стивенс планировал альбом для каждого штата. Выпустил Michigan и Illinois. Потом проект заморожен.\", \"Stevens planned 50 state albums. Released Michigan and Illinois, then stalled.\")

# ─── JOANNA NEWSOM ───
q(424, 4, \"Какая арфистка записала «Peach, Plum, Pear» и альбом «Ys» с оркестром?\", \"Джоанна Ньюсом\", [\"Сафджан Стивенс\", \"Эндрю Бёрд\", \"Бон Ивер\"],
  \"Which harpist recorded 'Peach, Plum, Pear' and 'Ys' with an orchestra?\", \"Joanna Newsom\", [\"Sufjan Stevens\", \"Andrew Bird\", \"Bon Iver\"],
  \"Ньюсом — арфистка-виртуоз. Ys (2006) — эпопея из 5 песен. Тексты поэтичны до непонятности.\", \"Newsom is a harp virtuoso. Ys has 5 songs, poetic to unintelligible.\")

# ─── ANDREW BIRD ───
q(425, 4, \"Какой скрипач-гитарист записал «Fake Palindromes» и свистит, стоя на сцене?\", \"Эндрю Бёрд\", [\"Сафджан Стивенс\", \"Бон Ивер\", \"Фли\"],
  \"Which violinist-guitarist recorded 'Fake Palindromes' and whistles on stage?\", \"Andrew Bird\", [\"Sufjan Stevens\", \"Bon Iver\", \"Flea\"],
  \"Бёрд — мультиинструменталист. His Whistling — его визитка.\", \"Bird is a multi-instrumentalist. His whistling is his trademark.\")

# ─── BON IVER ───
q(426, 3, \"Какой проект Джастина Вернона записал «Skinny Love» — ломаный фолк 2008 года?\", \"Bon Iver\", [\"Band of Horses\", \"Fleet Foxes\", \"Iron & Wine\"],
  \"Which Justin Vernon project recorded 'Skinny Love', a broken 2008 folk?\", \"Bon Iver\", [\"Band of Horses\", \"Fleet Foxes\", \"Iron & Wine\"],
  \"Vernon записал For Emma (2007) в хижине в Висконсине после болезни. Плакал при записи.\", \"Vernon recorded For Emma in a Wisconsin cabin after illness. He cried recording.\")

# ─── IRON & WINE ───
q(427, 4, \"Какой бородатый музыкант записал «Naked as We Came» и «Such Great Heights»?\", \"Iron & Wine (Сэм Бим)\", [\"Bon Iver\", \"Fleet Foxes\", \"Band of Horses\"],
  \"Which bearded musician recorded 'Naked as We Came' and 'Such Great Heights'?\", \"Iron & Wine (Sam Beam)\", [\"Bon Iver\", \"Fleet Foxes\", \"Band of Horses\"],
  \"Бим — учитель кино, ставший музыкантом. Such Great Heights — кавер Postal Service.\", \"Beam was a film professor who became a musician.\")

# ─── THE POSTAL SERVICE ───
q(428, 4, \"Какой дуэт Бена Гиббарда и Джимми Тамборелло записал «Such Great Heights»?\", \"The Postal Service\", [\"Death Cab for Cutie\", \"Iron & Wine\", \"Dntel\"],
  \"Which Ben Gibbard and Jimmy Tamborello duo recorded 'Such Great Heights'?\", \"The Postal Service\", [\"Death Cab for Cutie\", \"Iron & Wine\", \"Dntel\"],
  \"Give Up (2003) — единственный альбом. Indie-electronic classic.\", \"Give Up is their only album. An indie-electronic classic.\")

# ─── BRIGHT EYES ───
q(429, 3, \"Какой проект Конора Оберста записал «First Day of My Life»?\", \"Bright Eyes\", [\"Conor Oberst\", \"The Mystic Valley Band\", \"Monsters of Folk\"],
  \"Which Conor Oberst project recorded 'First Day of My Life'?\", \"Bright Eyes\", [\"Conor Oberst\", \"The Mystic Valley Band\", \"Monsters of Folk\"],
  \"Оберст — поэт инди-рока. I'm Wide Awake, It's Morning (2005) — его классика.\", \"Oberst is indie-rock's poet. I'm Wide Awake is his classic.\")

# ─── DEATH CAB FOR CUTIE (II) ───
q(430, 2, \"Какой хит Death Cab for Cutie 2005 года стал их прорывом?\", \"Soul Meets Body\", [\"I Will Follow You into the Dark\", \"Crooked Teeth\", \"The Sound of Settling\"],
  \"Which 2005 Death Cab hit was their commercial breakthrough?\", \"Soul Meets Body\", [\"I Will Follow You into the Dark\", \"Crooked Teeth\", \"The Sound of Settling\"],
  \"Plans (2005) — проданный 1 млн. Бен Гиббард написал тексты о смерти друга.\", \"Plans sold 1M. Gibbard lyrics about a friend's death.\")

# ─── JENS LEKMAN ───
q(431, 4, \"Какой шведский певец записал «A Postcard to Nina» с акцентом и романтикой?\", \"Йенс Лекман\", [\"Jonathan Johansson\", \"Hello Saferide\", \"The Knife\"],
  \"Which Swedish singer recorded 'A Postcard to Nina' with an accent?\", \"Jens Lekman\", [\"Jonathan Johansson\", \"Hello Saferide\", \"The Knife\"],
  \"Лекман — шведский инди-меланхолик. Night Falls Over Kortedala (2007) — его пик.\", \"Lekman is a Swedish indie melancholic.\")

# ─── THE KNIFE ───
q(432, 4, \"Какой шведский дуэт брата и сестры записал «Heartbeats» под электронику?\", \"The Knife\", [\"Fever Ray\", \"Röyksopp\", \"Caribou\"],
  \"Which Swedish brother-sister duo recorded 'Heartbeats' with electronics?\", \"The Knife\", [\"Fever Ray\", \"Röyksopp\", \"Caribou\"],
  \"Карин и Улаф Драйер. Deep Cuts (2003) — электропоп. José González перепел Heartbeats.\", \"Karin and Olaf Dreijer. José González covered Heartbeats.\")

# ─── FLEETWOOD MAC (ДРУГОЕ) ───
q(433, 2, \"Какой альбом Fleetwood Mac 1977 года возглавлял чарты 31 неделю?\", \"Rumours\", [\"Fleetwood Mac\", \"Tusk\", \"Mirage\"],
  \"Which 1977 Fleetwood Mac album topped charts for 31 weeks?\", \"Rumours\", [\"Fleetwood Mac\", \"Tusk\", \"Mirage\"],
  \"Rumours получил Грэмми как альбом года. 4 сингла в топ-10.\", \"Rumours won Album of the Year. 4 top-10 singles.\")

# ─── THE CARS (II) ───
q(434, 3, \"Какая песня The Cars 1978 года открывается незабываемым риффом на ��интезаторе?\", \"Just What I Needed\", [\"Drive\", \"My Best Friend's Girl\", \"Let's Go\"],
  \"Which 1978 Cars song opens with an unforgettable synth riff?\", \"Just What I Needed\", [\"Drive\", \"My Best Friend's Girl\", \"Let's Go\"],
  \"Рик Окасек написал песню о девушке, которая «just what I needed». Drive пел басист Орр.\", \"Ocasek wrote it. Bassist Orr sang Drive.\")

# ─── PIXIES (II) ───
q(435, 3, \"Какой альбом Pixies 1989 года содержит Debaser и Monkey Gone to Heaven?\", \"Doolittle\", [\"Surfer Rosa\", \"Bossanova\", \"Trompe le Monde\"],
  \"Which 1989 Pixies album contains 'Debaser' and 'Monkey Gone to Heaven'?\", \"Doolittle\", [\"Surfer Rosa\", \"Bossanova\", \"Trompe le Monde\"],
  \"Doolittle — 10 песен, 10 хитов. Ким Дил играет бас, поёт Gigantic.\", \"Doolittle — 10 tracks, 10 highlights. Kim Deal sings Gigantic.\")

# ─── THE BREEDERS ───
q(436, 4, \"Какая группа Ким Дил из Pixies записала «Cannonball»?\", \"The Breeders\", [\"Pixies\", \"The Amps\", \"The Kelley Deal 6000\"],
  \"Which Kim Deal band recorded 'Cannonball'?\", \"The Breeders\", [\"Pixies\", \"The Amps\", \"The Kelley Deal 6000\"],
  \"The Breeders — Ким и Келли Дил. Last Splash (1993) — альтернативный рок-классика.\", \"Kelm and Kelley Deal. Last Splash is an alt-rock classic.\")

# ─── DINOSAUR JR. ───
q(437, 4, \"Какая группа с искажёнными гитарами записала «Feel the Pain»?\", \"Dinosaur Jr.\", [\"Pixies\", \"Sonic Youth\", \"Sebadoh\"],
  \"Which band with distorted guitars recorded 'Feel the Pain'?\", \"Dinosaur Jr.\", [\"Pixies\", \"Sonic Youth\", \"Sebadoh\"],
  \"Джей Маскис — гитарист, вокалист. Гитара до отказа громкая.\", \"Mascis is guitarist-vocalist. Guitar turned to max volume.\")

# ─── SONIC YOUTH ───
q(438, 3, \"Какая нью-йоркская группа прославила нойз-рок с песней «Teen Age Riot»?\", \"Sonic Youth\", [\"Dinosaur Jr.\", \"Pixies\", \"Pavement\"],
  \"Which NYC band made noise rock famous with 'Teen Age Riot'?\", \"Sonic Youth\", [\"Dinosaur Jr.\", \"Pixies\", \"Pavement\"],
  \"Ким Гордон и Турстон Мур. Daydream Nation (1988) — нойз/инди шедевр.\", \"Gordon and Moore. Daydream Nation is a noise/indie masterpiece.\")

# ─── PAVEMENT ───
q(439, 4, \"Какая группа записала «Cut Your Hair» — гимн лоу-фая?\", \"Pavement\", [\"Sonic Youth\", \"Sebadoh\", \"Guided by Voices\"],
  \"Which band recorded 'Cut Your Hair', a lo-fi anthem?\", \"Pavement\", [\"Sonic Youth\", \"Sebadoh\", \"Guided by Voices\"],
  \"Стивен Малкмус — вокалист. Slanted and Enchanted (1992) — лоу-фай магия.\", \"Malkmus is vocalist. Slanted and Enchanted — lo-fi magic.\")

# ─── GUIDED BY VOICES ───
q(440, 4, \"Какой учитель английского из Дейтона записывал альбомы в подвале и пел «I Am a Scientist»?\", \"Guided by Voices (Роберт Поллард)\", [\"Pavement\", \"Sebadoh\", \"Built to Spill\"],
  \"Which English teacher from Dayton recorded albums in a basement and sang 'I Am a Scientist'?\", \"Guided by Voices (Robert Pollard)\", [\"Pavement\", \"Sebadoh\", \"Built to Spill\"],
  \"Поллард — поэт, футболист, учитель. 100+ альбомов. Bee Thousand (1994) — лоу-фай эталон.\", \"Pollard is poet, footballer, teacher. 100+ albums. Bee Thousand is lo-fi gold.\")

# ─── SEBADOH ───
q(441, 4, \"Какая группа с Лу Барлоу записала «Soul and Fire»?\", \"Sebadoh\", [\"Dinosaur Jr.\", \"Pavement\", \"Guided by Voices\"],
  \"Which band with Lou Barlow recorded 'Soul and Fire'?\", \"Sebadoh\", [\"Dinosaur Jr.\", \"Pavement\", \"Guided by Voices\"],
  \"Барлоу — басист Dinosaur Jr. III (1991) — его лоу-фай триумф.\", \"Barlow was Dinosaur Jr.'s bassist. III is his lo-fi triumph.\")

# ─── BUILT TO SPILL ───
q(442, 4, \"Какая группа из Айдахо записала «Carry the Zero» — гитарный эпос 1999 года?\", \"Built to Spill\", [\"Modest Mouse\", \"Pavement\", \"Dinosaur Jr.\"],
  \"Which Idaho band recorded 'Carry the Zero', a 1999 guitar epic?\", \"Built to Spill\", [\"Modest Mouse\", \"Pavement\", \"Dinosaur Jr.\"],
  \"Даг Марч — гитарист-вокалист. Keep It Like a Secret (1999) — их лучший.\", \"Martsch is guitarist-vocalist. Keep It Like a Secret is their best.\")

# ─── SPOON ───
q(443, 4, \"Какая группа из Остина записала «The Way We Get By» — инди-рок 2002 года?\", \"Spoon\", [\"The Strokes\", \"Interpol\", \"The Walkmen\"],
  \"Which Austin band recorded 'The Way We Get By', an indie-rock 2002 classic?\", \"Spoon\", [\"The Strokes\", \"Interpol\", \"The Walkmen\"],
  \"Бритт Дэниел — вокалист. Kill the Moonlight (2002) — разрозненный инди-рок.\", \"Daniel is vocalist. Kill the Moonlight is sparse indie-rock.\")

# ─── THE WALKMEN ───
q(444, 4, \"Какая группа с Гамильтоном Лейтхаузером записала «The Rat»?\", \"The Walkmen\", [\"Spoon\", \"Interpol\", \"The National\"],
  \"Which band with Hamilton Leithauser recorded 'The Rat'?\", \"The Walkmen\", [\"Spoon\", \"Interpol\", \"The National\"],
  \"The Rat — о съёмной квартире и бедности. Bows + Arrows (2004) — их пик.\", \"The Rat is about a rented apartment and poverty.\")

# ─── DAUGHTER ───
q(445, 4, \"Какая британская инди-фолк группа записала «Youth» и «Smother»?\", \"Daughter\", [\"London Grammar\", \"The xx\", \"Birdy\"],
  \"Which British indie-folk band recorded 'Youth' and 'Smother'?\", \"Daughter\", [\"London Grammar\", \"The xx\", \"Birdy\"],
  \"Елена Тонра — вокалистка. If You Leave (2013) — дебютный альбом.\", \"Tonra is vocalist. If You Leave is their debut.\")

# ─── THE XX ───
q(446, 3, \"Какая британская группа минималистов записала «Intro» и «VCR»?\", \"The xx\", [\"Daughter\", \"London Grammar\", \"Rhye\"],
  \"Which British minimalist band recorded 'Intro' and 'VCR'?\", \"The xx\", [\"Daughter\", \"London Grammar\", \"Rhye\"],
  \"Роми Мэдли Крофт и Оливер Сим. xx (2009) — Mercury Prize.\", \"Madley Croft and Sim. xx won the Mercury Prize.\")

# ─── LONDON GRAMMAR ───
q(447, 3, \"Какая британская группа с Ханной Рейд записала «Strong»?\", \"London Grammar\", [\"The xx\", \"Daughter\", \"Jessie Ware\"],
  \"Which British band with Hannah Reid recorded 'Strong'?\", \"London Grammar\", [\"The xx\", \"Daughter\", \"Jessie Ware\"],
  \"Рейд — вокалистка с 3-октавным диапазоном. If You Wait (2013) — дебют.\", \"Reid has a 3-octave range. If You Wait is the debut.\")

# ─── ALT-J ───
q(448, 4, \"Какая британская группа записала «Breezeblocks» — странный инди-рок с треугольниками?\", \"Alt-J\", [\"Foals\", \"Everything Everything\", \"Wild Beasts\"],
  \"Which British band recorded 'Breezeblocks', a weird indie-rock with triangle?\", \"Alt-J\", [\"Foals\", \"Everything Everything\", \"Wild Beasts\"],
  \"The triangle — ключевой инструмент. An Awesome Wave (2012) — Mercury Prize.\", \"The triangle is key. An Awesome Wave won the Mercury Prize.\")

# ─── EVERYTHING EVERYTHING ───
q(449, 4, \"Какая британская арт-поп группа записала «No Reptiles» с безумным фальцетом?\", \"Everything Everything\", [\"Alt-J\", \"Wild Beasts\", \"Foals\"],
  \"Which British art-pop band recorded 'No Reptiles' with insane falsetto?\", \"Everything Everything\", [\"Alt-J\", \"Wild Beasts\", \"Foals\"],
  \"Джонатан Хиггс — фальцет-вокалист. Arc (2013) — их классика.\", \"Higgs is falsetto vocalist. Arc is their classic.\")

# ─── WILD BEASTS ───
q(450, 4, \"Какая британская группа с Хайденом Торпом записала «Two Dancers»?\", \"Wild Beasts\", [\"Everything Everything\", \"Alt-J\", \"The Maccabees\"],
  \"Which British band with Hayden Thorpe recorded 'Two Dancers'?\", \"Wild Beasts\", [\"Everything Everything\", \"Alt-J\", \"The Maccabees\"],
  \"Торп — фальцет. Два голоса (Торп и Флеминг) создают гармонии.\", \"Thorpe and Fleming sing harmonies. Wild Beasts are art-rock.\")

# ─── THE MACCABEES ───
q(451, 4, \"Какая британская инди-группа записала «Pelican» и «First Love»?\", \"The Maccabees\", [\"Wild Beasts\", \"The Vaccines\", \"The Kooks\"],
  \"Which British indie band recorded 'Pelican' and 'First Love'?\", \"The Maccabees\", [\"Wild Beasts\", \"The Vaccines\", \"The Kooks\"],
  \"Орландо Уикс — вокалист. Given to the Wild (2012) — их лучший.\", \"Weeks is vocalist. Given to the Wild is their best.\")

# ─── THE VACCINES ───
q(452, 3, \"Какая британская инди-группа записала «If You Wanna» и «Post Break-Up Sex»?\", \"The Vaccines\", [\"The Maccabees\", \"The Kooks\", \"Arctic Monkeys\"],
  \"Which British indie band recorded 'If You Wanna' and 'Post Break-Up Sex'?\", \"The Vaccines\", [\"The Maccabees\", \"The Kooks\", \"Arctic Monkeys\"],
  \"Джастин Янг — вокалист. What Did You Expect from The Vaccines? (2011) — их дебют.\", \"Young is vocalist. Their debut is fast indie-rock.\")

# ─── THE KOOKS ───
q(453, 3, \"Какая британская инди-группа записала «Naive» и «She Moves in Her Own Way»?\", \"The Kooks\", [\"The Vaccines\", \"The Maccabees\", \"The Pigeon Detectives\"],
  \"Which British indie band recorded 'Naive' and 'She Moves in Her Own Way'?\", \"The Kooks\", [\"The Vaccines\", \"The Maccabees\", \"The Pigeon Detectives\"],
  \"Люк Притчард — вокалист. Inside In / Inside Out (2006) — эпоха инди-рока 00-х.\", \"Pritchard is vocalist. Inside In/Inside Out defined 00s indie.\")

# ─── MAXÏMO PARK ───
q(454, 4, \"Какая британская инди-группа записала «Apply Some Pressure» и «Our Velocity»?\", \"Maxïmo Park\", [\"The Libertines\", \"Franz Ferdinand\", \"Editors\"],
  \"Which British indie band recorded 'Apply Some Pressure' and 'Our Velocity'?\", \"Maxïmo Park\", [\"The Libertines\", \"Franz Ferdinand\", \"Editors\"],
  \"Пол Смит — вокалист-поэт. A Certain Trigger (2005) — гитарный инди.\", \"Smith is a vocalist-poet. A Certain Trigger is guitar indie.\")

# ─── THE LIBERTINES ───
q(455, 4, \"Какая британская группа с Питом Доэрти и Карлом Баратом записала «Can't Stand Me Now»?\", \"The Libertines\", [\"Maxïmo Park\", \"The Kooks\", \"Arctic Monkeys\"],
  \"Which British band with Pete Doherty and Carl Barât recorded 'Can't Stand Me Now'?\", \"The Libertines\", [\"Maxïmo Park\", \"The Kooks\", \"Arctic Monkeys\"],
  \"Доэрти и Барат — поэты-хулиганы. Up the Bracket (2002) — возрождение гитарной музыки.\", \"Doherty and Barât are hooligan poets. Up the Bracket revived guitar music.\")

# ─── BABYSHAMBLES ───
q(456, 4, \"Какой проект Пита Доэрти записал «Fuck Forever»?\", \"Babyshambles\", [\"The Libertines\", \"The Kooks\", \"Pete Doherty\"],
  \"Which Pete Doherty project recorded 'Fuck Forever'?\", \"Babyshambles\", [\"The Libertines\", \"The Kooks\", \"Pete Doherty\"],
  \"Доэрти — фронтмен, наркоман, поэт. Down in Albion (2005) — их дебют.\", \"Doherty is frontman, addict, poet. Down in Albion is their debut.\")

# ─── THE COURTEENERS ───
q(457, 4, \"Какая британская инди-группа записала «Not Nineteen Forever»?\", \"The Courteeners\", [\"The Libertines\", \"The Kooks\", \"The Pigeon Detectives\"],
  \"Which British indie band recorded 'Not Nineteen Forever'?\", \"The Courteeners\", [\"The Libertines\", \"The Kooks\", \"The Pigeon Detectives\"],
  \"Лиам Фрэй — вокалист. St. Jude (2008) — альбом о взрослении.\", \"Fray is vocalist. St. Jude is about growing up.\")

# ─── EDITORS ───
q(458, 4, \"Какая британская пост-панк группа записала «Munich» и «Papillon»?\", \"Editors\", [\"Interpol\", \"The National\", \"White Lies\"],
  \"Which British post-punk band recorded 'Munich' and 'Papillon'?\", \"Editors\", [\"Interpol\", \"The National\", \"White Lies\"],
  \"Том Смит — вокалист. An End Has a Start (2007) — их пик.\", \"Smith is vocalist. An End Has a Start is their peak.\")

# ─── WHITE LIES ───
q(459, 4, \"Какая британская пост-панк группа записала «To Lose My Life»?\", \"White Lies\", [\"Editors\", \"Interpol\", \"The National\"],
  \"Which British post-punk band recorded 'To Lose My Life'?\", \"White Lies\", [\"Editors\", \"Interpol\", \"The National\"],
  \"Гарри Макви — вокалист. To Lose My Life (2009) — страстный пост-панк.\", \"McVeigh is vocalist. To Lose My Life is impassioned post-punk.\")

# ─── TWO DOOR CINEMA CLUB (II) ───
q(460, 2, \"Какой хит TDCC 2010 года стал гимном лета?\", \"What You Know\", [\"Sun\", \"Undercover Martyn\", \"Handshake\"],
  \"Which 2010 TDCC hit became a summer anthem?\", \"What You Know\", [\"Sun\", \"Undercover Martyn\", \"Handshake\"],
  \"What You Know — бас-линия + барабаны. Tourist History — номинирован на Mercury.\", \"What You Know — bass + drums. Tourist History was Mercury-nominated.\")

# ─── BEASTIE BOYS ───
q(461, 3, \"Какая группа начала как хардкор-панк, перешла в рэп-рок и записала «Sabotage»?\", \"Beastie Boys\", [\"Run-D.M.C.\", \"The Roots\", \"The Chemical Brothers\"],
  \"Which band started as hardcore punk, moved to rap-rock and recorded 'Sabotage'?\", \"Beastie Boys\", [\"Run-D.M.C.\", \"The Roots\", \"The Chemical Brothers\"],
  \"MCA, Ad-Rock, Mike D. Ill Communication (1994) — Sabotage. Intergalactic — их хит.\", \"MCA, Ad-Rock, Mike D. Ill Communication won Grammys.\")
q(462, 3, \"Какой альбом Beastie Boys 1989 года содержит на обложке ню и песню «Shake Your Rump»?\", \"Paul's Boutique\", [\"Licensed to Ill\", \"Check Your Head\", \"Ill Communication\"],
  \"Which 1989 Beastie Boys album has a nude cover and 'Shake Your Rump'?\", \"Paul's Boutique\", [\"Licensed to Ill\", \"Check Your Head\", \"Ill Communication\"],
  \"Paul's Boutique — сэмплированный шедевр продюсеров Dust Brothers.\", \"Paul's Boutique is a sample masterpiece by the Dust Brothers.\")

# ─── FAITH NO MORE (II) ───
q(463, 3, \"Какой альбом Faith No More 1992 года содержит песню «Easy» (кавер Commodores)?\", \"Angel Dust\", [\"The Real Thing\", \"King for a Day\", \"Album of the Year\"],
  \"Which 1992 Faith No More album contains 'Easy' (Commodores cover)?\", \"Angel Dust\", [\"The Real Thing\", \"King for a Day\", \"Album of the Year\"],
  \"Angel Dust — странный, тяжёлый, гениальный. Майк Патрон — вокалист.\", \"Angel Dust is weird, heavy, genius. Mike Patton is vocalist.\")

# ─── MIKE PATTON ───
q(464, 4, \"Какой вокалист играет во всех жанрах: от металла до джаза, от оперы до нойза?\", \"Майк Паттон\", [\"Трент Резнор\", \"Мейнард Кинэн\", \"Серж Танкян\"],
  \"Which vocalist plays every genre: metal to jazz, opera to noise?\", \"Mike Patton\", [\"Trent Reznor\", \"Maynard Keenan\", \"Serj Tankian\"],
  \"Паттон — 6 октав. Участник Faith No More, Mr. Bungle, Fantômas, Tomahawk.\", \"Patton has 6 octaves. Member of Faith No More, Mr. Bungle, Fantômas.\")

# ─── MR. BUNGLE (II) ───
q(465, 4, \"Какой альбом Mr. Bungle — смесь сёрфа, джаза, металла и цирка?\", \"California\", [\"Mr. Bungle\", \"Disco Volante\", \"The Raging Wrath of the Easter Bunny\"],
  \"Which Mr. Bungle album is a mix of surf, jazz, metal and circus?\", \"California\", [\"Mr. Bungle\", \"Disco Volante\", \"The Raging Wrath of the Easter Bunny\"],
  \"California (1999) — единственный в своём роде. Pink Cigarette — баллада.\", \"California is one of a kind. Pink Cigarette is a ballad.\")

# ─── FANTOMAS ───
q(466, 4, \"Какая группа Майка Паттона играет экспериментальный метал с Треем Спанруудом?\", \"Fantômas\", [\"Mr. Bungle\", \"Tomahawk\", \"Peeping Tom\"],
  \"Which Patton band plays experimental metal with Trey Spruance?\", \"Fantômas\", [\"Mr. Bungle\", \"Tomahawk\", \"Peeping Tom\"],
  \"Fantômas — авангардный метал. Director's Cut (2001) — каверы тем из фильмов.\", \"Fantômas is avant-garde metal. Director's Cut covers film themes.\")

# ─── RAVCONDUCTOR ───
q(467, 4, \"Какой проект Зака де ла Рочи (RATM) записал альбом о сопротивлении?\", \"One Day as a Lion\", [\"Street Sweeper Social Club\", \"Rage Against the Machine\", \"Inside Out\"],
  \"Which Zack de la Rocha project recorded an album about resistance?\", \"One Day as a Lion\", [\"Street Sweeper Social Club\", \"Rage Against the Machine\", \"Inside Out\"],
  \"Zack de la Rocha — вокалист RATM. One Day as a Lion — EP 2008 года.\", \"De la Rocha is RATM vocalist. One Day as a Lion is a 2008 EP.\")

# ─── TOM MORELLO ───
q(468, 4, \"Какой гитарист RATM играет на гитаре для правшей, будучи левшой?\", \"Том Морелло\", [\"Зак де ла Роча\", \"Тим Коммерфорд\", \"Брэд Уилк\"],
  \"Which RATM guitarist plays a right-handed guitar as a lefty?\", \"Tom Morello\", [\"Zack de la Rocha\", \"Tim Commerford\", \"Brad Wilk\"],
  \"Морелло — левша, играет на гитаре для правшей вверх ногами. Его звук — педаль Digitech Whammy.\", \"Morello plays a right-handed guitar upside down. Uses a Digitech Whammy.\")

# ─── THE HIVES ───
q(469, 4, \"Какая шведская группа в чёрно-жёлтых полосках записала «Hate to Say I Told You So»?\", \"The Hives\", [\"The Strokes\", \"The Vines\", \"The White Stripes\"],
  \"Which Swedish band in black-and-yellow stripes recorded 'Hate to Say I Told You So'?\", \"The Hives\", [\"The Strokes\", \"The Vines\", \"The White Stripes\"],
  \"Pelle Almqvist — вокалист. Veni Vidi Vicious (2000) — возрождение гаражного рока.\", \"Almqvist is vocalist. Veni Vidi Vicious revived garage rock.\")

# ─── THE VINES ───
q(470, 3, \"Какая австралийская группа с Крейгом Николлсом записала «Get Free»?\", \"The Vines\", [\"The Strokes\", \"The Hives\", \"Jet\"],
  \"Which Australian band with Craig Nicholls recorded 'Get Free'?\", \"The Vines\", [\"The Strokes\", \"The Hives\", \"Jet\"],
  \"Highly Evolved (2002) — дебют австралийского гаражного рока. Николлс болен аутизмом.\", \"Highly Evolved is Australian garage rock. Nicholls has autism.\")

# ─── JET ───
q(471, 3, \"Какая австралийская группа записала «Are You Gonna Be My Girl»?\", \"Jet\", [\"The Vines\", \"The Strokes\", \"AC/DC\"],
  \"Which Australian band recorded 'Are You Gonna Be My Girl'?\", \"Jet\", [\"The Vines\", \"The Strokes\", \"AC/DC\"],
  \"Get Born (2003) — дебют. Рифф напоминает Lust for Life Игги Попа.\", \"Get Born is the debut. The riff echoes Iggy Pop's Lust for Life.\")

# ─── NADA SURF ───
q(472, 4, \"Какая группа записала «Popular» — песню, начинающуюся с монолога о популярности?\", \"Nada Surf\", [\"Weezer\", \"Ben Folds Five\", \"The Rentals\"],
  \"Which band recorded 'Popular', a song starting with a monologue about popularity?\", \"Nada Surf\", [\"Weezer\", \"Ben Folds Five\", \"The Rentals\"],
  \"High/Low (1996) — единственный хит. Разошлась 500 000 копий.\", \"High/Low is their only hit. Sold 500,000 copies.\")

# ─── BEN FOLDS FIVE ───
q(473, 3, \"Какое трио с пианистом записало «Brick» — песню об аборте?\", \"Ben Folds Five\", [\"Nada Surf\", \"Weezer\", \"The Rentals\"],
  \"Which piano trio recorded 'Brick', a song about abortion?\", \"Ben Folds Five\", [\"Nada Surf\", \"Weezer\", \"The Rentals\"],
  \"Бен Фолдс — пианист-вокалист. Brick — автобиографическая.\", \"Folds is pianist-vocalist. Brick is autobiographical.\")

# ─── THE RENTALS ───
q(474, 4, \"Какая группа на меллотронах записала «Friends of P.»?\", \"The Rentals\", [\"Ben Folds Five\", \"Weezer\", \"Nada Surf\"],
  \"Which mellotron band recorded 'Friends of P.'?\", \"The Rentals\", [\"Ben Folds Five\", \"Weezer\", \"Nada Surf\"],
  \"Мэтт Шарп из Weezer основал The Rentals. Return of the Rentals (1995).\", \"Sharp from Weezer founded The Rentals.\")

# ─── BECK ───
q(475, 3, \"Какой музыкант записал «Loser» — лоу-фай гимн поколения X?\", \"Бек\", [\"Бек Хансен\", \"Майкл Джексон\", \"Принс\"],
  \"Which musician recorded 'Loser', a lo-fi Generation X anthem?\", \"Beck\", [\"Beck Hansen\", \"Michael Jackson\", \"Prince\"],
  \"Бек — сын Дэвида Кэмпбелла. Mellow Gold (1994) — 2 млн копий.\", \"Beck is David Campbell's son. Mellow Gold sold 2M.\")
q(476, 4, \"Какой альбом Бека 2002 года — смесь фолка, соула и сэмплов?\", \"Sea Change\", [\"Mutations\", \"Morning Phase\", \"Odelay\"],
  \"Which 2002 Beck album blends folk, soul and samples?\", \"Sea Change\", [\"Mutations\", \"Morning Phase\", \"Odelay\"],
  \"Sea Change — депрессивный шедевр. Записан после разрыва с девушкой.\", \"Sea Change is a depressive masterpiece recorded after a breakup.\")

# ─── CORNERSHOP ───
q(477, 4, \"Какая британская группа записала «Brimful of Asha» — гимн мирового попа?\", \"Cornershop\", [\"Beck\", \"Fatboy Slim\", \"The Chemical Brothers\"],
  \"Which British band recorded 'Brimful of Asha', a world-pop anthem?\", \"Cornershop\", [\"Beck\", \"Fatboy Slim\", \"The Chemical Brothers\"],
  \"Тьиндер Сингх — фронтмен. Песня о боливудской певице Аше Бхосле.\", \"Singh is frontman. The song is about Bollywood singer Asha Bhosle.\")

# ─── ST. VINCENT ───
q(478, 4, \"Какая гитаристка-виртуоз записала «Cruel» и «Digital Witness»?\", \"St. Vincent (Энни Кларк)\", [\"Джейн Уидлин\", \"Кейт ЛеБон\", \"Полли Джин Харви\"],
  \"Which virtuoso guitarist recorded 'Cruel' and 'Digital Witness'?\", \"St. Vincent (Annie Clark)\", [\"J. Widlin\", \"K. LeBon\", \"PJ Harvey\"],
  \"Кларк — 3 Грэмми. Стратег (2017) отмечен лучшим альбомом года.\", \"Clark has 3 Grammys. Masseducation won Album of the Year.\")

# ─── GRIMES ───
q(479, 4, \"Какая канадская арт-поп певица записала «Oblivion» — этериальный электро-поп?\", \"Grimes (Клэр Буше)\", [\"St. Vincent\", \"FKA twigs\", \"Caroline Polachek\"],
  \"Which Canadian art-pop singer recorded 'Oblivion', an ethereal electro-pop?\", \"Grimes (Claire Boucher)\", [\"St. Vincent\", \"FKA twigs\", \"Caroline Polachek\"],
  \"Visions (2012) — 4-й альбом. Oblivion — о домогательстве. Буше в отношениях с Илоном Маском.\", \"Visions is her 4th album. Boucher is Elon Musk's partner.\")

# ─── CAROLINE POLACHEK ───
q(480, 4, \"Какая певица с оперным голосом записала «So Hot You're Hurting My Feelings»?\", \"Каролин Получек\", [\"Grimes\", \"St. Vincent\", \"FKA twigs\"],
  \"Which singer with operatic voice recorded 'So Hot You're Hurting My Feelings'?\", \"Caroline Polachek\", [\"Grimes\", \"St. Vincent\", \"FKA twigs\"],
  \"Polachek — участница Chairlift. Pang (2019) — её сольный прорыв.\", \"Polachek was in Chairlift. Pang is her solo breakthrough.\")

# ─── FKA TWIGS ───
q(481, 4, \"Какая певица с концептуальными клипами записала «Two Weeks» и «Cellophane»?\", \"FKA twigs\", [\"Grimes\", \"Caroline Polachek\", \"Sevdaliza\"],
  \"Which singer with conceptual videos recorded 'Two Weeks' and 'Cellophane'?\", \"FKA twigs\", [\"Grimes\", \"Caroline Polachek\", \"Sevdaliza\"],
  \"twigs — танцовщица и вокалистка. LP1 (2014) — авангардный R&B.\", \"twigs is a dancer and vocalist. LP1 is avant-garde R&B.\")

# ─── SEVDALIZA ─���─
q(482, 4, \"Какая иранско-нидерландская певица записала «Human» и «The Enemy»?\", \"Sevdaliza\", [\"FKA twigs\", \"Grimes\", \"BANKS\"],
  \"Which Iranian-Dutch singer recorded 'Human' and 'The Enemy'?\", \"Sevdaliza\", [\"FKA twigs\", \"Grimes\", \"BANKS\"],
  \"Sevdaliza — сюрреалистичный R&B с элементами трип-хопа.\", \"Sevdaliza — surreal R&B with trip-hop elements.\")

# ─── BANKS ───
q(483, 4, \"Какая американская певица записала «Beggin for Thread» в стиле мрачного R&B?\", \"BANKS\", [\"Sevdaliza\", \"FKA twigs\", \"Jhené Aiko\"],
  \"Which American singer recorded 'Beggin for Thread', a dark R&B?\", \"BANKS\", [\"Sevdaliza\", \"FKA twigs\", \"Jhené Aiko\"],
  \"Goddess (2014) — дебют BANKS. Электро-минимализм.\", \"Goddess is BANKS' debut. Electro-minimalist.\")

# ─── ROOSEVELT ───
q(484, 4, \"Какой немецкий музыкант играет нуар-диско с альбомом «Young Romance»?\", \"Roosevelt\", [\"Fritz Kalkbrenner\", \"Mild Minds\", \"Ben Böhmer\"],
  \"Which German musician plays noir-disco with the album 'Young Romance'?\", \"Roosevelt\", [\"Fritz Kalkbrenner\", \"Mild Minds\", \"Ben Böhmer\"],
  \"Рузвельт — Мариус Лаубер. Плавает между диско, хаусом и инди.\", \"Roosevelt is Marius Lauber. Floats between disco, house and indie.\")

# ─── PARCELS ───
q(485, 4, \"Какая австралийско-немецкая группа записала «Lightenup» — диско-поп?\", \"Parcels\", [\"Roosevelt\", \"Breakbot\", \"Neon Indian\"],
  \"Which Australian-German band recorded 'Lightenup', a disco-pop?\", \"Parcels\", [\"Roosevelt\", \"Breakbot\", \"Neon Indian\"],
  \"Parcels — 5 участников. Live Vol. 1 (2018) — концерт с Daft Punk.\", \"Parcels have 5 members. Live Vol. 1 with Daft Punk.\")

# ─── DAVID BOWIE (II) ───
q(486, 1, \"Какой альбом Боуи 1977 года — берлинская трилогия с Ино?\", \"Low\", [\"Heroes\", \"Lodger\", \"Station to Station\"],
  \"Which 1977 Bowie album is the Berlin trilogy with Eno?\", \"Low\", [\"Heroes\", \"Lodger\", \"Station to Station\"],
  \"Low — электронный эмбиент/рок. Боуи переехал в Берлин, лечился от зависимости.\", \"Low is electronic ambien/rock. Bowie moved to Berlin to treat addiction.\")
q(487, 2, \"Какая песня Боуи 1982 года стала символом Берлинской стены?\", \"Heroes\", [\"Low\", \"The Man Who Sold the World\", \"Space Oddity\"],
  \"Which 1982 Bowie song became a symbol of the Berlin Wall?\", \"Heroes\", [\"Low\", \"The Man Who Sold the World\", \"Space Oddity\"],
  \"Боуи записал Heroes в Берлине. Видел поцелуй влюблённых у стены.\", \"Bowie recorded Heroes in Berlin. He saw lovers kissing by the wall.\")

# ─── ROY ORBISON (II) ───
q(488, 2, \"Какая песня Орбисона 1964 года прервала битломанию в США?\", \"Oh, Pretty Woman\", [\"Only the Lonely\", \"Crying\", \"In Dreams\"],
  \"Which 1964 Orbison song broke the Beatles' US chart dominance?\", \"Oh, Pretty Woman\", [\"Only the Lonely\", \"Crying\", \"In Dreams\"],
  \"Прервала 3-недельную серию The Beatles. Rolling Stone — №222 в списке величайших.\", \"Broke the Beatles' 3-week run. Rolling Stone No. 222 greatest.\")

# ─── DEL SHANNON ───
q(489, 4, \"Какой певец записал «Runaway» — хит 1961 года с фирменным фальцетом?\", \"Дел Шеннон\", [\"Рой Орбисон\", \"Эдди Кокран\", \"Джин Питни\"],
  \"Which singer recorded 'Runaway', a 1961 hit with signature falsetto?\", \"Del Shannon\", [\"Roy Orbison\", \"Eddie Cochran\", \"Gene Pitney\"],
  \"Шеннон написал Runaway за 20 минут. Фирменный рифф органа — находка продюсера.\", \"Shannon wrote Runaway in 20 minutes. The organ riff was the producer's idea.\")

# ─── RICHIE VALENS ───
q(490, 3, \"Какой 17-летний певец записал «La Bamba» и погиб вместе с Бадди Холли?\", \"Ричи Валенс\", [\"Эдди Кокран\", \"Джин Винсент\", \"Бадди Холли\"],
  \"Which 17-year-old singer recorded 'La Bamba' and died with Buddy Holly?\", \"Richie Valens\", [\"Eddie Cochran\", \"Gene Vincent\", \"Buddy Holly\"],
  \"Валенс разбился в той же авиакатастрофе, что и Холли. La Bamba — мексиканская народная песня.\", \"Valens died in the same crash as Holly. La Bamba is a Mexican folk song.\")

# ─── BIG JOE TURNER ───
q(491, 4, \"Какой блюзмен записал «Shake, Rattle and Roll» — песню, которую позже перепели Bill Haley?\", \"Биг Джо Тёрнер\", [\"Мадди Уотерс\", \"Хаулин Вулф\", \"Джон Ли Хукер\"],
  \"Which bluesman recorded 'Shake, Rattle and Roll', later covered by Bill Haley?\", \"Big Joe Turner\", [\"Muddy Waters\", \"Howlin' Wolf\", \"John Lee Hooker\"],
  \"Тёрнер — от рождения умел петь блюз. Shake, Rattle and Roll — ритм-энд-блюз 1954 года.\", \"Turner was a natural blues shouter. Shake, Rattle and Roll is 1954 R&B.\")

# ─── JOHNNY CASH II ───
q(492, 1, \"Какой сценический псевдоним носил Джонни Кэш?\", \"Человек в чёрном\", [\"The Boss\", \"The King\", \"The Killer\"],
  \"What stage nickname did Johnny Cash have?\", \"The Man in Black\", [\"The Boss\", \"The King\", \"The Killer\"],
  \"Кэш носил чёрное в знак протеста против бедности и войны.\", \"Cash wore black in protest against poverty and war.\")

# ─── THE TV SMITH ───
q(493, 4, \"Какая британская пост-панк группа записала «Piss Factory» и «Glory»?\", \"The TV Smith\", [\"The Adverts\", \"Wire\", \"The Buzzcocks\"],
  \"Which British post-punk band recorded 'Piss Factory' and 'Glory'?\", \"The Adverts\", [\"The TV Smith\", \"Wire\", \"The Buzzcocks\"],
  \"The Adverts — панк-группа с ТВ Смитом. One Chord Wonders — их девиз.\", \"The Adverts — punk band with TV Smith. One Chord Wonders is their motto.\")

# ─── THE JESUS AND MARY CHAIN ───
q(494, 4, \"Какая шотландская группа создала звук «гитарный шум» c альбомом «Psychocandy»?\", \"The Jesus and Mary Chain\", [\"My Bloody Valentine\", \"Ride\", \"Slowdive\"],
  \"Which Scottish band created the 'guitar noise' sound with 'Psychocandy'?\", \"The Jesus and Mary Chain\", [\"My Bloody Valentine\", \"Ride\", \"Slowdive\"],
  \"Братья Рид. Psychocandy (1985) — слой гитарного шума и мелодичных поп-песен.\", \"The Reid brothers. Psychocandy layers guitar noise over pop melodies.\")

# ─── MY BLOODY VALENTINE ───
q(495, 4, \"Какая ирландская группа записала «Loveless» — шедевр шугейза 1991 года?\", \"My Bloody Valentine\", [\"Ride\", \"Slowdive\", \"The Jesus and Mary Chain\"],
  \"Which Irish band recorded 'Loveless', a 1991 shoegaze masterpiece?\", \"My Bloody Valentine\", [\"Ride\", \"Slowdive\", \"The Jesus and Mary Chain\"],
  \"Loveless стоил £250 000 — разорил лейбл Creation Records. Кевин Шилдс — перфекционист.\", \"Loveless cost £250,000 — bankrupted Creation Records. Shields is a perfectionist.\")

# ─── RIDE ───
q(496, 4, \"Какая оксфордская группа записала «Vapour Trail» — классику шугейза?\", \"Ride\", [\"My Bloody Valentine\", \"Slowdive\", \"Swervedriver\"],
  \"Which Oxford band recorded 'Vapour Trail', a shoegaze classic?\", \"Ride\", [\"My Bloody Valentine\", \"Slowdive\", \"Swervedriver\"],
  \"Ride — Энди Белл и группа. Nowhere (1990) — эпоха шугейза.\", \"Ride — Bell and band. Nowhere defined shoegaze.\")

# ─── SLOWDIVE ───
q(497, 4, \"Какая группа записала «Alison» — эфирный шугейз-гимн?\", \"Slowdive\", [\"My Bloody Valentine\", \"Ride\", \"Mojave 3\"],
  \"Which band recorded 'Alison', an ethereal shoegaze anthem?\", \"Slowdive\", [\"My Bloody Valentine\", \"Ride\", \"Mojave 3\"],
  \"Slowdive — Нил Халстед. Souvlaki (1993) — шугейз-классика.\", \"Slowdive — Halstead. Souvlaki is shoegaze classic.\")

# ─── COCTEAU TWINS ───
q(498, 4, \"Какой шотландский дуэт записал «Heaven or Las Vegas» — дрим-поп-гимн?\", \"Cocteau Twins\", [\"Slowdive\", \"This Mortal Coil\", \"Lush\"],
  \"Which Scottish duo recorded 'Heaven or Las Vegas', a dream-pop anthem?\", \"Cocteau Twins\", [\"Slowdive\", \"This Mortal Coil\", \"Lush\"],
  \"Элизабет Фрейзер — вокал с непонятными текстами. Робин Гатри — гитара.\", \"Fraser sings in her own language. Guthrie plays guitar.\")

# ─── LUSH ───
q(499, 4, \"Какая британская группа с Эммой Андерсон записала «De-Luxe»?\", \"Lush\", [\"Cocteau Twins\", \"Slowdive\", \"Ride\"],
  \"Which British band with Emma Anderson recorded 'De-Luxe'?\", \"Lush\", [\"Cocteau Twins\", \"Slowdive\", \"Ride\"],
  \"Lush — Мики Берени и Эмма Андерсон. Split (1994) — их классика.\", \"Lush — Berenyi and Anderson. Split is their classic.\")

# ─── SPIRITUALIZED ───
q(500, 4, \"Какая группа Джейсона Пирса записала «Ladies and Gentlemen We Are Floating in Space»?\", \"Spiritualized\", [\"Spacemen 3\", \"The Verve\", \"Primal Scream\"],
  \"Which Jason Pierce band recorded 'Ladies and Gentlemen We Are Floating in Space'?\", \"Spiritualized\", [\"Spacemen 3\", \"The Verve\", \"Primal Scream\"],
  \"Пирс после Spacemen 3 создал Spiritualized. Апьбом 1997 года — Нью-эйдж-рок-гимн.\", \"Pierce formed Spiritualized after Spacemen 3. Their 1997 album is a space-rock anthem.\")