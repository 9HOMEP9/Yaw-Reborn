Я сделал прогу-лаунчер бота, которым можно управлять пк! Ну тип выключать его, в сон кидать, перезапускать... Пока это все функции... Он ещё может отвечать на "Раф"

Нужно конечно же распаковать куда-то зипку всю эту.

Код для CloudFlare Workers (нужно создать аккаунт на сайте, сделать прогу и просто вписать туда этот код и нажать Deploy. Потом скопировать ваш URL адрес справа и вписать его в прогу). Если вы не из РФ, то это всё равно нужно делать, хоть оно и сделано для обхода блокировок. Мне лень делать несколько вариантов:

```
export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    
    const apiUrl = `https://api.telegram.org${url.pathname}${url.search}`;
    
    const modifiedRequest = new Request(apiUrl, {
      method: request.method,
      headers: request.headers,
      body: request.body,
      redirect: "follow"
    });
    
    try {
      const response = await fetch(modifiedRequest);
      return response;
    } catch (error) {
      return new Response(JSON.stringify({
        ok: false,
        error: error.message
      }), {
        status: 500,
        headers: { 'Content-Type': 'application/json' }
      });
    }
  },
};
```

Так же в @BotFather сделайте бота и скопируйте его токен в бота.

Узнайте свой юзер айди (для владельцев ayugram в профиле, а для других в боте @userinfobot) и так же впишите в прогу.

После всех шаманств можно запускать бота и  радоваться жизни!
