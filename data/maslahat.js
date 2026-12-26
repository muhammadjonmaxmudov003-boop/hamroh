/* Holatga qarab qilinadigan ishlar va sodda maslahatlar. Har bir matn: [uz, ru, en].
   Bu UMUMIY maslahat — universitetning oʻz talabi har doim ustun. */
window.HMASLAHAT=(()=>{
const g={cs:"tech",ai:"tech",ee:"tech",mech:"tech",civil:"tech",chem:"tech",math:"sci",phys:"sci",bio:"sci",env:"sci",agri:"sci",med:"med",pharm:"med",econ:"biz",biz:"biz",tour:"biz",law:"soc",ir:"soc",psy:"soc",edu:"soc",journ:"soc",lang:"soc",arch:"art",design:"art",sport:"sport"};
const focus={
tech:[["Matematika, fizika va informatika baholaringiz","Оценки по математике, физике и информатике","Your grades in maths, physics and computing"],
 ["Oʻzingiz qilgan loyiha: kod, sxema, robot, qurilma","Свой проект: код, схема, робот, устройство","A project you built yourself: code, circuit, robot or device"],
 ["Muammoni mustaqil yecha olishingiz","Умение самостоятельно решать задачи","Solving problems on your own"],
 ["Olimpiada, laboratoriya yoki ustaxona tajribasi","Олимпиады, опыт в лаборатории или мастерской","Olympiads, lab or workshop experience"]],
sci:[["Asosiy fanlardan yuqori baholar","Высокие оценки по профильным предметам","Strong grades in the core subjects"],
 ["Tajriba va laboratoriya ishlari","Опыты и лабораторные работы","Experiments and lab work"],
 ["Maʼlumotni tahlil qilib, xulosa chiqara olishingiz","Умение анализировать данные и делать выводы","Analysing data and drawing conclusions"],
 ["Konferensiya, maqola yoki ilmiy toʻgarak","Конференции, статьи или научный кружок","Conferences, papers or a science club"]],
med:[["Biologiya va kimyo baholaringiz","Оценки по биологии и химии","Your grades in biology and chemistry"],
 ["Bemorlar yoki muhtojlarga yordam tajribasi, koʻngillilik","Опыт помощи людям, волонтёрство","Volunteering and experience helping people"],
 ["Masʼuliyat va chidamlilik","Ответственность и выдержка","Responsibility and resilience"],
 ["Odamlar bilan muloqot qila olish","Умение общаться с людьми","Communicating with people"]],
biz:[["Matematika va tahliliy fikrlash","Математика и аналитическое мышление","Maths and analytical thinking"],
 ["Liderlik: jamoani boshqargan holatingiz","Лидерство: когда вы руководили командой","Leadership: a time you led a team"],
 ["Ish yoki real loyiha tajribasi","Опыт работы или реального проекта","Work or real project experience"],
 ["Natija raqamda: qancha, necha kishi, qancha vaqt","Результат в цифрах: сколько, кому, за какой срок","Results in numbers: how much, how many, how long"]],
soc:[["Yaxshi yozma ish va dalil keltira olish","Грамотные письменные работы и аргументы","Good writing and argument"],
 ["Mavzuga qiziqib oʻqigan kitob va manbalaringiz","Что вы читали по теме из интереса","What you have read about the subject out of interest"],
 ["Jamoat ishlari va koʻngillilik","Общественная работа и волонтёрство","Community work and volunteering"],
 ["Chet tillari","Иностранные языки","Foreign languages"]],
art:[["Portfolio — eng muhimi","Портфолио — самое главное","Your portfolio matters most"],
 ["Gʻoyadan natijagacha boʻlgan jarayon, eskizlar","Путь от идеи до результата, эскизы","The process from idea to result, sketches"],
 ["Oʻz uslubingiz va mustaqil ishlaringiz","Свой стиль и самостоятельные работы","Your own style and independent work"],
 ["Tanqidni qabul qilib, ishni yaxshilay olish","Умение принять критику и улучшить работу","Taking feedback and improving your work"]],
sport:[["Sport natijalari va sertifikatlar","Спортивные результаты и сертификаты","Sport results and certificates"],
 ["Intizom va muntazam mashgʻulot","Дисциплина и регулярные тренировки","Discipline and regular training"],
 ["Murabbiylik yoki jamoa sardorligi","Тренерство или капитанство","Coaching or captaincy"],
 ["Fan baholaringiz","Оценки по предметам","Your academic grades"]],
any:[["Fan baholaringiz","Ваши оценки","Your grades"],["Mustaqil loyiha yoki tashabbus","Свой проект или инициатива","Your own project or initiative"],["Masʼuliyat va intilish","Ответственность и стремление","Responsibility and drive"]]};
const T={
req:{t:["Talablarni oʻqib chiqing","Прочитайте требования","Read the requirements"],how:[
 ["Universitet rasmiy sahifasida dasturingizni toping.","Найдите свою программу на официальном сайте университета.","Find your programme on the university’s official site."],
 ["Yozib oling: kerakli hujjatlar, til balli, oxirgi sana, toʻlov.","Выпишите: документы, балл по языку, срок, взнос.","Note down the documents, language score, deadline and fee."],
 ["Tushunmaganingizni qabul boʻlimiga email orqali soʻrang.","Непонятное спросите у приёмной комиссии по email.","Email the admissions office about anything unclear."]]},
docs:{t:["Hujjatlarni tayyorlang","Подготовьте документы","Prepare your documents"],how:[
 ["«Hujjatlar» boʻlimini oching va roʻyxatdagilarni birma-bir yuklang.","Откройте раздел «Документы» и загружайте файлы из списка по одному.","Open the Documents section and upload the listed files one by one."],
 ["Har bir hujjat yonidagi «!» nega kerakligini tushuntiradi.","Значок «!» рядом объясняет, зачем нужен документ.","The “!” next to each one explains why it is needed."],
 ["Apostil va tarjima bir necha hafta olishi mumkin — erta boshlang.","Апостиль и перевод могут занять несколько недель — начните заранее.","Apostille and translation can take weeks, so start early."]]},
rec:{up:"Tavsiyanoma",focus:1,msg:1,t:["Tavsiya xati","Рекомендательное письмо","Recommendation letter"],how:[
 ["Sizni yaxshi taniydigan, ishingizni koʻrgan oʻqituvchi yoki professorni tanlang. Unvoni emas, sizni bilishi muhim.","Выберите преподавателя, который хорошо вас знает и видел вашу работу. Важнее это, а не звание.","Pick a teacher or professor who knows you and has seen your work. That matters more than their title."],
 ["Muddatdan kamida 4 hafta oldin, odob bilan soʻrang.","Попросите вежливо минимум за 4 недели до срока.","Ask politely at least 4 weeks before the deadline."],
 ["Unga CV, motivatsion xat qoralamasi, baholaringiz va universitet nomini bering.","Дайте ему CV, черновик мотивационного письма, оценки и название университета.","Give them your CV, a draft motivation letter, your grades and the university name."],
 ["2–3 ta aniq misol eslatib qoʻying: qaysi loyiha, qanday natija.","Напомните 2–3 конкретных примера: какой проект, какой результат.","Remind them of 2–3 concrete examples: which project, what result."],
 ["Koʻp universitetda xatni oʻqituvchining oʻzi yuboradi. Portalga uning emailini yozing va yuborganini soʻrab qoʻying.","Часто письмо отправляет сам преподаватель. Укажите его email на портале и уточните, отправил ли.","Often the teacher sends it directly. Enter their email in the portal and check it was sent."]],
 tip:["Xatni oʻzingiz yozib, imzolatmang — buni sezishadi va ariza bekor qilinishi mumkin.","Не пишите письмо сами под чужую подпись — это замечают, и заявку могут аннулировать.","Never write the letter yourself for someone to sign. It can be spotted and void your application."]},
cv:{up:"CV",focus:1,t:["CV (rezyume)","CV (резюме)","CV (résumé)"],how:[
 ["1–2 sahifa. Tepada ism, email, telefon.","1–2 страницы. Сверху имя, email, телефон.","1–2 pages, with name, email and phone at the top."],
 ["Tartib: taʼlim → loyihalar va tajriba → yutuqlar → koʻnikma va tillar.","Порядок: образование → проекты и опыт → достижения → навыки и языки.","Order: education → projects and experience → achievements → skills and languages."],
 ["Har bir ishga natija yozing: nima qildingiz va nima chiqdi.","У каждого пункта — результат: что сделали и что получилось.","Give each item a result: what you did and what came of it."],
 ["Yoʻnalishga aloqador narsani yuqoriga chiqaring.","Самое близкое к направлению поднимите наверх.","Move what fits the field to the top."]],
 tip:["Faqat haqiqatni yozing — suhbatda har bir qator soʻralishi mumkin.","Пишите только правду — на интервью могут спросить о каждой строке.","Write only what is true. Any line may be asked about at interview."]},
mot:{up:"MX",focus:1,t:["Motivatsion xat","Мотивационное письмо","Motivation letter"],how:[
 ["1-xatboshi: nega shu yoʻnalish — bitta aniq voqea bilan.","Абзац 1: почему это направление — на одном конкретном случае.","Paragraph 1: why this field, told through one real moment."],
 ["2-xatboshi: nima qilgansiz — loyiha, baho, tajriba.","Абзац 2: что вы уже сделали — проекты, оценки, опыт.","Paragraph 2: what you have done: projects, grades, experience."],
 ["3-xatboshi: nega aynan shu universitet — dasturdagi 2 ta fan yoki laboratoriya nomini yozing.","Абзац 3: почему этот университет — назовите 2 курса или лабораторию программы.","Paragraph 3: why this university. Name two courses or a lab."],
 ["4-xatboshi: tugatgach nima qilmoqchisiz.","Абзац 4: что будете делать после.","Paragraph 4: what you plan to do afterwards."],
 ["Uzunligini universitet talabidan tekshiring (koʻpincha 1 sahifa) va boshqaga oʻqitib koʻring.","Проверьте требуемый объём (обычно 1 страница) и дайте кому-то прочитать.","Check the required length (often one page) and have someone read it."]],
 tip:["Har bir universitetga alohida yozing. Tayyor shablon va AI yozgan matn darrov seziladi.","Для каждого университета пишите отдельно. Шаблон и текст от ИИ сразу заметны.","Write a new one for each university. Templates and AI-written text stand out."]},
rp:{up:"ResearchProposal",focus:1,t:["Tadqiqot rejasi","Исследовательский план","Research proposal"],how:[
 ["Ilmiy rahbar boʻlishi mumkin professorning soʻnggi maqolalarini oʻqing.","Прочитайте свежие статьи возможного руководителя.","Read recent papers by a possible supervisor."],
 ["Yozing: muammo, savol, usul, kutilgan natija, taxminiy jadval.","Опишите: проблему, вопрос, метод, ожидаемый результат, график.","Cover the problem, question, method, expected result and timeline."],
 ["Topshirishdan oldin professorga qisqa email bilan yozib koʻring.","До подачи напишите профессору короткое письмо.","Send the professor a short email before applying."]]},
portal:{t:["Ariza portalida hisob oching","Заведите кабинет на портале","Open an account on the application portal"],how:[
 ["Faqat universitetning rasmiy sahifasidagi havoladan kiring.","Входите только по ссылке с официального сайта университета.","Use only the link on the university’s official site."],
 ["Pasportdagidek ism va familiya yozing.","Пишите имя и фамилию как в паспорте.","Type your name exactly as in your passport."],
 ["Login va parolni xavfsiz saqlang.","Надёжно сохраните логин и пароль.","Keep your login and password safe."]]},
fee:{t:["Ariza toʻlovini toʻlang","Оплатите взнос за заявку","Pay the application fee"],how:[
 ["Summani va toʻlov usulini rasmiy sahifadan tekshiring.","Проверьте сумму и способ оплаты на официальном сайте.","Check the amount and method on the official page."],
 ["Toʻlovdan ozod qilish (fee waiver) bor-yoʻqligini soʻrang.","Узнайте, можно ли получить освобождение от взноса.","Ask whether a fee waiver is available."],
 ["Chekni saqlab qoʻying.","Сохраните квитанцию.","Keep the receipt."]],tip:["Toʻlovi yoʻq universitet boʻlsa, «Bajarildi» ni bosing.","Если взноса нет, нажмите «Выполнено».","If there is no fee, just tap “Done”."]},
sent:{t:["Arizani topshiring","Подайте заявку","Submit the application"],how:[
 ["Yuborishdan oldin har bir maydon va faylni qayta tekshiring.","Перед отправкой перепроверьте все поля и файлы.","Check every field and file before sending."],
 ["Muddatdan bir necha kun oldin yuboring — portal oxirgi kuni sekin ishlashi mumkin.","Отправьте за несколько дней — в последний день портал может тормозить.","Send a few days early. Portals can be slow on the last day."],
 ["Tasdiq emailini saqlang.","Сохраните письмо-подтверждение.","Save the confirmation email."]]},
mail:{t:["Tasdiq emailini tekshiring","Проверьте письмо-подтверждение","Check the confirmation email"],how:[
 ["Spam papkasini ham koʻring.","Загляните и в спам.","Look in the spam folder too."],["1–2 kunda kelmasa, qabul boʻlimiga yozing.","Если не пришло за 1–2 дня, напишите в приёмную.","If nothing arrives in 1–2 days, write to admissions."]]},
check:{t:["Portalni haftada bir tekshiring","Раз в неделю проверяйте портал","Check the portal once a week"],how:[
 ["Qoʻshimcha hujjat soʻralmaganini koʻring.","Посмотрите, не запросили ли документы.","See whether extra documents are requested."],["Tavsiya xati yetib borganini tekshiring.","Убедитесь, что рекомендация дошла.","Make sure your reference has arrived."]]},
grant:{t:["Grant va stipendiyaga topshiring","Подайтесь на грант или стипендию","Apply for a grant or scholarship"],how:[
 ["«Grantlar» boʻlimidan mosini tanlang — muddati alohida boʻladi.","Выберите в разделе «Гранты» — у них свои сроки.","Pick one in the Grants section. They have their own deadlines."],["Javob kutib oʻtirmang, grantni parallel tayyorlang.","Не ждите ответа, готовьте грант параллельно.","Don’t wait for the decision; prepare in parallel."]]},
talk:{t:["Suhbat (interview) ga tayyorlaning","Подготовьтесь к интервью","Prepare for an interview"],how:[
 ["Nega shu yoʻnalish, nega shu universitet, rejangiz — 1 daqiqalik javob tayyorlang.","Почему направление, почему университет, планы — ответы на 1 минуту.","Why this field, why this university, your plans: one-minute answers."],["Arizada yozgan har bir narsani tushuntira oling.","Умейте объяснить всё, что написали в заявке.","Be able to explain everything you wrote."]]},
money:{t:["Moliyaviy hujjatni boshlang","Начните финансовые документы","Start your financial documents"],how:[
 ["Viza uchun qancha mablagʻ koʻrsatish kerakligini elchixona saytidan bilib oling.","Узнайте на сайте посольства, какую сумму нужно показать для визы.","Find on the embassy site how much money the visa requires."],["Bank maʼlumotnomasi va kafil hujjatini oldindan rejalang.","Заранее спланируйте справку из банка и спонсорские документы.","Plan the bank statement and sponsor papers ahead."]]},
backup:{t:["Zaxira variant qoʻshing","Добавьте запасной вариант","Add a backup option"],how:[["Muddati ochiq, talabi sizga mos yana 1–2 universitet toping.","Найдите ещё 1–2 университета с открытым сроком и подходящими условиями.","Find 1–2 more universities with open deadlines that fit you."]]},
read:{t:["Xatni diqqat bilan oʻqing","Внимательно прочитайте письмо","Read the message carefully"],how:[["Nima soʻralyapti, qaysi shaklda va qachongacha — yozib oling.","Выпишите: что просят, в какой форме и до какого числа.","Note what is asked, in what form and by when."],["Sanani yuqoridagi «Imtihon yoki talab muddati» ga kiriting.","Введите дату выше в поле «Срок экзамена или требования».","Enter the date above under “Exam or requirement date”."]]},
prep:{focus:1,t:["Talabni tayyorlang","Подготовьте требование","Prepare the requirement"],how:[["Imtihon boʻlsa: namuna savollarni rasmiy saytdan oling.","Если экзамен: возьмите примеры заданий на официальном сайте.","For a test: get sample questions from the official site."],["Suhbat boʻlsa: ovoz chiqarib mashq qiling.","Если интервью: тренируйтесь вслух.","For an interview: practise aloud."],["Hujjat boʻlsa: aynan soʻralgan formatda tayyorlang.","Если документ: сделайте строго в нужном формате.","For a document: use exactly the format requested."]]},
send:{t:["Yuboring va tasdiqni saqlang","Отправьте и сохраните подтверждение","Send it and keep proof"],how:[["Muddatdan oldin yuboring va qabul qilinganini tekshiring.","Отправьте заранее и убедитесь, что получено.","Send early and check it was received."]]},
cond:{t:["Shartlarni aniq yozib oling","Запишите условия точно","Write the conditions down"],how:[["Xatdagi har bir shart va sanasini «Eslatma» ga yozing.","Внесите каждое условие и дату в «Заметку».","Put every condition and date in the note."]]},
meet:{t:["Shartni bajaring","Выполните условие","Meet the condition"],how:[["Odatda til balli, yakuniy baho yoki diplom boʻladi.","Обычно это балл по языку, итоговые оценки или диплом.","Usually a language score, final grades or a diploma."],["Imtihon sanasiga erta yoziling.","Запишитесь на экзамен заранее.","Book any test early."]]},
proof:{t:["Isbot hujjatini yuboring","Отправьте подтверждающий документ","Send the proof"],how:[["Universitet koʻrsatgan yoʻl bilan yuboring va tasdiq soʻrang.","Отправьте указанным способом и попросите подтверждение.","Send it the way the university asks and request confirmation."]]},
confirm:{t:["Taklifni tasdiqlang","Подтвердите предложение","Accept the offer"],how:[["Javob muddatini yuqorida yozib qoʻying.","Запишите срок ответа выше.","Note the reply date above."],["Faqat portaldagi rasmiy tugma yoki xatdagi yoʻl bilan tasdiqlang.","Подтверждайте только через портал или способом из письма.","Confirm only through the portal or as the letter says."]]},
dep:{t:["Depozit shartini tekshiring","Проверьте условия депозита","Check the deposit terms"],how:[["Qaytish shartini yozma soʻrang.","Условия возврата запросите письменно.","Get the refund terms in writing."],["Faqat universitet hisobiga toʻlang. Vositachiga yubormang.","Платите только на счёт университета, не посреднику.","Pay only the university’s account, never a middleman."]]},
letter:{up:"QabulXati",t:["Qabul xatini saqlang","Сохраните письмо о зачислении","Save the offer letter"],how:[["Asl faylni yuklab, nusxasini ham saqlang — viza uchun kerak.","Загрузите оригинал и сохраните копию — нужен для визы.","Upload the original and keep a copy; the visa needs it."]]},
home:{t:["Turar joy qidiring","Ищите жильё","Look for housing"],how:[["Avval universitet yotoqxonasiga ariza bering.","Сначала подайтесь в общежитие университета.","Apply for university housing first."],["Koʻrmagan uyga oldindan pul yubormang.","Не переводите деньги за жильё, которое не видели.","Never pay in advance for a place you haven’t verified."]]},
visa:{t:["Vizaga hujjat topshiring","Подайте на визу","Apply for the visa"],how:[["Elchixona roʻyxatini rasmiy saytdan oling.","Возьмите список документов на сайте посольства.","Take the document list from the embassy site."],["Navbatga erta yoziling — joylar tez tugaydi.","Запишитесь заранее — слоты быстро заканчиваются.","Book an appointment early; slots go fast."]]},
insur:{t:["Sugʻurta va chipta","Страховка и билет","Insurance and ticket"],how:[["Viza sanasi aniq boʻlgach chipta oling.","Берите билет, когда ясна виза.","Buy the ticket once the visa is certain."],["Sugʻurta talabini universitet sahifasidan tekshiring.","Проверьте требования к страховке на сайте университета.","Check the insurance rules on the university site."]]},
why:{t:["Rad sababini aniqlang","Выясните причину отказа","Find out why"],how:[["Xatni oʻqing; sabab yozilmagan boʻlsa, odob bilan soʻrang.","Прочитайте письмо; если причины нет, вежливо спросите.","Read the letter; if no reason is given, ask politely."],["Apellyatsiya bormi va muddati qachon — rasmiy saytdan tekshiring.","Есть ли апелляция и в какой срок — проверьте на сайте.","Check on the official site whether you can appeal and by when."]]},
other:{t:["Boshqa ochiq universitetga topshiring","Подайте в другой открытый университет","Apply somewhere still open"],how:[["«Mos universitetlar» dan muddati ochiqlarini tanlang. Hujjatlaringiz saqlanib turibdi.","Выберите в «Подходящих университетах» с открытым сроком. Документы сохранены.","Pick open ones from your matches. Your documents are saved."]]},
improve:{focus:1,t:["Keyingi arizani kuchaytiring","Усильте следующую заявку","Strengthen the next application"],how:[["Motivatsion xatni qayta yozing va yangi loyiha yoki til ballini qoʻshing.","Перепишите письмо, добавьте новый проект или балл по языку.","Rewrite your letter and add a new project or language score."]]}};

/* Magistratura va PhD uchun alohida matnlar */
const lv={
focus:{M:[["Bakalavr diplom ishi yoki katta kurs loyihasi","Дипломная или крупная курсовая работа бакалавра","Your bachelor’s thesis or a major course project"],
 ["Sohadagi ish yoki amaliyot tajribasi","Работа или практика по специальности","Work or internship experience in the field"]],
D:[["Ilmiy maqola, konferensiya yoki diplom ishi natijalari","Статьи, конференции или результаты диссертации","Papers, conferences or thesis results"],
 ["Tadqiqot qiziqishingiz professor yoʻnalishiga mosligi","Совпадение ваших интересов с темой руководителя","How your research interest matches the supervisor’s work"],
 ["Tadqiqot usullari va asboblarini bilishingiz","Владение методами и инструментами исследования","Command of research methods and tools"]]},
how:{
rec:{B:{0:["Sizni yaxshi taniydigan, ishingizni koʻrgan maktab yoki litsey oʻqituvchisini tanlang (odatda yoʻnalishga yaqin fandan).","Выберите школьного или лицейского учителя, который хорошо вас знает (обычно по профильному предмету).","Pick a school or lyceum teacher who knows you well, usually in a subject close to your field."]},
 M:{0:["Odatda 2 ta xat soʻraladi: diplom ishi rahbari va asosiy fan professori (yoki ish joyidagi rahbar).","Обычно нужны 2 письма: научный руководитель диплома и преподаватель профильного предмета (или начальник с работы).","Usually two letters: your thesis supervisor and a professor of a core subject (or a manager at work)."]},
 D:{0:["Odatda 2–3 ta xat soʻraladi. Kamida bittasi tadqiqotingizni koʻrgan ilmiy rahbardan boʻlsin.","Обычно нужны 2–3 письма. Хотя бы одно — от руководителя, видевшего вашу исследовательскую работу.","Usually 2–3 letters. At least one should come from a supervisor who has seen your research."]}},
cv:{M:{1:["Tartib: taʼlim (diplom ishi mavzusi bilan) → tajriba va loyihalar → koʻnikmalar, dasturlar, tillar.","Порядок: образование (с темой диплома) → опыт и проекты → навыки, программы, языки.","Order: education (with thesis topic) → experience and projects → skills, software, languages."]},
 D:{0:["Akademik CV: 2–3 sahifa boʻlishi mumkin.","Академическое CV может занимать 2–3 страницы.","An academic CV may run to 2–3 pages."],
  1:["Tartib: taʼlim → tadqiqot tajribasi → maqola va konferensiyalar → dars berish → koʻnikmalar.","Порядок: образование → исследования → статьи и конференции → преподавание → навыки.","Order: education → research → publications and conferences → teaching → skills."]}},
mot:{M:{0:["1-xatboshi: bakalavrda nimani oʻrgandingiz va endi nimani chuqurlashtirmoqchisiz.","Абзац 1: что вы изучили в бакалавриате и что хотите углубить.","Paragraph 1: what you studied for your bachelor’s and what you want to deepen."],
  1:["2-xatboshi: diplom ishi, loyiha va ish tajribangiz — aniq natijalar bilan.","Абзац 2: диплом, проекты и опыт работы — с конкретными результатами.","Paragraph 2: your thesis, projects and work, with concrete results."]},
 D:{0:["1-xatboshi: tadqiqot qiziqishingiz va unga qanday kelganingiz.","Абзац 1: ваш научный интерес и как вы к нему пришли.","Paragraph 1: your research interest and how you came to it."],
  1:["2-xatboshi: tadqiqot tajribangiz — nima qildingiz, qanday usul, qanday natija.","Абзац 2: исследовательский опыт — что делали, каким методом, с каким итогом.","Paragraph 2: your research experience: what, with which method, what result."],
  2:["3-xatboshi: nega aynan shu professor yoki laboratoriya — ularning ishini nomlab yozing.","Абзац 3: почему этот руководитель или лаборатория — назовите их работы.","Paragraph 3: why this supervisor or lab. Name their work."]}},
docs:{M:{3:["Hali bitirmagan boʻlsangiz, hozirgi transkript va oʻqish maʼlumotnomasi bilan topshirish mumkinligini tekshiring.","Если ещё не выпустились, проверьте, можно ли подать с текущим транскриптом и справкой об учёбе.","If you have not graduated yet, check whether a current transcript and enrolment certificate are enough."]},
 D:{3:["Magistr diplomi hali tayyor boʻlmasa, maʼlumotnoma bilan topshirish mumkinligini tekshiring.","Если диплом магистра ещё не готов, проверьте, примут ли справку.","If your master’s diploma is not ready, check whether a certificate is accepted."]}},
grant:{D:{0:["PhD oʻrni koʻpincha stipendiya bilan beriladi — moliyalashtirilgan oʻrin ekanini aniqlang.","Места PhD часто идут со стипендией — уточните, финансируется ли ваше.","PhD places often come with funding. Confirm whether yours is funded."],
  1:["Moliyalashtirilmagan boʻlsa, «Grantlar» boʻlimidan alohida stipendiya qidiring.","Если нет, ищите стипендию в разделе «Гранты».","If not, look for a scholarship in the Grants section."]}}},
word:{B:["bakalavriat","бакалавриат","bachelor’s"],M:["magistratura","магистратура","master’s"],D:["doktorantura (PhD)","аспирантура (PhD)","PhD"]}};
T.sup={msg:"sup",focus:1,t:["Ilmiy rahbar toping va yozing","Найдите руководителя и напишите ему","Find a supervisor and write to them"],how:[
 ["Universitet saytida mavzusi sizga yaqin professorlarni toping.","Найдите на сайте университета профессоров с близкой вам темой.","Find professors on the university site whose topic is close to yours."],
 ["2–3 ta soʻnggi maqolasini oʻqing.","Прочитайте 2–3 их свежие статьи.","Read 2–3 of their recent papers."],
 ["Qisqa email yozing va CV ni ilova qiling.","Напишите короткое письмо и приложите CV.","Send a short email with your CV attached."],
 ["2 haftada javob boʻlmasa, bir marta odob bilan eslating.","Если нет ответа за 2 недели, один раз вежливо напомните.","If there is no reply in two weeks, send one polite reminder."]],
 tip:["Bir xil xatni hammaga yubormang — har biriga uning ishidan bitta narsani yozing.","Не рассылайте одно письмо всем — упомяните работу каждого.","Don’t send one letter to everyone. Mention something from each person’s work."]};
const msgSup=["Hurmatli professor,\nMen {uni} universitetida {field} yoʻnalishi boʻyicha PhD qilmoqchiman. Sizning tadqiqotlaringiz meni qiziqtirdi, ayniqsa: ___.\nQisqacha tajribam: ___. CV ilovada. Yangi doktorant qabul qilasizmi?\nHurmat bilan, {name}",
"Уважаемый профессор!\nЯ хочу поступить в PhD в {uni} по направлению «{field}». Меня заинтересовали ваши исследования, особенно: ___.\nКоротко о моём опыте: ___. CV во вложении. Берёте ли вы новых аспирантов?\nС уважением, {name}",
"Dear Professor,\nI would like to do a PhD in {field} at {uni}. Your research interests me, especially: ___.\nMy background in brief: ___. My CV is attached. Are you taking new PhD students?\nKind regards,\n{name}"];
const flow={0:["req","sup","docs","rec","cv","mot","rp","portal","fee","sent"],1:["mail","check","grant","talk","money","backup"],2:["check","grant","talk","money","backup"],3:["read","prep","send"],4:["cond","meet","proof","dep","home"],5:["confirm","dep","letter","home","visa","insur"],6:["why","other","improve"]};
const msg=["Assalomu alaykum, hurmatli ustoz!\nMen {uni} universitetining {field} yoʻnalishi boʻyicha {level} dasturiga ariza topshirmoqchiman. Sizdan tavsiya xati yozib berishingizni soʻrasam boʻladimi? Oxirgi muddat: {date}.\nCV va baholarimni yuboraman. Vaqt ajratganingiz uchun oldindan rahmat.\nHurmat bilan, {name}",
"Здравствуйте, уважаемый преподаватель!\nЯ подаю заявку на программу «{level}» в {uni} по направлению «{field}». Не могли бы вы написать мне рекомендательное письмо? Крайний срок: {date}.\nПришлю CV и оценки. Заранее спасибо за ваше время.\nС уважением, {name}",
"Dear {title},\nI am applying to the {level} programme in {field} at {uni}. Would you be willing to write me a recommendation letter? The deadline is {date}.\nI will send my CV and grades. Thank you very much for your time.\nKind regards,\n{name}"];
return {g,focus,T,flow,msg,msgSup,lv}})();
