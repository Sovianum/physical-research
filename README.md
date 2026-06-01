# Реалистичный вход в самостоятельные вычислительные исследования по физике

## Краткий вывод

Если исходить из ваших ограничений — 6–10 часов в неделю, нежелание проходить абстрактные курсы “на будущее”, сильный backend/engineering-бэкграунд и интерес именно к физически содержательным, а не “просто data science” задачам, — то лучший первый проект у вас не в плазме и не в астрономии, а в геофизике: **ERA5 heatwave robustness**. У него есть открытые и зрелые данные, хорошо поддерживаемый Python-стек, естественная связь с физикой атмосферы и статистикой экстремумов, а главное — исследовательский вопрос там возникает сразу, потому что у heatwave нет единственного общепринятого определения, и выводы действительно зависят от baseline-периода, temperature metric, порога, длительности и пространственной агрегации. Это не искусственная “учебная” проблема: именно так и устроена реальная литература по heatwaves. citeturn16view0turn16view1turn18view4turn17view13turn8search16

Вторым проектом я бы ставил **1D MHD Alfvén wave benchmark**, а не PIC two-stream и не photonic-crystal FDTD. Причина не в том, что PIC или FDTD “хуже”, а в том, что линейная Alfvén-wave задача дает почти идеальный первый numerical-physics benchmark: есть аналитическая скорость волны, есть хорошо известная практика количественной валидации численных схем на линейных волнах, и это очень хорошо ложится на ваш опыт в газодинамике и инженерной физике. В отличие от PIC, вы не тратите первые недели на борьбу с particle noise, charge deposition и grid/timestep artifacts; в отличие от photonic-crystal FDTD, вы остаетесь ближе к continuum physics, MHD и wave propagation, а не уходите в более узкую ветку computational electromagnetics. citeturn16view16turn22search2turn22search6turn24view0turn24view1turn16view15turn16view14

Третьим направлением я бы делал **TESS detrending and injection-recovery**, а **GWOSC PSD sensitivity** оставил бы как следующий шаг после TESS, а не как первый astro-проект. У TESS есть зрелая публичная инфраструктура, простые пути доступа через MAST и Lightkurve, а injection-recovery — это не учебный трюк, а стандартный способ оценивать чувствительность и completeness транзитных пайплайнов. Но observational astronomy быстро заставляет вас разбирать систематики, contamination, cadence-quality flags, vetting diagnostics и ложные срабатывания; это интересная область, но как первый самостоятельный проект она чуть менее “чистая” и чуть сильнее рискует расползтись по фронту задач, чем ERA5 robustness или Alfvén benchmark. Для GWOSC этот риск еще выше: там PSD estimation и matched filtering очень быстро выводят вас в тонкие вопросы stationarity, windowing и bias в inference. citeturn16view6turn16view7turn30view0turn30view1turn16view8turn18view0turn17view15turn17view16turn18view5turn16view12turn16view13turn6search12

Если перевести это в практический план на полгода, то реалистичная цель — не “освоить всю вычислительную физику”, а выпустить **три разных, но связных артефакта**: один reproducible climate-analysis note по ERA5, один benchmark-repository по MHD waves и один sensitivity-study notebook/report по TESS. Если времени реально окажется ближе к 6 часам в неделю, то честный компромисс — сделать **две solid версии и третью MVP**, а не пытаться симулировать темп full-time исследователя. citeturn16view3turn36view4turn36view5

## Сравнение направлений и рекомендуемая последовательность

Ниже — **моя инженерно-научная оценка**, а не “объективная истина”. Она опирается на зрелость открытых данных и тулов: Copernicus/ERA5 и xarray/dask в геофизике, Athena/PLUTO/PlasmaPy/Meep/WarpX в вычислительной плазме и MHD, MAST/Lightkurve/Astropy/Batman/PyCBC/GWpy в астрофизике и GW. citeturn16view0turn16view1turn16view3turn16view5turn24view0turn24view1turn16view15turn16view16turn16view17turn16view6turn16view8turn16view10turn16view12turn16view13

| Направление | Физическая глубина | Совместимость с вашим бэкграундом | Объём новой математики на старте | Открытые данные/инфраструктура | Вычислительная сложность на ноутбуке | Риск скатиться в “просто data science” | Риск скатиться в “просто tutorial” | Шанс на meaningful artifact за 6–8 недель | Потенциал на 1–2 года |
|---|---|---|---|---|---|---|---|---|---|
| Геофизика / ERA5 heatwave robustness | Высокая | Очень высокая | Средний | Очень высокая | Средняя | Средний | Низкий–средний | Очень высокий | Высокий |
| Плазма / MHD / EM | Очень высокая | Очень высокая | Средний–высокий | Высокая по benchmark-экосистеме, но меньше внешних данных | Низкая–средняя для 1D, средняя для 2D FDTD/PIC | Низкий | Средний–высокий | Высокий для MHD, средний для PIC | Очень высокий |
| Астрофизика / TESS / GWOSC | Высокая | Высокая | Средний | Очень высокая | Низкая–средняя | Средний | Средний | Высокий для TESS, средний для GWOSC | Высокий |

Если важен **самый надежный старт**, то порядок такой: **ERA5 heatwave robustness → 1D MHD Alfvén benchmark → TESS detrending and injection-recovery → GWOSC PSD sensitivity**. Геофизика дает вам быстрый и осмысленный вход через открытые gridded data и robustness-driven question; MHD затем возвращает к first-principles numerics и wave physics; TESS добавляет observational time-series reasoning и completeness thinking; GWOSC уже логично идет после TESS, когда вы начинаете получать удовольствие именно от spectral estimation и detection under noise. citeturn17view13turn18view4turn16view16turn24view1turn30view1turn18view0turn17view15turn16view12turn6search12

**Первым** я рекомендую делать проект по ERA5. **Вторым** — MHD Alfvén waves. **TESS** оставить как третий, но не “потом когда-нибудь”: лучше запланировать на него MVP уже в пятый месяц, чтобы не потерять мотивацию к астрофизике. **GWOSC** стоит начинать только тогда, когда вы уже один раз руками сделали recovery/sensitivity study и научились спокойно относиться к false positives, PSD choices и non-stationary noise. citeturn16view1turn26view2turn16view16turn30view1turn32view0turn18view5turn16view12turn16view13

Признаки, что направление стоит сменить, тоже лучше определить заранее. Из геофизики стоит выходить, если вы заметили, что тратите всё время на ETL, а физическая интерпретация и неопределенности вас не захватывают. Из плазмы/MHD стоит выходить, если вам не нравится жить в режиме “benchmark → bug → invariant → convergence”, потому что там это не побочный процесс, а суть работы. Из TESS стоит выходить, если вас раздражает observational messiness — quality flags, contamination, sector-by-sector quirks, vetting diagnostics. После шести месяцев углубляться надо не туда, где “самая современная физика”, а туда, где вы сами готовы поставить **следующий конкретный вопрос**, а не только решить еще одну чужую учебную задачу. citeturn16view1turn16view16turn30view0turn30view1turn32view0

## Геофизика и проект по ERA5 heatwave robustness

Ваш основной стартовый проект здесь формулируется очень хорошо и уже почти в исследовательском виде: **“как вывод о росте частоты и интенсивности волн жары в Европе зависит от определения heatwave, baseline-периода, spatial aggregation, percentile threshold и длительности события?”** Это хороший вопрос именно потому, что литература прямо показывает зависимость результатов от definition choices, а large-scale products вроде GHWR специально создавались как multi-method heatwave toolboxes именно из-за отсутствия единого стандартного определения. citeturn17view13turn18view4turn17view14

**Главный стартовый проект на 6–8 недель.** Возьмите ERA5 gridded hourly 2m temperature over Europe, сведите её к daily TX/TN/TG и постройте **матрицу устойчивости выводов** по AR6-регионам Европы: WCE, MED, EEU и, как вторичный aggregate, “Europe land-only”. Минимальный научный результат здесь не “есть ли тренд?” — это почти заранее известно для многих метрик, — а **какие qualitative conclusions invariant**, а какие исчезают при смене определения. Именно эта часть и отличает проект от очередного climatology notebook. AR6 reference regions и их рациональность для субконтинентальных анализов задокументированы, включая то, что европейские WCE, MED и EEU отражают разные основные климатические режимы Европы. citeturn16view5turn26view2

**Запасной более простой проект.** Если вы чувствуете, что полный Europe-wide robustness matrix слишком широк, сузьте задачу до **одного региона, лучше WCE или MED**, и сравните только три определения: fixed TX threshold, TX95 over calendar-day percentile baseline, и hot-day+hot-night definition. Это уже даст полноценный artifact, если вы честно покажете, как baseline-period и season-window меняют slope и uncertainty. То есть упрощение должно быть **по географии и числу design choices**, а не по качеству проверок. citeturn17view13turn8search5turn8search16

**Более амбициозный проект на 3–6 месяцев.** После первой solid версии расширяйте не “вширь по красивым графикам”, а по физическому смыслу: добавьте humidity-aware metric через 2m dewpoint, локальную/UTC-day sensitivity, и опционально сравнение ERA5 vs ERA5-Land на land-only subset. Это уже открывает мостик к вопросу не просто о hot days, а о heat stress metrics и dataset dependence. При этом важно помнить, что ERA5-Land — это land reanalysis, driven by ERA5 forcing, на более высокой пространственной детализации, а не “независимый наблюдательный truth set”. citeturn17view9turn17view10turn29view1

**Minimal viable research artifact за 2 недели.** Один reproducible notebook и короткая technical memo, где вы: скачали 5–10 лет одного региона; получили daily TX/TN/TG; реализовали три heatwave definitions; показали один annual metric и одну trend panel при двух baseline-периодах. “Готово” здесь значит, что из raw download вы можете одним запуском получить figures и таблицу slopes. citeturn16view2turn21search0turn17view0

**Solid version за 6–8 недель.** Полноценный repo с data-access scripts, clean processing pipeline, area-weighted regional metrics, 3–4 defensible definitions, 3 baseline-периодами, trend estimates с HAC/bootstrapped uncertainty и отдельным разделом robustness checks. Финальный артефакт — research-note уровня “preprint-like report”, не обязательно paper, но с разделами methods, validation, results, limitations и reproducibility. citeturn17view2turn34view1turn36view0

**Ambitious version за 3–6 месяцев.** Версия, где вы уже можете написать что-то вроде: “для WCE и MED знак и порядок величины trend в annual heatwave days устойчивы к X/Y/Z, но неустойчивы к recent-baseline percentiles и choice of hot-day+hot-night definition”, плюс appendix по ERA5-Land, local-day sensitivity и humidity-aware extension. Это уже выглядит как независимое небольшое вычислительное исследование, а не как аккуратный учебный exercise. citeturn17view13turn18view4turn29view1

Для **данных** вам прежде всего нужны: `2m_temperature` как обязательная основа; `2m_dewpoint_temperature` если хотите проверять humidity-aware extensions; `land_sea_mask` для land-only aggregation; опционально `surface_pressure`, если пойдете в apparent-temperature style metrics. ERA5 single-level reanalysis содержит большой набор hourly atmospheric and land-surface fields, а новые ERA5-Land time-series products в ARCO-формате оптимизированы именно под длинные point time series, а не под региональный gridded analysis. Для вашего проекта поэтому основной источник — **full gridded ERA5**; ERA5-Land — опциональный sensitivity extension на land-only subset. citeturn16view1turn29view1

По **временной оси** я бы брал **1979–2025 как primary analysis** и 1950–2025 как sensitivity appendix. Аргумент не в том, что ранний период “бесполезен”, а в том, что сам ERA5 прямо предупреждает: uncertainty estimates связаны с evolving observing system, а у ERA5-Land uncertainty generally grows backward in time as fewer observations constrained the forcing. Для любительского независимого исследования это значит: не выкидывать ранние годы, но и не делать из 1950–1978 headline conclusion без явного caveat. citeturn16view1turn29view1

По **региону** я бы не делал единственное “Europe mean” главным результатом. Лучше взять AR6-regions **WCE, MED, EEU** как primary panels и уже потом добавить Europe land-only aggregate. У Iturbide et al. европейские subregions сохранялись именно потому, что они покрывают главные климатические режимы Европы — от oceanic/continental до Mediterranean — и более честно отделяют разные режимы экстремальной жары, чем один большой polygon. citeturn26view2

Переход **от hourly к daily** делайте сами, а не через готовые “ежедневные индексы без контроля”. Из hourly `2m_temperature` построить `TX = daily max`, `TN = daily min`, `TG = daily mean` можно в xarray через `resample`, а для regular lat-lon grids area weighting удобно строить через `cos(latitude)`. Важный методический caveat: для Europe-wide study daily windows по UTC не совпадают с local solar day; поэтому primary path — честно использовать UTC day и документировать это, а если останется время, добавить sensitivity check с простым local-day shift для одного региона. citeturn21search0turn21search8turn17view0

Я бы сравнивал как минимум **четыре heatwave families**. Первая — **absolute threshold** вроде `TX > 30°C` и duration ≥ 3 days: это физически грубая, но полезная “наивная” reference definition. Вторая — **relative TX-percentile definition**, например `TX > p95` или `p97.5` для calendar-day climatology и duration ≥ 3 days. Третья — **compound hot-day/hot-night definition**, где одновременно используются TX и TN, потому что плохая nocturnal relief — отдельный физически важный аспект. Четвертая — **Excess Heat Factor**, который специально строится так, чтобы учитывать и exceedance over climatology, и acclimatization-like memory через предшествующий период. У heatwave действительно нет единственного стандарта, и multi-method comparison — это не прихоть, а сущность вопроса. citeturn18view4turn8search5turn8search16turn16view4

По **baseline periods** я рекомендую минимум три: более “классический” исторический 30-летний baseline, более поздний современный baseline и текущий baseline типа 1991–2020. Научная причина проста: работа по европейским summer temperature extremes показывает, что recent-baseline percentile thresholds делают пороги выше и могут заметно замедлять оцененный рост частоты hot days по сравнению со старыми baseline periods. То есть alignment baseline with warmed climate — это не косметическая настройка, а источник реального результата. citeturn17view13

По **seasonality** не смешивайте весь год без причины. Для Европы разумный primary choice — **May–September** или **warm season only**, потому что именно так многие climatological heatwave indicators строятся для Европы, а percentile thresholds лучше считать по calendar day с окном сглаживания, а не по одной общей летней распределенной квантиле. Простая и практичная схема: для каждого календарного дня считать порог на baseline-period с окном ±15 дней, затем использовать это поле порогов для определения events. В sensitivity section можно показать различие между MJJAS и JJA. citeturn8search5turn17view13

Для **spatial aggregation** советую считать не только area-weighted mean temperature-like field, но и **area fraction of land under heatwave condition**. Для regular lat-lon grids cosine latitude пропорционален площади grid cell, а land-only aggregation лучше делать по весам `cos(lat) * land_fraction * region_mask`. Это даст вам два разных, но содержательных режима агрегации: intensity-like regional mean и extent-like affected-area fraction. citeturn17view0turn21search1turn21search9

Для **trend estimation** не делайте вид, что одна OLS slope достаточно. Практический минимум: annual event metrics, линейная slope на десятилетие, HAC / Newey–West standard errors для учета autocorrelation в annual series, а поверх этого — bootstrap-based confidence intervals. Для time-series resampling обычный iid bootstrap не идеален; либо resample по годам как почти независимым блокам, либо используйте time-series bootstrap с stationary/circular blocks. В вашем проекте важнее даже не формально “самая правильная p-value”, а раздельное представление **statistical uncertainty** и **definition uncertainty**. citeturn17view2turn34view1turn36view0

**Robustness checks** для финального отчета должны быть заранее запрограммированы как design matrix, а не оставлены “если будет время”. Минимальный набор: baseline-period, percentile threshold, minimum duration, temperature metric (TX/TN/TG/EHF), region choice, season-window, area aggregation choice, наличие/отсутствие humidity extension. “Робастный” вывод в вашем отчете — это не “везде significance < 0.05”, а “знак и порядок величины вывода сохраняются в большинстве defensible choices”. Именно так проект перестает быть однократной визуализацией и становится исследованием устойчивости научного вывода. citeturn17view13turn18view4

В итоговом **отчете** у вас должны быть, как минимум, такие фигуры: карта регионов анализа; схема processing pipeline; annual time series of heatwave days/events for each region; slope-by-definition heatmap; baseline-sensitivity panel; threshold-and-duration sensitivity panel; affected-area-fraction time series; uncertainty intervals for core trends; 2–3 concrete event case studies для sanity check; summary figure с “robust vs fragile conclusions”. Если в конце у вас есть только одна trend line и одна карта — вы еще слишком близко к tutorial stage. citeturn26view2turn17view13turn18view4

Чтобы **не делать некорректных климатических утверждений**, формулировка должна быть строгой: “в ERA5 reanalysis under definition family X and baseline Y trend in region Z behaves like …”, а не “реальные европейские heatwaves выросли на N%”. ERA5 — это physically constrained reanalysis с model/observation fusion, и сама документация подчеркивает связь uncertainty with observing-system evolution. Отдельно не смешивайте meteorological heatwave metrics с health impacts: для последнего нужна другая постановка, другие индикаторы и обычно независимая health data linkage. citeturn16view1turn17view9

Типичные ошибки новичка здесь очень предсказуемы: брать весь континент как одну кривую; не фиксировать design choices; использовать percentile thresholds без явного baseline; не документировать season-window; путать land-only и land+sea cells; молча менять исходный flux/temperature series; использовать только significance и игнорировать effect-size stability. Проект становится исследованием в тот момент, когда вы можете честно сказать **что в выводе invariant, что fragile и почему**. citeturn17view13turn18view4

## Плазма, MHD и вычислительная электродинамика

Среди ваших трех plasma/EM стартовых маршрутов самый подходящий **первый** — это **1D MHD Alfvén wave benchmark**. Я бы не начинал с two-stream PIC не потому, что он менее интересен, а потому, что explicit electrostatic PIC даже в 1D имеет больше “скрытой численной физики”: particle noise, finite-particle effects, deposition/interpolation choices, aliasing, numerical heating, а в явной схеме есть даже известное ограничение вида `Δt ω_pe > 2`, после которого начинаются numerical instabilities. Это отличная вторая plasma-проблема, но не самая экономная первая. citeturn24view0turn24view1

**FDTD resonator / photonic crystal** как стартовый путь тоже хорош и очень недооценен: у Meep есть сильная официальная документация, а resonant cavity benchmark визуально и методически благодарен. Но если смотреть именно на соответствие вашему бэкграунду, MHD все-таки выиграет: он ближе к continuum mechanics, газодинамике и инженерной интуиции, а linear-wave convergence — это канонический количественный тест точности numerical algorithm. citeturn16view15turn16view14turn16view16

**Главный стартовый проект на 6–8 недель.** Сделайте **1D ideal-MHD Alfvén-wave benchmark** с вопросом: “как численная схема воспроизводит phase speed и numerical damping Alfvén wave, и как это зависит от resolution, CFL, reconstruction order и solver choice?” Это уже исследовательский вопрос: не “работает ли код”, а “какие выводы о wave propagation invariant across defensible numerical choices”. Athena прямо использует linear waves именно как количественный convergence test, и это ваш лучший референс на старте. citeturn16view16

**Запасной более простой проект.** Если почувствуете, что full conservative MHD solver избыточен для первого захода, сделайте **1D FDTD dielectric slab / Fabry–Pérot resonance** или even simpler 1D waveguide resonance в Meep. Там у вас тоже будет физический benchmark: resonance frequencies и их dependence on grid and boundary conditions. Это проще по algebra/debugging burden, хотя чуть менее “ваше” по физической линии. citeturn16view15turn16view14

**Более амбициозный проект на 3–6 месяцев.** После Alfvén benchmark логичнее всего переходить к **1D electrostatic PIC two-stream instability** и ставить уже kinetic question: “совпадает ли measured growth rate с линейной two-stream theory и как deviation зависит от particles per cell, grid spacing, timestep и seed perturbation?” Современный pedagogical entry point для этого направления есть, а two-stream explicitly фигурирует как illustrative case для 1D electrostatic PIC. citeturn24view0turn24view1

**Minimal viable research artifact за 2 недели.** Один компактный solver или даже reduced shear-Alfvén system, который гоняет одну поперечную волну в periodic box и воспроизводит phase speed после одного crossing within ~1–2%, плюс resolution sweep на 3–4 точках. Это уже достаточно, чтобы проверить, нравится ли вам режим benchmark-driven numerical physics. citeturn16view16turn22search2

**Solid version за 6–8 недель.** Полноценный repo, где у вас есть: nondimensionalized setup; automated convergence experiment; phase and amplitude diagnostics; sweep по CFL, resolution и reconstruction; technical note с таблицей error scaling. Финальная фраза отчета должна отвечать не “код вроде работает”, а “для scheme family A/B/C numerical damping scales так-то, а phase error так-то”. citeturn16view16

**Ambitious version за 3–6 месяцев.** Либо переход к PIC two-stream, либо углубление MHD-пути в сторону circularly polarized Alfvén wave / nonlinear extensions / comparison with reference-code outputs. Первый вариант дает более “плазменный” вкус, второй — сильнее полирует ваши навыки PDE numerics, benchmarking и reproducibility. citeturn4search3turn24view0

Минимальная теория для выбранного MHD-проекта предельно компактна. Вам нужны **ideal MHD equations**, после чего вы линеаризуете их около однородного состояния с background field `B_x = const`, плотностью `ρ0` и малыми поперечными возмущениями `u_y, B_y`. В этой линейной постановке shear-Alfvén mode сводится к сопряженной системе для `u_y` и `B_y`, дающей wave equation с phase speed `v_A = B / sqrt(μ0 ρ)`; в нормированных кодовых единицах обычно берут `μ0 = 1`, `ρ0 = 1` и выбирают `B_x`, чтобы заранее знать analytic transit time. citeturn22search2turn22search6turn4search2

Полный список уравнений, который вам действительно нужен на практике, — continuity, momentum, induction, total energy и constraint `∇·B = 0`; но для **первого рабочего артефакта** не стесняйтесь стартовать с reduced 1D transverse subsystem и только потом, если проект идет хорошо, переходить к full conservative ideal MHD. Это не “чит”, а грамотное управление сложностью: benchmark question на линейной Alfvén wave сохраняется, а implementation burden падает. citeturn16view16turn22search6

По **безразмерным параметрам** вам на старте важны всего несколько вещей: `β = 2 μ0 p / B^2`, Alfvén Mach number для любых imposed flows, `λ/Δx` как resolution per wavelength и **CFL number**. Для линейной волны физически важны прежде всего phase speed и dispersion/damping properties; если вы хотите честно отделять физику от numerics, то amplitude perturbation должна оставаться малой, чтобы не скатиться в nonlinear regime раньше времени. citeturn22search6turn16view16

По **численной схеме** я бы рекомендовал рациональный компромисс: finite-volume 1D solver, MUSCL-type reconstruction, простой HLL/Rusanov flux на старте, periodic boundaries, time integration типа RK2/SSP-RK3. Не нужно начинать с “самого красивого” solver. В линейном гладком тесте важнее reproducible convergence and diagnostics, чем heroics around advanced Riemann solvers. Если вы позже захотите сравнить HLL vs HLLD или first-order vs second-order — вот там и начинается интересное исследование numerical damping. citeturn16view16turn4search1

**Ожидаемый результат** в корректной реализации такой: measured phase speed стремится к analytic `v_A` при росте resolution; phase error и amplitude loss убывают с refinement; higher-order reconstruction должна показывать лучшую error scaling на гладкой задаче, а слишком агрессивный CFL — ухудшать error constants. Именно linear-wave tests и нужны, чтобы эти зависимости измерять количественно, а не “на глаз по красивому графику”. citeturn16view16

**Benchmark against theory** здесь очень прямой. Вы заранее задаете wavelength, background state и one-crossing time, после чего измеряете: phase shift после прохождения одного периода; L1/L2 error нормы между численным и аналитическим решением; относительную потерю амплитуды; зависимость этих величин от `N`, `CFL`, `β` и выбора схемы. Если хотите сделать benchmark чуть сильнее, воспроизведите формат Athena linear-wave tests: propagate one wavelength and compare error after one period. citeturn16view16

**Sensitivity analysis** должен быть встроен в проект с самого начала. Минимальный design: 4–5 resolutions, 3 CFL choices, 2 solver/reconstruction variants, 2 amplitudes, 2 values of `β`. Этого уже достаточно, чтобы построить не просто “код работает”, а карту того, какие conclusions about damping and phase accuracy устойчивы, а какие — artefacts of discretization. citeturn16view16

Типичные ошибки новичка в plasma/MHD-пути почти всегда одинаковы: пытаться писать “сразу full code”; не нормировать уравнения; не иметь analytic benchmark; смотреть только на field snapshots и не считать error norms; путать физическое damping с numerical diffusion; использовать helper-packages как black box. В частности, PlasmaPy dispersion tooling полезен как helper for checks, но сам проект прямо предупреждает, что эта часть находится в development и API может меняться. citeturn16view17

Проект становится **исследованием**, а не tutorial, когда ваши графики отвечают на вопрос “что сохраняется при разумной смене схемы и resolution?”, а не просто показывают propagation одной красивой волны. Для PIC two-stream тот же принцип еще важнее: measuring growth rate without parameter sweep по `Δt`, `Δx`, `ppc` и perturbation amplitude — это почти всегда tutorial-stage result, а не research-stage result. citeturn24view0turn24view1turn16view16

## Астрофизика, TESS и переход к GWOSC

Ваш основной astro-стартовый проект я бы формулировал так: **“как выбор detrending-метода влияет на transit detectability и false positive rate в реальных TESS light curves?”** Это хорошая постановка, потому что у нее есть сразу и scientific content, и controlled validation path: TESS light curves публичны, transit search средствами BLS зрелый, synthetic transit injection standard, а injection–recovery используется в реальных completeness studies. citeturn16view6turn16view8turn17view15turn17view16

**Главный стартовый проект на 6–8 недель.** Возьмите **2-minute SPOC light curves** из MAST для небольшой выборки quiet dwarf stars с known planets / TOIs и matched control stars. Именно 2-minute SPOC — лучший старт, потому что в LC files уже есть SAP и PDCSAP fluxes, quality flags, а у pipeline есть cotrending basis vectors; кроме того, для fast 20-second data не создаются Data Validation files, что делает vetting менее удобным для первой работы. citeturn30view1turn16view6turn16view7

**Запасной более простой проект.** Если полноценный injection-recovery grid слишком широк, начните с **known-transit recovery study**: 5–10 stars, 3–4 detrenders, один detection method, без synthetic injections. Вопрос тогда будет уже не про completeness map, а про stability of recovery of known signals under detrending choices. Это проще, но still meaningful, если вы считаете not only “recovered / not recovered”, а также period error, depth bias и spurious peaks. citeturn16view8turn18view0

**Более амбициозный проект на 3–6 месяцев.** Полноценный multi-star, multi-sector **injection–recovery sensitivity map**, stratified by stellar variability level and contamination risk. Практически это уже маленький аналог TIaRA-style logic: inject transits into real light curves, run detection pipeline, estimate sensitivity as function of period and depth/radius. Если астрономический путь “зайдет”, из этого естественно вырастает либо собственный TESS completeness project, либо выход к GWOSC. citeturn17view15turn17view16

**Minimal viable research artifact за 2 недели.** Один notebook, где вы для 3–5 known planet hosts сравниваете PDCSAP, Savitzky–Golay flatten и Wotan-robust detrending, затем запускаете BLS и показываете, как меняются наиболее значимые peaks и recovered ephemerides. Если среди методов есть явная self-subtraction или systematic false peaks — это уже реальный результат. citeturn30view1turn17view4turn16view9turn16view8

**Solid version за 6–8 недель.** Репозиторий и research note, в которых есть star sample definition, detrending comparison, injection-recovery experiment, false-positive controls, quality-flag policy, and a small set of vetting diagnostics. Результат должен быть сводим к фразе вроде: “на quiet multi-sector dwarfs method A dominates for short shallow transits, а на variable targets method B устойчивее, но with higher false positives”. Это уже похоже на небольшой observational methods paper. citeturn18view0turn17view15turn17view16

**Ambitious version за 3–6 месяцев.** Добавьте stratification по stellar variability, contamination flags, sector coverage, сравните mission-produced PDCSAP с собственными correction strategies через CBV/PLD/RegressionCorrector, а затем постройте sensitivity surfaces и uncertainty envelopes. Это уже хорошая база, чтобы решать, хотите ли вы потом углубляться в observational exoplanet pipelines или переходить к GWOSC-style signal processing. citeturn30view1turn38search1turn38search3turn17view15

По **данным** стартуйте с MAST как official archive for TESS, забирайте SPOC LC files через `lightkurve.search_lightcurve`, а если нужно посмотреть contamination или aperture issues — используйте target pixel files или `search_tesscut` для FFI cutouts. У Lightkurve уже есть ровно нужный вам уровень абстракции: не слишком низкий, чтобы тонуть в FITS headers, и не слишком высокий, чтобы скрыть от вас важные diagnostics. citeturn16view6turn16view7turn17view7turn17view6

По **выборке light curves** я бы брал сначала не случайные объекты, а **purpose-built sample**. Хороший first sample — 10–15 relatively quiet dwarfs с known short-period planets/TOIs и 10–15 controls: stars без известных planets либо objects marked as false positives in TOI ecosystem. TOI tables прямо содержат и genuine project candidates, и known planets, и false positives, поэтому из них удобно собирать и positive, и negative classes для small-scale validation. citeturn37search3turn30view2

По **модели сигнала** вам не нужен сразу полный Bayesian fit. Для detectability question достаточно, чтобы вы понимали signal via `period, epoch, duration, depth`, а physical injection делали через realistic limb-darkened transit generator вроде `batman`. Для поиска достаточно BLS из Astropy: это стандартный инструмент именно для box-like transit searches. Важная дисциплина здесь не в том, чтобы сразу идеально оценивать Rp/R*, а в том, чтобы одинаково и воспроизводимо сравнивать методы detrending and search. citeturn16view8turn16view10

**Detrending methods** я бы сравнивал в такой последовательности. Базовый reference — mission `PDCSAP_FLUX`, который уже очищен от common instrumental systematics via CBVs. Поверх этого — `LightCurve.flatten()` с mask support; затем Wotan robust sliding-window/biweight; затем lowess/spline style detrenders; и только потом, если хочется углубляться, CBVCorrector / PLDCorrector / RegressionCorrector на SAP/TPF/FFI pathways. Wotan отдельно подчеркивает, что discovered transits should be masked during detrending, а Lightkurve flatten тоже поддерживает mask for preserving transits. citeturn30view1turn17view4turn16view9turn18view0turn38search1turn38search3

Для **injection-recovery** ключевой дизайн-принцип такой: inject into the same pre-detrending light curve, then run each detrending+search pipeline separately. Иначе вы сравниваете уже не методы, а разные исходные series. Grid берите небольшим, но осмысленным: period, depth or Rp/R*, duration, phase; inject on real timestamps; потом recover via BLS и требуйте period/epoch match within tolerance plus detection-statistic threshold. TIaRA ровно в таком духе использует real TESS light curves with injected transits to build sensitivity maps, а Kepler completeness studies делают injection–recovery стандартной частью оценки pipeline performance. citeturn18view2turn18view3turn17view16

По **метрикам** не ограничивайтесь “found / not found”. Практический минимум: recovery fraction on a `(period, depth)` grid; best-peak strength; recovered period error; recovered depth bias; runtime; false positive rate on non-planet controls; robustness across sectors for the same target. Если вы хотите один главный summary metric, берите recovery fraction at fixed false-positive rate, а не просто максимальный raw recovery. citeturn17view16turn17view15

**False positives** в TESS нельзя свести к одной цифре без vetting pipeline. TESS data products и DV ecosystem прямо включают quality flags, TCE reports, odd–even/eclipse-style tests, statistical bootstrap, optical ghost diagnostics, centroid offsets и difference images. Для вашего самостоятельного проекта не надо переизобретать весь vetting, но надо встроить его логику: odd-even depth check, secondary eclipse check, compare SAP vs PDCSAP, inspect quality flags around event, and if needed inspect pixel-level contamination evidence. Если этого нет, у вас получится скорее “peak hunting”, чем transit-detectability study. citeturn30view0turn30view1turn32view0turn30view3turn30view4turn31view1

Чтобы **не перепутать stellar variability, instrumental artifacts и transit-like signals**, делайте три вещи. Во-первых, stratify the sample: quiet stars отдельно, variable stars отдельно. Во-вторых, храните и анализируйте raw-ish and corrected fluxes parallel, а не только lovingly chosen final detrended curve. В-третьих, используйте cadence quality flags и visual inspection around candidate windows, потому что TESS прямо предупреждает, что not all flags mean unusable data, but they must be interpreted science-case-wise. Кроме того, сильная rotational variability и young-star behavior требуют других detrending heuristics; Wotan отдельно показывает, что для high-variability cases лучшими оказываются уже не те же методы, что для shallow-planet discovery around quieter stars. citeturn30view0turn18view0turn33search4

Типичные ошибки новичка в TESS-проекте: делать injection после detrending; не маскировать transit windows; тестировать только known positives; не иметь negative controls; доверять одному flux product; не смотреть quality flags; объявлять “лучший метод” по двум красивым light curves. Проект становится исследованием, когда у вас появляется **sensitivity surface plus false-positive accounting**, а не просто набор удачных recoveries известных планет. citeturn16view9turn17view4turn17view16turn30view0turn30view1

**Когда переходить к GWOSC PSD sensitivity project.** Переход разумен, когда вы уже почувствовали вкус к вопросам вида “как preprocessing choice меняет detectability?”, и больше не пугаетесь того, что центральный объект исследования — это не “сам astrophysical source”, а **pipeline dependence of a detection statistic**. GWOSC открыто дает O1/O2/O3a/O3b/O3GK data releases; GWpy оборачивает PSD estimation methods вроде Bartlett/median/Welch; PyCBC имеет tutorials around filtering and PSD handling; и есть уже современная литература, показывающая, что Welch-style PSD estimation может быть не просто технической деталью, а источником bias в inference. Поэтому GWOSC разумно ставить после TESS, а не до него. citeturn18view5turn18view6turn18view7turn16view12turn16view13turn17view1turn6search12

## План на шесть месяцев и на первые восемь недель

Ниже — **реалистичный upper-bound plan**. Он предполагает, что вы удерживаете scope и не тратите первые месяцы на “идеальную инфраструктуру”. Если окажется, что реальное время стабильно ближе к 6 часам в неделю, сдвигайте TESS solid version за пределы шестого месяца и не считайте это провалом: две solid работы и одна MVP за полгода при полной занятости — уже очень хороший результат. citeturn36view4turn36view5

| Период | Цель | Основной deliverable | Что читать | Что кодить | Что измерить | Критерий “готово” | Решение в конце периода |
|---|---|---|---|---|---|---|---|
| Месяц 1 | Собрать MVP ERA5-пайплайна | Репозиторий, который из raw ERA5 делает daily TX/TN/TG и одну trend figure по одному региону | ERA5 dataset overview, CDS API, GHWR, paper про sensitivity of heatwave definitions | `cdsapi`, xarray pipeline, daily aggregation, первая реализация 2–3 definitions | Daily metrics, one annual heatwave metric | Один запуск воспроизводит raw→figure | Какие регионы и definitions пойдут в primary analysis |
| Месяц 2 | Довести ERA5 до solid research note | Черновик technical note с 6–8 фигурами и robustness matrix | AR6 regions, EHF, xclim docs, uncertainty notes | Area weighting, region masks, baseline logic, trend/CI code | Trend slopes, HAC CI, bootstrap CI, definition spread | Есть ответ на вопрос “что устойчиво, что нет” | Или делаете appendix с ERA5-Land, или переходите к MHD |
| Месяц 3 | Сделать MVP MHD benchmark | 1D solver + convergence notebook | Athena linear-wave test, MHD waves notes, Alfvén speed references | Reduced/full 1D MHD, diagnostics, periodic test harness | Phase speed, L1/L2 error vs resolution | Speed and error curves выглядят физически корректно | Остаетесь в reduced model или идете в full conservative version |
| Месяц 4 | Довести MHD до solid artifact | Benchmark repo + short report | Optional PLUTO/Athena references, limited Meep docs if нужен backup | Sensitivity suite по CFL/resolution/scheme | Numerical damping map, convergence order, error budget | Есть reproducible benchmark table и отчет | Идти в PIC later или переключаться на TESS |
| Месяц 5 | Запустить MVP TESS pipeline | Notebook: 3–4 detrenders × 5–10 stars × BLS + few injections | TESS data products, Lightkurve docs, Wotan, batman, BLS | Data ingest, detrending wrappers, BLS, transit injection | Recovery fraction, best peaks, depth bias | На small sample сравнение методов работает end-to-end | Зафиксировать sample definition и metrics |
| Месяц 6 | Довести TESS до first solid version и выбрать долгую ветку | Research note draft + comparison figures + year-2 decision memo | TIaRA, Kepler completeness, GWpy/PyCBC if moving to GW | Injection grid, controls, false-positive accounting, QC | Sensitivity map, FPR, method ranking | Есть defendable “method A vs B” conclusion | Куда углубляться: climate, MHD/PIC или TESS/GW |

Первые восемь недель я бы полностью отдал **первому проекту по ERA5**, потому что именно здесь вам важнее всего быстро получить первый законченный результат и почувствовать, что вы уже занимаетесь исследованием, а не бесконечной подготовкой. Этот план реалистичен для 6–10 часов в неделю. citeturn16view2turn16view3turn17view13

| Неделя | Фокус | Что сделать | Минимальный артефакт к концу недели |
|---|---|---|---|
| Неделя 1 | Setup и scope freeze | Создать repo, environment, data-access script, скачать один регион и один год ERA5 | Рабочий download + exploratory notebook |
| Неделя 2 | Hourly → daily | Построить TX/TN/TG, sanity checks, одну time series и один event visualization | **Первый MVP-артефакт:** notebook raw→daily→one figure |
| Неделя 3 | Первые heatwave definitions | Реализовать fixed-threshold и percentile-based definition | Таблица annual counts для одного региона |
| Неделя 4 | Baseline logic | Добавить 2–3 baseline periods и compact seasonal threshold calculation | Figure baseline A vs B на одном metric |
| Неделя 5 | Spatial aggregation | Подключить AR6 masks, cosine-lat weighting, land-only handling | Multi-region annual metric panel |
| Неделя 6 | Trend and uncertainty | OLS/HAC slope, bootstrap CI, first robustness matrix | Таблица slopes + uncertainty |
| Неделя 7 | Robustness report | Расширить sweep по threshold/duration/metric; выбрать essential figures | Черновик results section |
| Неделя 8 | Freeze and write | README, tests, figures, short research note, reproducibility pass | **Solid 6–8 week artifact:** reproducible repo + research note draft |

Если к концу второй недели у вас **нет** воспроизводимого raw→daily→figure pipeline, это почти всегда означает, что вы взяли слишком широкий scope. Если к концу восьмой недели у вас **есть** только красивые карты, но нет robustness matrix, uncertainty section и clear statement of limitations, значит, вы сделали хороший exploratory notebook, но еще не сделали исследовательский артефакт. citeturn16view3turn17view13turn36view5

## Минимальный syllabus, software stack, шаблоны репозиториев, research note и карта источников

Ниже — не академический syllabus “с нуля до полноты”, а **порядок возникновения потребности**. Каждая тема нужна не сама по себе, а для конкретного исследовательского действия. citeturn17view1turn34view1turn17view2turn36view0turn16view8turn24view1

| Тема | В каком проекте нужна | Какой конкретный вопрос решает | Минимальный результат, который надо уметь получить |
|---|---|---|---|
| Статистика временных рядов и полей | ERA5, TESS, GWOSC | Как сводить noisy time series/fields к annual metrics и не терять структуру зависимости | ACF/lag diagnostics, annual aggregation, сравнение mean/quantile-based metrics |
| Fourier transforms и spectra | TESS, GWOSC, позже plasma | Какие регулярности/line noise/periodicities сидят в данных и как preprocessing меняет спектр | PSD/periodogram, понимание windowing/Welch/BLS |
| Numerical PDE basics | MHD, FDTD | Как discretization и reconstruction влияют на физический результат | Один работоспособный 1D solver и error norms |
| Stability и CFL | MHD, PIC, FDTD | Почему “красивый код” может быть numerically wrong | Осознанный выбор timestep и документированный stability envelope |
| Linear stability analysis | PIC two-stream, MHD waves | Что именно должно происходить в линейном режиме и с какой скоростью | Вывести/численно решить dispersion relation и сравнить с simulation |
| Uncertainty и bootstrap | ERA5, TESS, GWOSC | Насколько вывод устойчив к шуму и resampling uncertainty | BCa/basic bootstrap CI, time-series block/stationary bootstrap |
| Frequentist/Bayesian inference where needed | TESS, позже GWOSC | Как сравнивать detection metrics и, при желании, делать constrained model fits | BLS-based detection сначала; потом уже simple posterior fit of one transit |

Программный стек имеет смысл держать **минимальным, но не аскетичным**. Для geophysics core: `numpy`, `xarray`, `dask`, `regionmask`, `xclim`, `statsmodels`, `arch`, `matplotlib`. Для plasma/MHD: `numpy`, `scipy`, `matplotlib`, опционально `plasmapy` как helper, `meep` как backup-EM stack. Для TESS: `lightkurve`, `astropy`, `batman`, `wotan`, плюс базовый scientific stack. Для GW later: `gwpy`, `pycbc`. Xarray официально интегрирован с Dask для larger-than-memory workloads; Zarr — естественный формат для chunked N-dimensional arrays; TESS light curves приходят как FITS products через MAST. citeturn16view3turn28search5turn7search17turn16view6turn17view6turn16view10turn16view12turn16view13

По **workflow tools** я бы рекомендовал такой прагматичный выбор. Если проект mostly pure-Python, пользуйтесь `uv`: `pyproject.toml`, `uv.lock`, `uv run`, checked-in lockfile. Если проект тянет тяжелые compiled scientific dependencies, особенно вокруг conda-forge, то удобнее `mamba`/`micromamba` environments. Эти два режима можно сочетать, но не надо делать это раньше, чем у вас появился первый working artifact. Для тестов — обычный `pytest`; сложная инфраструктура здесь не нужна, но regression tests на фиксированных fixtures и “physics tests” на invariants/benchmarks нужны обязательно. citeturn36view2turn36view3turn36view4turn36view5

По **reproducibility practices** держите четыре правила. Первое: raw data immutable, derivations scripted. Второе: figures are generated, not hand-edited. Третье: central configuration for thresholds, baselines and sample definitions. Четвертое: one-command re-run for the full artifact on a reduced dataset subset. В климате и TESS это критично потому, что design choices themselves are part of the result; в MHD/PIC — потому что solver/parameter settings are part of the result. citeturn16view3turn30view1turn16view16

По **testing strategy** вам не нужен enterprise circus, но нужны три слоя тестов. `unit tests` — на transformations and metrics; `regression tests` — на small frozen fixtures; `physics tests` — на known identities or benchmarks. Примеры: ERA5 daily aggregation must reproduce simple synthetic cases; MHD solver must keep one-period phase error below threshold at test resolution; TESS injection-and-recovery on synthetic noiseless light curve must recover injected period. Именно physics tests отличают scientific repo от “аккуратного кода, который, возможно, вычисляет ерунду”. citeturn36view5turn16view16turn16view8

Ниже — **минимальные структуры репозитория** для трех направлений. Они intentionally похожи: это позволяет переносить ваш engineering muscle memory между доменами.

```text
era5-heatwave-robustness/
  README.md
  pyproject.toml
  uv.lock or environment.yml
  configs/
    regions.yaml
    definitions.yaml
    baselines.yaml
  data/
    raw/        # gitignored
    interim/    # gitignored
    processed/  # small derived tables only
  src/
    download/
    preprocess/
    metrics/
    trends/
    plotting/
  notebooks/
    01_data_checks.ipynb
    02_metric_prototypes.ipynb
    03_results.ipynb
  tests/
    test_aggregation.py
    test_thresholds.py
    test_area_weights.py
    test_trend_metrics.py
  figures/
  reports/
    research_note.md
  reproducibility/
    data_manifest.md
    runbook.md
```

```text
alfven-wave-benchmark/
  README.md
  pyproject.toml
  uv.lock or environment.yml
  configs/
    wave_cases.yaml
  src/
    solver/
    diagnostics/
    experiments/
    plotting/
  notebooks/
    01_single_run.ipynb
    02_convergence.ipynb
    03_sensitivity.ipynb
  tests/
    test_fluxes.py
    test_boundary_conditions.py
    test_linear_wave_speed.py
    test_convergence_smoke.py
  figures/
  reports/
    benchmark_note.md
  reproducibility/
    parameter_log.md
    run_matrix.md
```

```text
tess-detrending-recovery/
  README.md
  pyproject.toml
  uv.lock or environment.yml
  configs/
    sample.yaml
    detrenders.yaml
    injection_grid.yaml
  data/
    raw/        # gitignored
    cache/      # gitignored
    derived/
  src/
    ingest/
    detrend/
    inject/
    search/
    vetting/
    metrics/
  notebooks/
    01_sample_qc.ipynb
    02_detrender_comparison.ipynb
    03_injection_recovery.ipynb
  tests/
    test_transit_injection.py
    test_bls_wrapper.py
    test_masking_logic.py
    test_metrics.py
  figures/
  reports/
    methods_note.md
  reproducibility/
    sample_definition.md
    decision_log.md
```

Шаблон **research note** лучше держать постоянным между проектами. Тогда вы не каждый раз заново придумываете форму, а концентрируетесь на содержании.

```text
Title

Abstract
  What was asked, what was done, what changed under sensitivity checks, and the main limitation.

Question
  The exact research question in one paragraph.
  What conclusion would count as “robust”, and what would count as “fragile”.

Data
  Source, time span, variables, filters, exclusions, caveats.

Methods
  Processing pipeline.
  Definitions / models / equations.
  Parameter choices that are part of the experiment.

Validation
  Against theory, benchmark, or internal consistency checks.
  Synthetic tests if relevant.

Results
  Main figures and the primary answer.

Robustness checks
  Which choices were varied.
  Which conclusions survived.
  Which did not.

Uncertainty
  Statistical interval, bootstrap, HAC, or equivalent.
  Distinguish inferential uncertainty from design-choice sensitivity.

Limitations
  What the artifact cannot claim.

Next steps
  One narrow extension.
  One ambitious extension.
  One criterion for whether the direction is worth deepening.

Reproducibility
  Commit hash, environment, how to rerun, data access notes.
```

Наконец, **карта authoritative sources**. Это не “всё, что можно почитать”, а минимальный набор, который стоит держать под рукой как source-of-truth.

| Область | Источник | Зачем нужен |
|---|---|---|
| Геофизика | ERA5 dataset overview и documentation, Copernicus CDS citeturn16view0turn16view1turn28search9 | Что именно есть в ERA5, какие у него uncertainty и какие caveats связаны с evolving observing system |
| Геофизика | CDS API setup docs citeturn16view2 | Надежный programmatic data access |
| Геофизика | xarray + Dask docs, resample, weighted reductions citeturn16view3turn21search0turn17view0turn21search1 | Весь practical stack для gridded climate data |
| Геофизика | IPCC/regionmask AR6 reference regions, Iturbide et al. citeturn16view5turn26view2turn17view11 | Корректная регионализация Европы вместо произвольных bbox |
| Геофизика | GHWR paper/toolbox, Sulikowska et al. on European summer extremes, Nairn & Fawcett EHF, Climate-ADAPT heatwave indicator citeturn17view14turn17view13turn8search16turn8search5 | Почему multi-definition comparison действительно научно содержателен |
| Плазма/MHD | Athena linear waves test citeturn16view16 | Эталон того, как выглядит quantitative benchmark для wave code |
| Плазма/MHD | PlasmaPy formulary/dispersion docs citeturn22search2turn16view17 | Helper для аналитических проверок; при этом dispersion API не стоит делать скрытым фундаментом проекта |
| Плазма/PIC | AJP 2023 paper on 1D electrostatic PIC + two-stream example; WarpX electrostatic PIC docs citeturn24view0turn24view1 | Лучший practical bridge к kinetic route и честное понимание PIC-specific numerical issues |
| EM/FDTD | Meep introduction + resonant cavity tutorial citeturn16view15turn16view14 | Если пойдете в FDTD/resonators/photonic crystals |
| TESS | MAST/HEASARC TESS data product docs citeturn16view6turn30view0turn30view1 | Source-of-truth по SAP/PDCSAP, quality flags, TCE/DV products |
| TESS | Lightkurve docs + search APIs citeturn17view6turn16view7turn17view7 | Удобный, но прозрачный Python entry point |
| TESS | Astropy BLS, batman docs, Wotan docs/paper citeturn16view8turn16view10turn16view9turn18view0 | Search, injection, detrending — тройка, из которой реально строится ваш проект |
| TESS | TIaRA paper and Kepler completeness paper citeturn17view15turn17view16 | Как выглядит исследовательский injection–recovery study, а не просто pipeline demo |
| TESS vetting | TESS DV report documentation and diagnostics pages citeturn32view0turn30view3turn30view4 | Чтобы не путать transit-like signals с EB/ghost/contamination artifacts |
| GW | GWOSC datasets, GWpy signal docs, PyCBC tutorials, Welch docs, recent PSD-bias literature citeturn18view5turn18view6turn18view7turn16view12turn16view13turn17view1turn6search12 | Когда вы будете готовы к PSD sensitivity project |
| Общий стек | uv docs, mamba docs, pytest docs, SciPy bootstrap, arch time-series bootstraps, statsmodels robust covariance docs citeturn36view2turn36view3turn36view4turn36view5turn34view1turn36view0turn17view2 | Reproducibility, environments, uncertainty and testing |

Итоговая рекомендация у меня остается однозначной. **Первым** делайте **ERA5 heatwave robustness**. **Вторым** — **1D MHD Alfvén wave benchmark**. **TESS detrending and injection-recovery** держите как третий, но начните его MVP уже в пятый месяц, чтобы проверить, тянет ли вас observational astronomy настолько, чтобы потом идти в полноценный TESS completeness path. **GWOSC PSD sensitivity** оставьте как exploratory continuation only after TESS. Через шесть месяцев спрашивайте себя не “какое поле более престижное?”, а “в каком из трех проектов я уже вижу следующий узкий вопрос, который хочу решать даже без внешнего дедлайна?”. Если такой вопрос возникает в геофизике — углубляйтесь туда; если он возникает в solver benchmarks and wave numerics — уходите в plasma/MHD; если он возникает в detectability under nuisance structure — значит, ваш путь идет через TESS к GWOSC. citeturn17view13turn16view16turn17view15turn18view5turn16view12
