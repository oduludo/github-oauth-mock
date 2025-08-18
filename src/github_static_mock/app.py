import json
import logging

from typing import Annotated

from fastapi import FastAPI, Form, Response, Request, Query, status, HTTPException
import uvicorn

from github_static_mock.models import AuthorizeQueryParams, AccessTokenResponse, UserResponse

logger = logging.getLogger(__name__)
app = FastAPI()

@app.get('/login/oauth/authorize')
def authorize(query: Annotated[AuthorizeQueryParams, Query()]):
    """
    Authorize application.

    http://localhost:9000/login/oauth/authorize?response_type=code&client_id=Ov23liuEhYT3CT9Yh6VA&scope=user%3Alogin%2Cname&state=JQOy3kw1PDiQh662ln4DuTGX20ajwb&redirect_uri=http%3A%2F%2Flocalhost%3A8000%2Foauth%2Fgithub%2Fcallback

    :param request:
    :param query:
    :return:
    """
    logger.info(f'Authorize request: {query.model_dump_json()}')
    print(query.redirect_uri)

    return Response(
        status_code=status.HTTP_302_FOUND,
        headers={
            'Location': f'{query.redirect_uri}?code=SplxlOBeZQQYbYS6WxSbIA&state={query.state}'
        },
    )


@app.post('/login/oauth/access_token')
def access_token(grant_type: Annotated[str, Form()], code: Annotated[str, Form()]):
    """
    Exchange code for access token.

    NOTE: This endpoint receives form data (application/x-www-form-urlencoded), not JSON. This is the standard for the
    GitHub API. While GitHub also supports application/json and application/xml, this mock does not.

    As this endpoint implementation is static, the grant_type and code are ignored.
    :return:
    """
    return AccessTokenResponse(
        access_token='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',
        token_type='bearer',
        scope=''
    )


@app.get('/user')
def user(request: Request):
    if 'Bearer ' not in request.headers.get('Authorization', ''):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    m = UserResponse(**{
        "login": "fred",
        "id": 14993302,
        "node_id": "MDQ6VXNlcjE0OTkzMzAy",
        "avatar_url": "https://avatars.githubusercontent.com/u/14993302?v=4",
        "gravatar_id": "",
        "url": "https://api.github.com/users/oduludo",
        "html_url": "https://github.com/oduludo",
        "followers_url": "https://api.github.com/users/oduludo/followers",
        "following_url": "https://api.github.com/users/oduludo/following{/other_user}",
        "gists_url": "https://api.github.com/users/oduludo/gists{/gist_id}",
        "starred_url": "https://api.github.com/users/oduludo/starred{/owner}{/repo}",
        "subscriptions_url": "https://api.github.com/users/oduludo/subscriptions",
        "organizations_url": "https://api.github.com/users/oduludo/orgs",
        "repos_url": "https://api.github.com/users/oduludo/repos",
        "events_url": "https://api.github.com/users/oduludo/events{/privacy}",
        "received_events_url": "https://api.github.com/users/oduludo/received_events",
        "type": "User",
        "user_view_type": "public",
        "site_admin": False,
        "name": "Freddy Fredson",
        "company": "KPN",
        "blog": "",
        "location": "The Netherlands",
        "email": None,
        "hireable": None,
        "bio": None,
        "twitter_username": None,
        "notification_email": None,
        "public_repos": 6,
        "public_gists": 3,
        "followers": 7,
        "following": 5,
        "created_at": "2015-10-06T08:40:53Z",
        "updated_at": "2025-08-06T15:43:33Z"
    })
    return m


def start():
    """Launched with `poetry run start` at root level"""
    uvicorn.run('github_static_mock.app:app', host='0.0.0.0', port=9000, reload=True)

if __name__ == '__main__':
    start()
