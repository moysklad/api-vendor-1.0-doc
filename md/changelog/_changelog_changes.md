## Список последних изменений

### 09-12-2026
**Добавлено**
- В [блок `buttons` дескриптора](#/developer-guide/app-descriptor#3-blok-buttons) добавлена точка встраивания `document.operation.list` для общего реестра «Документы». В [обработчике нажатия](#/vendor-api/vendor-endpoints#3-obrabotka-nazhatiya-na-kastomnuyu-knopku) приведён пример `selected` с документами разных типов.

### 02-12-2026
**Добавлено**
- В [блок `buttons` дескриптора](#/developer-guide/app-descriptor#3-blok-buttons) добавлена точка встраивания для [Глобальных кастомных кнопок](#/developer-guide/custom-buttons#3-globalnye-knopki): `global.application.menu`.

### 01-12-2026
**Изменено**
- [Иконка решения](#/getting-started/visual-materials#2-ikonka-resheniya) обязательна только для публичных решений.
- Обновлено описание [отправки на модерацию](#/cabinet/app-lifecycle#3-otpravka-na-moderaciyu): добавлен выбор типа публикации.

### 19-11-2026
**Добавлено**
- В разделе «Визуальные материалы решения» появился подраздел [Промты для генерации визуальных материалов](#/getting-started/visual-material-prompts#2-promty-dlya-generacii-vizualnyh-materialov) с готовыми промтами для создания иконки, изображений страницы решения, обложки видео и баннера.

### 16-11-2026
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена новая точка встраивания [виджетов](#/developer-guide/widgets#2-vidzhety): карточка нового Контрагента (`entity.counterparty.create`).

### 06-11-2026
**Добавлено**
- В [дескрипторе решения](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена поддержка [сервисных протоколов](#/developer-guide/app-descriptor#3-blok-servisnyh-protokolov-uses) [good-folder-selector](#/developer-guide/host-window-services#3-selektor-gruppy-tovarov), [standard-dialogs](#/developer-guide/host-window-services#3-standartnye-dialogi) и [navigation-service](#/developer-guide/host-window-services#3-protokol-navigacii) для [виджетов на страницах создания документов](#/developer-guide/widgets#3-protokoly-vidzhetov) (точки встраивания `document.*.create`).

### 05-11-2026
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлено право «Редактирование курса валюты документа»: `editCurrencyRateOfDocument`.

### 27-10-2026
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлено право редактировать документы закрытого периода: `editDocumentsOfRestrictedPeriod`.

### 23-10-2026
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлено право для работы с выводом кодов маркировки из оборота: `retireOrder`.
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлено право для работы с заказами кодов маркировки: `emissionOrder`.

### 14-10-2026
**Изменено**
- В [дескрипторе решения](#/developer-guide/app-descriptor#2-deskriptor-resheniya) уточнено, что тег `permissions` для уровня доступа `custom` должен содержать хотя бы одно право.
- [Протокол контекста пользователя](#/developer-guide/host-window-services#3-protokol-konteksta-polzovatelya) поддерживается в [окне чатов](#/developer-guide/iframes#3-okno-chatov): в [блоке iframes](#/developer-guide/app-descriptor#3-blok-iframes) для окна типа `chat` можно указать `<user-context/>`.

### 29-09-2026
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлено право для работы с начислениями зарплаты: `payroll`.

### 09-09-2026
**Изменено**
- Требования к иконке, изображениям, видео и инструкции решения объединены в раздел [Визуальные материалы решения](#/getting-started/visual-materials#1-vizualnye-materialy-resheniya).

### 02-09-2026
**Добавлено**
- Добавлен [протокол контекста пользователя](#/developer-guide/host-window-services#3-protokol-konteksta-polzovatelya) для запроса одноразового токена контекста пользователя из главного окна, виджета или модального окна.
- Добавлен эндпоинт [получения контекста пользователя по одноразовому токену](#/vendor-api/moysklad-endpoints#3-poluchenie-konteksta-polzovatelya-po-odnorazovomu-tokenu).
- В [дескрипторе решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены протокол `user-context` и атрибут `useContextKey`.

### 26-08-2026
**Добавлено**
- В протоколе [update-provider](#/developer-guide/widgets#3-izmenenie-sostoyaniya-redaktiruemogo-obuekta) добавлен код ошибки [`1006`](#/developer-guide/widget-errors#2-oshibki-pri-rabote-s-vidzhetami).

### 17-08-2026
**Добавлено**
- В раздел [Процесс приостановки и возобновления работы решения на аккаунте](#/vendor-api/suspend-and-resume#2-process-priostanovki-i-vozobnovleniya-raboty-resheniya-na-akkaunte) добавлено описание [рекомендации сохранять пользовательские настройки](#/vendor-api/suspend-and-resume#3-sohranenie-nastroek-pri-priostanovke-resheniya) при приостановке и удалении решения. В [демо-решениях](#/getting-started/quick-start#2-demo-resheniya) добавлены примеры сохранения и восстановления настроек.

### 03-08-2026
**Добавлено**
- В [дескрипторе решения](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена поддержка протокола [update-provider](#/developer-guide/widgets#3-izmenenie-sostoyaniya-redaktiruemogo-obuekta) для виджетов в Заказе поставщику, Внутреннем заказе и Инвентаризации.

### 30-07-2026
**Добавлено**
- В [дескрипторе решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) в блоке [`iframes`](#/developer-guide/app-descriptor#3-blok-iframes) добавлен тип окна `mobile`.

### 29-07-2026
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлено право для работы со статьями расходов: `expenseItem`.

### 21-07-2026
**Добавлено**
- В [дескрипторе решения](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена поддержка протоколов [change-handler](#/developer-guide/widgets#3-poluchenie-sostoyaniya-redaktiruemogo-obuekta) и [validation-feedback](#/developer-guide/widgets#3-validaciya-sostoyaniya-redaktiruemogo-obuekta) для виджетов в Заказе поставщику, Внутреннем заказе и Инвентаризации.

### 02-07-2026
**Добавлено**
- В раздел [Инструкция для пользователя](#/getting-started/user-manual#2-instrukciya-dlya-polzovatelya) добавлено описание атрибута `data-manual-zoom`, который позволяет открывать изображения инструкции в увеличенном виде.

### 11-06-2026
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые точки встраивания [виджетов](#/developer-guide/widgets#2-vidzhety): новый Заказ поставщику (`document.purchaseorder.create`), новый Внутренний заказ (`document.internalorder.create`) и новая Инвентаризация (`document.inventory.create`).

### 20-05-2026
**Добавлено**
- В [демо-решениях](#/getting-started/quick-start#2-demo-resheniya) добавлен пример решения на Python.

### 14-05-2026
**Добавлено**
- В [демо-решениях](#/getting-started/quick-start#2-demo-resheniya) добавлен пример решения на Node.js.

### 29-04-2026
**Добавлено**
- В [дескрипторе решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена возможность указания прав для работы с пользовательскими справочниками: `customDictionary`.

### 10-04-2026
**Добавлено**
- В [дескрипторе решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена возможность указания блока `scenario` для списка [действий в сценариях](#/developer-guide/scenario-actions#2-dejstviya-v-scenariyah).

### 04-04-2026
**Добавлено**
- В раздел [Внесение изменений в опубликованное решение](#/cabinet/app-lifecycle#3-vnesenie-izmenenij-v-opublikovannoe-reshenie) добавлено описание рекомендуемого порядка тестирования и публикации изменений.

**Изменено**
- В разделе [Изображения для страницы решения](#/getting-started/visual-materials#2-izobrazheniya-dlya-stranicy-resheniya) уточнены требования к изображениям: разрешение 1280x720–1920x1080 px (16:9), размер файла до 2 Мб.

### 03-04-2026
**Добавлено**
- В [контексте пользователя](#/developer-guide/user-context#2-kontekst-polzovatelya) добавлен новый параметр `userLocale`.

### 16-03-2026
**Добавлено**
- В [дескрипторе решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена возможность указания блока `iframes` с главным окном и окном чатов.

### 12-03-2026
**Добавлено**
- В дескрипторе решений в [блоке `widgets`](#/developer-guide/app-descriptor#3-blok-widgets) теперь можно указать высоту `0px` для того, чтобы скрыть виджет.

**Изменено**
- Прекращена поддержка статуса `404 (Not Found)` в эндпоинте [деактивации решения на аккаунте](#/vendor-api/vendor-endpoints#3-deaktivaciya-resheniya-na-akkaunte).

### 06-03-2026
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена новая точка встраивания [кнопок](#/developer-guide/app-descriptor#3-blok-buttons): документ Заказ кодов маркировки (`document.emissionorder.edit`).

### 03-03-2026
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена новая точка встраивания [виджетов](#/developer-guide/widgets#2-vidzhety): документ Заказ кодов маркировки (`document.emissionorder.edit`).

### 06-02-2026
**Добавлено**
- Добавлен раздел [Ограничения для контента, загружаемого в виджетах](#/developer-guide/widget-content-limits#2-ogranicheniya-dlya-kontenta-zagruzhaemogo-v-vidzhetah): описание sandbox-флагов и Permissions Policy, применяемых к iframe решений.

### 21-01-2026
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые точки встраивания кнопок: 
документ и список Возвратов покупателей (`document.salesreturn.edit` и `document.salesreturn.list`), 
документ и список Внутренних заказов (`document.internalorder.edit` и `document.internalorder.list`), 
документ и список Списаний (`document.loss.edit` и `document.loss.list`).

### 19-01-2026
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлен новый атрибут `useSelected` у [кастомных кнопок](#/developer-guide/app-descriptor#3-blok-buttons).

### 19-11-2025
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые [гибкие права](#/developer-guide/app-descriptor#3-blok-access):
  - Права сущностей: Производственные задания, Выполнение этапов, Этапы производства, Техпроцессы, Каналы продаж, Ставки НДС, Корректировка взаиморасчетов.
  - Пользовательские: Просмотр взаиморасчетов и Просмотр остатков по товарам.

### 28-10-2025
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые точки встраивания кнопок: список Розничных продаж (`document.retaildemand.list`),
  документ и список Перемещений (`document.move.edit` и `document.move.list`), документ и список Оприходований (`document.enter.edit` и `document.enter.list`).

### 01-10-2025
**Добавлено**
- Во все запросы [на стороне разработчика](#/vendor-api/vendor-endpoints#2-rest-endpointy-na-storone-razrabotchika-reshenij) добавлен заголовок `X_Lognex_RequestId`  

### 19-09-2025
**Добавлено**
- В запросе на [завершение асинхронной обработки нажатия на кастомную кнопку](#/vendor-api/moysklad-endpoints#3-zavershenie-asinhronnoj-obrabotki-nazhatiya-na-kastomnuyu-knopku) добавлены ограничения на максимальный размер значений и формат ссылки.

### 16-09-2025
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые точки встраивания кнопок: документ Входящий платеж (`document.paymentin.edit`) и Исходящий платеж (`document.paymentout.edit`).

### 11-09-2025
**Добавлено**
- Возможность указания [счетчика Яндекс Метрики](#/cabinet/developer-cabinet#2-nastrojka-yandeks-metriki-dlya-resheniya) для Серверного решения в кабинете разработчика.

### 20-08-2025
**Добавлено**
- В эндпоинт [запроса обработки нажатия на кнопку](#/vendor-api/vendor-endpoints#3-obrabotka-nazhatiya-na-kastomnuyu-knopku) добавлена возможность асинхронной обработки (`async=true`).

### 12-08-2025
**Добавлено**
- В [дескрипторе решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена возможность указания блока `qrPayApi`.

### 30-06-2025
**Добавлено**
- В [дескрипторе решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена возможность указания блока `fiscalApi`.

### 20-05-2025
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые точки встраивания кнопок: список Счетов поставщиков (`document.invoicein.list`), 
Счетов покупателям (`document.invoiceout.list`) и Приемок (`document.supply.list`).

### 06-05-2025
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые точки встраивания кнопок: список Товаров и услуг (`entity.good.list`).

### 16-04-2025
**Добавлено**
- Новый раздел [Дополнительные события](#/vendor-api/additional-events#2-uvedomleniya-o-dopolnitelnyh-sobytiyah)
- Новое событие [получения обновлённых прав установки](#/vendor-api/additional-events#3-sobytie-izmeneniya-prav-ustanovki-updatepermissions)

### 14-04-2025
**Изменено**
- Массовые операции теперь работают на всех страницах где поддерживаются [кастомные кнопки](#/developer-guide/custom-buttons#2-kastomnye-knopki)

### 07-04-2025
**Добавлено**
- В эндпоинт [запроса обработки нажатия на кнопку](#/vendor-api/vendor-endpoints#3-obrabotka-nazhatiya-na-kastomnuyu-knopku) добавлена возможность открытия кастомного модального окна (`action=ShowPopup`).
- В [кастомные кнопки](#/developer-guide/custom-buttons#2-kastomnye-knopki) в списках добавлена возможность отправки более 100 позиций.

### 01-04-2025
**Добавлено**
- В эндпоинт [получение статуса решения на аккаунте](#/vendor-api/moysklad-endpoints#3-poluchenie-statusa-resheniya-na-akkaunte) в теле ответа добавлено поле access.

### 10-03-2025
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые точки встраивания кастомных кнопок: `document.customerorder.list`, `document.demand.list`, `document.purchaseorder.list`.

### 17-02-2025
**Добавлено**
- В [REST-эндпоинты на стороне МоегоСклада](#/vendor-api/moysklad-endpoints#2-rest-endpointy-na-storone-moegosklada) добавлен новый эндпоинт для [частичного изменения настроек лояльности](#/vendor-api/moysklad-endpoints#3-chastichnoe-izmenenie-nastroek-loyalnosti).

### 10-02-2025
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые точки встраивания кастомных кнопок: список Платежей (`document.finance.list`).

### 28-01-2025
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые точки встраивания кастомных кнопок: список Контрагентов (`entity.counterparty.list`).

### 27-01-2025
**Добавлено**
- В личном кабинете добавлена вкладка для [просмотра истории модерации](#/cabinet/developer-cabinet#2-prosmotr-istorii-moderacii).

### 21-01-2025
**Добавлено**
- Отправка события `TariffChanged` при [продлении пробного периода](#/placement/placement-requirements#2-prodlenie-probnogo-perioda).

### 11-12-2024
**Добавлено**
- В [дескрипторе решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена возможность указания прав для работы с дополнительными полями: `useOwnAttributeMetadata` и `useAllAttributeMetadata`.

### 09-12-2024
**Добавлено**
- Поддержка [встраивания видео в инструкции](#/getting-started/user-manual#3-video-v-instrukcii).

### 03-12-2024
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые точки встраивания кнопок: карточки Товара, Услуги, Комплекта, Модификации и Группы товаров.

### 21-11-2024
**Добавлено**
- В [дескриптор решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлены новые точки встраивания кнопок: документы Отгрузка, Счет покупателю, Заказ поставщику, Розничная продажа и карточка Контрагента.

### 11-11-2024
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  Поддержка [кастомных кнопок](#/developer-guide/custom-buttons#2-kastomnye-knopki) (`<buttons>`).

### 30-10-2024
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  Поддержка [стандартных диалогов](#/developer-guide/host-window-services#3-standartnye-dialogi) (`<standard-dialogs/>`) в главном iframe решения и модальных окнах.

### 09-10-2024
**Добавлено**
- В [дескрипторе решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена возможность указания прав для работы с веб-хуками: `useOwnWebhooks` и `useAllWebhooks`.

### 20-08-2024
**Добавлено**
- В тело запроса при [Активация решения на аккаунте](#/vendor-api/vendor-endpoints#2-rest-endpointy-na-storone-razrabotchika-reshenij) добавлен атрибут `subscription.partner`.
- В тело ответа при [Получение статуса решения на аккаунте](#/vendor-api/moysklad-endpoints#3-poluchenie-statusa-resheniya-na-akkaunte) добавлен атрибут `subscription.partner`.

### 08-08-2024
**Добавлено**
- В URL запроса [Получение контекста пользователя](#/vendor-api/moysklad-endpoints#3-poluchenie-konteksta-polzovatelya) добавлены новые параметры: appUid и appId.

### 08-05-2024
**Добавлено**
- В [дескрипторе решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) добавлена возможность указания блока `loyaltyApi`.

### 06-05-2024
**Добавлено**
- В тело запроса при [Активация решения на аккаунте](#/vendor-api/vendor-endpoints#2-rest-endpointy-na-storone-razrabotchika-reshenij) добавлена новая причина активации (`"cause": "Autoprolongation"`).

### 23-04-2024
**Изменено**
- Прекращена поддержка дескрипторов версий 1.x.x.

### 02-04-2024
**Добавлено**
- Возможность получения [шаблонов](#/developer-guide/json-api-access-notes#2-osobennosti-dostupa-k-nekotorym-funkciyam-json-api-12) документов по токену решения.

### 07-03-2024
**Добавлено**
- В тело запроса при [Активация решения на аккаунте](#/vendor-api/vendor-endpoints#2-rest-endpointy-na-storone-razrabotchika-reshenij) добавлен атрибут `subscription.notForResale`.
- В тело ответа при [Получение статуса решения на аккаунте](#/vendor-api/moysklad-endpoints#3-poluchenie-statusa-resheniya-na-akkaunte) добавлен атрибут `subscription.notForResale`.

### 19-01-2024
**Добавлено**
- В тело запроса при [Активация решения на аккаунте](#/vendor-api/vendor-endpoints#2-rest-endpointy-na-storone-razrabotchika-reshenij) добавлен атрибут `subscription.expiryMoment`.
- В тело ответа при [Получение статуса решения на аккаунте](#/vendor-api/moysklad-endpoints#3-poluchenie-statusa-resheniya-na-akkaunte) добавлен атрибут `subscription.expiryMoment`.

### 27-09-2023
**Добавлено**
- В тело запроса при [Активация решения на аккаунте](#/vendor-api/vendor-endpoints#2-rest-endpointy-na-storone-razrabotchika-reshenij) добавлен атрибут `subscription.tariffName` (название тарифа) и информация о новой причине активации (`"cause": "TariffChanged"`).
- В тело ответа при [Получение статуса решения на аккаунте](#/vendor-api/moysklad-endpoints#3-poluchenie-statusa-resheniya-na-akkaunte) добавлен атрибут `subscription.tariffName` (название тарифа).

### 19-09-2023
**Изменено**
- В [дескрипторе решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya) в качестве значения блока `access.resource` можно указывать `https://api.moysklad.ru/api/remap/1.2`.

### 06-09-2023
**Добавлено**
- В тело запроса при [активации решения на аккаунте](#/vendor-api/vendor-endpoints#3-aktivaciya-resheniya-na-akkaunte) добавлена информация о подписке (атрибут `subscription`).

### 30-08-2023
**Изменено**
- Базовый URL REST-эндпоинтов vendor API (`MARKETPLACE-ENDPOINT`) сменился на `https://apps-api.moysklad.ru/api/vendor/1.0`.
- Для запросов к vendor API необходимо использовать сжатие (заголовок `Accept-Encoding`)
- URL личного кабинета разработчика сменился на [https://apps.moysklad.ru/cabinet](https://apps.moysklad.ru/cabinet).

### 23-11-2022
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) в Розничном возврате, Внесении и Выплате денег.
- Поддержка дополнительного поля типа справочник [[Товар]](https://dev.moysklad.ru/doc/api/remap/1.2/#mojsklad-json-api-obschie-swedeniq-rabota-s-dopolnitel-nymi-polqmi) в протоколе [change-handler](#/developer-guide/widgets#3-poluchenie-sostoyaniya-redaktiruemogo-obuekta).

### 18-11-2022
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Протокол change-handler](#/developer-guide/widgets#3-poluchenie-sostoyaniya-redaktiruemogo-obuekta) и [validation-feedback](#/developer-guide/widgets#3-validaciya-sostoyaniya-redaktiruemogo-obuekta) для виджетов в Розничной продаже.

### 09-11-2022
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Протокол change-handler](#/developer-guide/widgets#3-poluchenie-sostoyaniya-redaktiruemogo-obuekta) и [validation-feedback](#/developer-guide/widgets#3-validaciya-sostoyaniya-redaktiruemogo-obuekta) для виджетов в Возврате покупателя.

### 12-10-2022
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Протокол update-provider](#/developer-guide/widgets#3-izmenenie-sostoyaniya-redaktiruemogo-obuekta) для виджетов в Списании и Счете покупателю.

### 06-09-2022
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Протокол change-handler](#/developer-guide/widgets#3-poluchenie-sostoyaniya-redaktiruemogo-obuekta) и [validation-feedback](#/developer-guide/widgets#3-validaciya-sostoyaniya-redaktiruemogo-obuekta) для виджетов в Счете поставщика.

### 23-08-2022
**Изменено**
- Прекращена поддержка [типа решений](#/app-types/app-types#2-tipy-reshenij-dlya-kataloga-reshenij) iframe.
 
### 01-08-2022
**Добавлено**
- Поддержка накладных расходов (поле `overhead`) в протоколе update-provider в
  [Отгрузке](https://dev.moysklad.ru/doc/api/remap/1.2/documents/#dokumenty-otgruzka),
  [Перемещении](https://dev.moysklad.ru/doc/api/remap/1.2/documents/#dokumenty-peremeschenie) и
  [Оприходовании](https://dev.moysklad.ru/doc/api/remap/1.2/documents/#dokumenty-oprihodowanie).

### 26-07-2022
**Добавлено**
- Поддержка накладных расходов (поле `overhead`) в протоколе update-provider в [Приемке](https://dev.moysklad.ru/doc/api/remap/1.2/documents/#dokumenty-priemka).

### 22-07-2022
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Протокол update-provider](#/developer-guide/widgets#3-izmenenie-sostoyaniya-redaktiruemogo-obuekta) для виджетов в Отгрузке, Перемещении и Оприходовании.

### 07-07-2022
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Протокол change-handler](#/developer-guide/widgets#3-poluchenie-sostoyaniya-redaktiruemogo-obuekta) и [validation-feedback](#/developer-guide/widgets#3-validaciya-sostoyaniya-redaktiruemogo-obuekta) для виджетов в Счете покупателю.

### 04-07-2022
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Протокол update-provider](#/developer-guide/widgets#3-izmenenie-sostoyaniya-redaktiruemogo-obuekta) для виджетов в Приемке.

### 20-05-2022
**Добавлено**
- Поддержка полей `incomingDate` и `incomingNumber` для протокола change-handler в [Приемке](https://dev.moysklad.ru/doc/api/remap/1.2/documents/#dokumenty-priemka).

### 20-04-2022
**Изменено**
- Требования к [иконке решения](#/getting-started/visual-materials#2-ikonka-resheniya).

### 04-03-2022
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  Поддержка [протокола навигации](#/developer-guide/host-window-services#3-protokol-navigacii) (`<navigation-service/>`) в главном iframe решения и модальных окнах.  

### 27-01-2022
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Гибкие права решений](#/developer-guide/app-descriptor#3-blok-access) — поддержка права видеть себестоимость, цену закупки и прибыль товаров <viewProductCostAndProfit/>.

### 21-01-2022
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) в Товаре, Модификации, Услуге, Комплекте, Группе товаров. 

### 21-12-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) на странице создания в Перемещении, Списании и Оприходовании. Поддержка протокола валидации на страницах создания и редактирования Перемещения, Списания и Оприходования.

### 16-12-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) на странице создания в Приемке и Отгрузке. Поддержка протокола валидации на страницах создания и редактирования Приемки и Отгрузки.

### 10-12-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  Протокол change-handler для [виджетов](#/developer-guide/widgets#2-vidzhety) в Перемещении, Списании и Оприходовании.

### 29-11-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  Протокол change-handler для [виджетов](#/developer-guide/widgets#2-vidzhety) в Приемке.

### 24-11-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) на странице создания в Заказе покупателя. Поддержка протокола валидации при создании Заказа покупателя.

### 19-11-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  Поддержка протокола валидации при редактировании Заказа покупателя.

### 17-11-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  Поддержка [селектора групп товаров](#/developer-guide/host-window-services#3-selektor-gruppy-tovarov) (`<good-folder-selector/>`) в главном iframe решения и модальных окнах.

### 11-11-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Протокол change-handler](#/developer-guide/widgets#3-poluchenie-sostoyaniya-redaktiruemogo-obuekta) для виджетов в Отгрузке.

### 01-11-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Протокол update-provider](#/developer-guide/widgets#3-izmenenie-sostoyaniya-redaktiruemogo-obuekta) для виджетов в Заказе покупателя.

### 21-10-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Протокол навигации](#/developer-guide/host-window-services#3-protokol-navigacii) в виджетах.

### 07-10-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) в Возвратах покупателя и в Возвратах поставщику.

### 16-09-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) в Перемещении, Списании, Оприходовании, Внутреннем заказе, Инвентаризации.

### 30-08-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Гибкие права решений](#/developer-guide/app-descriptor#3-blok-access).

### 10-08-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  Стандартные диалоги.

### 13-05-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  Протокол change-handler для [виджетов](#/developer-guide/widgets#2-vidzhety) в Заказе покупателя.

### 21-01-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) в Розничной продаже, Входящем и Исходящем платеже, Приходном и Расходном ордере.

### 13-01-2021
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Кастомные модальные окна](#/developer-guide/custom-popups#2-kastomnye-modalnye-okna) в виджетах.

### 04-12-2020
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) в Счете поставщика, Заказе поставщику, Заказе на производство, Приемке.

### 30-11-2020
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) с поддержкой протокола dirty-state.

### 13-11-2020
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) с поддержкой протокола save-handler.

### 10-11-2020
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) в новой карточке Контрагента.

### 09-11-2020
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) в Счете покупателю.

### 22-10-2020
**Добавлено**
- [VendorApi 1.0](#/vendor-api/authentication#1-vendor-api-10):
  Новый эндпоинт на стороне МоегоСклада: [Получение статуса решения на аккаунте](#/vendor-api/moysklad-endpoints#3-poluchenie-statusa-resheniya-na-akkaunte).

### 08-10-2020
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) с поддержкой селектора групп товаров.

### 22-09-2020
**Изменено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) в Заказе покупателя и Отгрузке.

### 18-08-2020
**Добавлено**
- Версия 2 [дескриптора решений](#/developer-guide/app-descriptor#2-deskriptor-resheniya):
  [Виджеты](#/developer-guide/widgets#2-vidzhety) в карточке контрагента.
