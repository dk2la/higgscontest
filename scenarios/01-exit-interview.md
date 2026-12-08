# Exit Interview (рабочее название)

- **Статус:** черновик
- **Модель / режим Higgsfield:** не выбраны
- **Формат:** 16:9, 55–60 секунд, трейлер
- **Слоган:** «Ваш отзыв очень важен для нас.»

## Идея

Колл-центр, который звонит людям за минуту до смерти и собирает фидбек о прожитой жизни: как прошла, что бы поменяли, хотят ли переродиться. Оператор не знает, кому звонит, — он просто нажимает кнопку. Девушка, которая обожает свою жизнь, приходит туда на стажировку, и её первый звонок попадает на её собственный телефон.

Зритель должен уйти с одним ощущением: она только что позвонила себе — и знает, что бывает после звонка.

## Визуальный язык

- **Стиль:** бумажная аппликация, слоистые вырезанные фигуры, видимая фактура бумаги, мягкие тени между слоями, лёгкий эффект покадровой анимации.
- **Офис:** тёмные тона, серо-синяя и графитовая бумага. Свет точечный, от ламп и мониторов.
- **Жизнь героини:** насыщенные цвета — коралловый, жёлтый, бирюзовый.
- **Главный приём:** героиня остаётся единственным цветным пятном в сером офисе. В последнем кадре цвет начинает из неё уходить.
- **Смерть не показываем:** только свет фар, обрыв звука и упавший телефон. Так сильнее и безопаснее для модерации.

## Звук

| Отрезок | Музыка и шумы |
|---------|---------------|
| 0–11 с  | Почти тишина: гул лампы, голос оператора, низкий пульс |
| 11–20 с | Проявляется гул офиса, пульс нарастает, обрывается на нажатии клавиши |
| 20–31 с | Резкий контраст: живой, быстрый бит под монтаж жизни |
| 31–48 с | Бит глохнет, возвращается давящий низкий пульс, тикают клавиатуры |
| 48–56 с | Только вибрация телефона, потом полная тишина |
| 56–60 с | Один удар на титре |

## Персонажи

- **Ася (рабочее имя)** — стажёрка, около 22 лет. Яркая одежда, живая мимика, всё время в движении.
- **Оператор** — мужчина около 40 лет, уставший, говорит ровно и вежливо, как по скрипту.
- **Босс** — сухой, доброжелательный, объясняет работу так, будто это продажа страховок.
- **Абонент** — мужчина около 50 лет на вечерней улице.

## Ассеты, которые нужно подготовить

- `assets/characters/` — листы персонажей: Ася, оператор, босс, абонент
- `assets/locations/` — офис колл-центра (общий план и рабочее место), вечерняя улица
- `assets/props/` — гарнитура, пульт с кнопкой «Позвонить», телефон Аси
- `assets/references/` — стилевые референсы бумажной аппликации и тёмного офиса

## Общий стилевой блок для промптов

Добавляется в конец каждого промпта:

```
paper cutout animation style, layered handcrafted paper figures, visible paper
texture and fibers, soft shadows between paper layers, subtle stop-motion feel,
cinematic lighting, shallow depth of field
```

## Шоты

### Часть A. Холодное открытие (0–20 с)

#### A1 — Оператор, вид с пола (0–4 с)

- **Промпт:** `Extreme low angle from floor level, wide-angle lens. A tired male call-center operator in a headset with microphone sits at a desk, lit by a single pool of light, everything around him in total darkness. Dark graphite and blue-grey paper tones.`
- **Камера:** медленно поднимается от пола.
- **Реплика (оператор):** «…и последний вопрос. Если бы вы могли прожить её заново — вы бы что-нибудь изменили?»

#### A2 — Абонент на улице (4–7 с)

- **Промпт:** `Evening city street, a man in his fifties walks along the sidewalk holding a phone to his ear, warm streetlights, he smiles thoughtfully.`
- **Камера:** средний план, идёт рядом с ним.
- **Реплика (абонент):** «Я бы чаще звонил маме.»

#### A3 — Камера поднимается (7–11 с)

- **Промпт:** `Camera keeps rising to the operator's eye level. He types the answer on a keyboard without any emotion, monitor glow on his face, darkness around.`
- **Камера:** продолжает подъём из A1, до уровня лица.
- **Реплика (оператор):** «Записал. Спасибо за ваш фидбек.»

#### A4 — Открывается офис (11–15 с)

- **Промпт:** `Camera rises above the operator and reveals a small dim call-center office: rows of desks, tired operators in headsets, someone drinking coffee, two coworkers chatting, monitors glowing in the dark.`
- **Камера:** подъём и отъезд, общий план.
- **Звук:** появляется гул офиса.

#### A5 — Конец звонка (15–18 с)

- **Промпт:** `Close-up of the operator's face, then his finger pressing a single key on the keyboard.`
- **Реплика (оператор):** «Удачи вам в следующей жизни.»
- **Реплика (абонент, в трубке):** «В какой?..» — обрывается щелчком.

#### A6 — После звонка (18–20 с)

- **Промпт:** `The man on the street lowers his phone, puzzled. Bright car headlights flood the frame from the side until it is completely white.` Затем: `A phone lies on wet asphalt, screen glowing "Call ended", a paper leaf drifts past.`
- **Звук:** на нажатии клавиши музыка обрывается, секунда тишины.
- **Заметки:** самого наезда в кадре нет.

### Часть B. Жизнь Аси (20–31 с)

Быстрый монтаж, по 2 секунды на кадр, всё в ярких цветах.

#### B1 — Велосипед (20–22 с)

- **Промпт:** `A young woman in a bright coral jacket rides a bicycle fast through a sunny colorful city, hair flying, laughing. Vivid saturated paper colors.`

#### B2 — Друзья (22–24 с)

- **Промпт:** `The same young woman laughing with friends at a crowded cafe table, hands, cups, confetti of colorful paper.`

#### B3 — Крыша (24–26 с)

- **Промпт:** `She dances on a rooftop at sunset with string lights, city skyline behind her.`

#### B4 — Море (26–28 с)

- **Промпт:** `She runs into the sea at dawn with her arms wide open, paper waves splashing.`

#### B5 — Голосовое (28–31 с)

- **Промпт:** `She walks down a bright street recording a voice message on her phone, beaming.`
- **Реплика (Ася):** «Меня взяли на стажировку! Понятия не имею, чем они занимаются!»

### Часть C. Первый день (31–41 с)

#### C1 — Дверь (31–34 с)

- **Промпт:** `A door opens into the dark grey call-center office. The young woman in the coral jacket steps in — the only colored figure in a monochrome paper world.`
- **Звук:** бит глохнет, как будто закрыли дверь.

#### C2 — Проход с боссом (34–38 с)

- **Промпт:** `She walks between rows of desks next to a dry, neatly dressed boss who gestures at the operators. Tracking shot from the front.`
- **Реплика (босс):** «Всё просто. Звоним, спрашиваем, как прошла жизнь, записываем.»
- **Реплика (Ася):** «А потом?»

#### C3 — Лица операторов (38–41 с)

- **Промпт:** `Slow pan across exhausted operators in headsets staring at their monitors, grey paper faces, one of them glances at her and looks away.`
- **Реплика (босс, за кадром):** «А потом — следующий звонок.»

### Часть D. Кнопка (41–48 с)

#### D1 — Переписка (41–44 с)

- **Промпт:** `She sits down at an empty desk and quickly texts on her phone, smiling. Her bright bag stands on the desk.`
- **Текст на экране телефона:** «первый день. тут все как зомби 😅»

#### D2 — Гарнитура (44–46 с)

- **Промпт:** `She puts the phone into her bag, puts on a headset and looks at a console with one large button labeled "CALL".`

#### D3 — Нажатие (46–48 с)

- **Промпт:** `Extreme close-up: her finger with bright nail polish presses the large "CALL" button, the button lights up.`
- **Звук:** гудок в гарнитуре.

### Часть E. Звонок (48–56 с)

#### E1 — Вибрация (48–50 с)

- **Промпт:** `Close-up of her bright bag on the desk. Something inside starts vibrating, the bag trembles on the paper surface.`
- **Звук:** музыка пропадает, остаётся только вибрация.

#### E2 — Unknown (50–52 с)

- **Промпт:** `She takes out her phone. The screen shows an incoming call from "Unknown". Her smile fades.`

#### E3 — Тишина (52–54 с)

- **Промпт:** `She slowly raises the phone to her ear while still wearing the headset. Close-up on her face, the office behind her out of focus.`
- **Звук:** полная тишина.

#### E4 — Свой голос (54–56 с)

- **Промпт:** `Extreme close-up of her eyes widening in realization. The coral color of her jacket begins to fade to grey.`
- **Реплика (Ася, в телефон):** «Добрый день…»
- **Звук:** в гарнитуре с небольшой задержкой её же голос: «Добрый день…»

### Часть F. Титр (56–60 с)

- Резкий уход в чёрное на её вдохе.
- Название белой бумагой по чёрному, один удар в музыке.
- Ниже слоган: «Ваш отзыв очень важен для нас.»

## Открытые вопросы

- Название: «Exit Interview» — рабочий вариант.
- Язык реплик: сейчас русский; для международного конкурса, возможно, нужен английский или субтитры.
- Стилевые референсы не получены — блок «Визуальный язык» написан по описанию, без них.

## Результаты

Пока нет.
