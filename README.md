Я сделал прогу-лаунчер бота, которым можно управлять пк! Ну тип выключать его, в сон кидать, перезапускать... Пока это все функции... Он ещё может отвечать на "Раф"

А вообще функции:
- Переключение медиа на пк (Вперед, назад и остановить)
- Выключение, перезапуск, сон и блокировка ПК
- Сворачивание и разворачивание всех окон
- Замерить показатели ПК (нагрузка на ЦП, ГП и температура ГП)
- Скриншот экрана в данный момент
- Изменение громкости на ПК
- Вывести ошибку со своим текстом (как шутка)

Нужно конечно же распаковать куда-то зипку всю эту.

Запустить (при установленным Python 3.14 и выше) файл Addiction.py.

Код для CloudFlare Workers (нужно создать аккаунт на сайте, сделать прогу и просто вписать туда этот код и нажать Deploy. Потом скопировать ваш URL адрес справа и вписать его в прогу). Если вы не из РФ, то напишите в поле ввода для CFW - "https://api.telegram.org/" (СО СЛЕШЕМ В КОНЦЕ, ТОЖЕ САМОЕ И К ССЫЛКЕ НА CFW):

```
export default {
  async fetch(request, env, ctx) {
    if (request.method === 'OPTIONS') {
      return new Response(null, {
        headers: {
          'Access-Control-Allow-Origin': '*',
          'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
          'Access-Control-Allow-Headers': '*',
          'Access-Control-Max-Age': '86400',
        },
      });
    }

    const url = new URL(request.url);
    const apiUrl = `https://api.telegram.org${url.pathname}${url.search}`;
    
    const isFileUpload = /\/send(Photo|Document|Video|Audio|Animation|Sticker|Voice)/.test(url.pathname);

    try {
      let modifiedRequest;
      if (isFileUpload && request.method === 'POST') {
        const contentType = request.headers.get('content-type') || '';
        
        if (contentType.includes('multipart/form-data')) {
          const headers = new Headers(request.headers);
          headers.delete('host');
          headers.delete('content-encoding');
          
          modifiedRequest = new Request(apiUrl, {
            method: request.method,
            headers: headers,
            body: request.body, // поток
            redirect: 'follow',
          });
        } 
        else if (contentType.includes('application/json')) {
          const data = await request.json();
        } else {
          modifiedRequest = new Request(apiUrl, {
            method: request.method,
            headers: request.headers,
            body: request.body,
            redirect: 'follow',
          });
        }
      } else {
        const headers = new Headers(request.headers);
        headers.delete('host');
        headers.delete('content-length');
        modifiedRequest = new Request(apiUrl, {
          method: request.method,
          headers: headers,
          body: request.body,
          redirect: 'follow',
        });
      }

      const response = await fetch(modifiedRequest);

      const contentType = response.headers.get('content-type') || '';

      if (contentType.includes('application/json')) {
        const data = await response.json();
        if (!data.ok) {
          console.error('Telegram API error:', data.description);
        }
        return new Response(JSON.stringify(data), {
          status: response.status,
          headers: {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
          },
        });
      } else {
        const newResponse = new Response(response.body, {
          status: response.status,
          statusText: response.statusText,
          headers: response.headers,
        });
        newResponse.headers.set('Access-Control-Allow-Origin', '*');
        return newResponse;
      }

    } catch (error) {
      console.error('Worker error:', error);
      return new Response(JSON.stringify({
        ok: false,
        error_code: 500,
        description: `Proxy error: ${error.message}`,
      }), {
        status: 500,
        headers: {
          'Content-Type': 'application/json',
          'Access-Control-Allow-Origin': '*',
        },
      });
    }
  },
};
```

Так же в @BotFather сделайте бота и скопируйте его токен в бота.

Узнайте свой юзер айди (для владельцев ayugram в профиле, а для других в боте @userinfobot) и так же впишите в прогу.

После всех шаманств можно запускать бота и  радоваться жизни!
