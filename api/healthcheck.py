from falcon import HTTP_OK, Request, Response


class HealthCheck:
    async def on_get(self, req: Request, resp: Response):
        resp.status = HTTP_OK
        resp.media = {'status': 'ok'}
