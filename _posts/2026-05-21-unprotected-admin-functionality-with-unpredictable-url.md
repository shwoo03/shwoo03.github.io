---
title: "Unprotected admin functionality with unpredictable URL"
date: 2026-05-21 23:53:00 +0900
categories: ["PortSwigger", "Access control vulnerabilities"]
tags: []
render_with_liquid: false
notion_id: "367eaafe-e12e-80d2-9a32-d2366d56d3d5"
notion_url: "https://app.notion.com/p/Unprotected-admin-functionality-with-unpredictable-URL-367eaafee12e80d29a32d2366d56d3d5"
notion_last_edited: "2026-12-16T19:14:00.000Z"
---

<div class="notion-page" markdown="1">

출처: <a href="https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality-with-unpredictable-url">https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality-with-unpredictable-url</a>

### 문제 설명
{: id="문제-설명"}

- 이 실습에는 보호되지 않은 관리자 패널이 있다. 이 패널은 예측할 수 없는 위치에 있지만, 그 위치는 애플리케이션 어딘가에 공개되어 있다.
- 관리자 패널에 접근하고 이를 사용하여 사용자 <code>carlos</code>를 삭제함으로써 실습을 해결한다.
{: .notion-bulleted-list-item}

<div class="notion-blank"></div>

<div class="notion-blank"></div>

### 풀이
{: id="풀이"}

![Snapzy\_2026-12-17\_04-09-14\_900](/assets/img/notion/367eaafee12e80d29a32d2366d56d3d5/Snapzy_2026-12-17_04-09-14_900.png){: w="549" h="175" }

홈페이지 소스의 JavaScript를 보면 isAdmin이 true일 때 관리자 페이지 링크를 표시하도록 되어 있다. 링크가 화면에 표시되지 않더라도 JavaScript 코드에 관리자 페이지의 URL이 포함되어 있어 경로를 확인할 수 있다.

확인한 URL로 접속하면 관리자 권한 확인 없이 관리자 패널에 접근할 수 있다. 이곳에서 carlos 사용자를 삭제하면 실습이 완료된다.

관리자 링크를 숨기는 것은 접근 통제가 아니고 서버는 관리자 페이지와 사용자 삭제 기능에 대한 요청마다 사용자의 인증 상태와 관리자 권한을 확인해야 함.

![Snapzy\_2026-12-17\_04-11-46\_554](/assets/img/notion/367eaafee12e80d29a32d2366d56d3d5/Snapzy_2026-12-17_04-11-46_554.png){: w="1835" h="524" }

<div class="notion-blank"></div>

</div>
