---
title: "User role controlled by request parameter"
date: 2026-05-21 23:57:00 +0900
categories: ["PortSwigger", "Access control vulnerabilities"]
tags: []
render_with_liquid: false
notion_id: "367eaafe-e12e-8093-a25e-dd7921805475"
notion_url: "https://app.notion.com/p/User-role-controlled-by-request-parameter-367eaafee12e8093a25edd7921805475"
notion_last_edited: "2026-12-16T19:21:00.000Z"
---

<div class="notion-page" markdown="1">

출처: <a href="https://portswigger.net/web-security/access-control/lab-user-role-controlled-by-request-parameter">https://portswigger.net/web-security/access-control/lab-user-role-controlled-by-request-parameter</a>

### 문제 설명
{: id="문제-설명"}

- 이 실습에는 <code>/admin</code>에 관리자 패널이 있다. 이 패널은 위조 가능한 쿠키를 사용하여 관리자를 식별한다.
- 관리자 패널에 접근하고 이를 사용하여 사용자 <code>carlos</code>를 삭제함으로써 실습을 해결한다.
- 다음 자격 증명을 사용하여 자신의 계정에 로그인할 수 있다.
  - <code>wiener:peter</code>
  {: .notion-bulleted-list-item}
{: .notion-bulleted-list-item}

<div class="notion-blank"></div>

<div class="notion-blank"></div>

### 풀이
{: id="풀이"}

![Snapzy\_2026-12-17\_04-17-24\_659](/assets/img/notion/367eaafee12e8093a25edd7921805475/Snapzy_2026-12-17_04-17-24_659.png){: w="764" h="467" }

로그인 후 쿠키를 확인하면 Admin=false가 설정된 것을 볼 수 있다. Admin 쿠키의 값을 true로 변경하면 서버가 해당 요청을 관리자의 요청으로 취급해 관리자 패널에 접근할 수 있다.

![Snapzy\_2026-12-17\_04-19-24\_169](/assets/img/notion/367eaafee12e8093a25edd7921805475/Snapzy_2026-12-17_04-19-24_169.png){: w="1218" h="442" }

관리자 패널에서 carlos 사용자를 삭제하면 실습이 완료된다. 이 취약점은 사용자가 변경할 수 있는 쿠키 값을 서버가 관리자 여부 판단에 그대로 신뢰하기 때문에 발생한다.

</div>
