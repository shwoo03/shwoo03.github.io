---
title: "User ID controlled by request parameter, with unpredictable user IDs"
date: 2026-05-22 00:01:00 +0900
categories: ["PortSwigger", "Access control vulnerabilities"]
tags: []
render_with_liquid: false
notion_id: "367eaafe-e12e-80e9-a7b1-e6e4c488b2f2"
notion_url: "https://app.notion.com/p/User-ID-controlled-by-request-parameter-with-unpredictable-user-IDs-367eaafee12e80e9a7b1e6e4c488b2f2"
notion_last_edited: "2026-12-16T19:34:00.000Z"
---

<div class="notion-page" markdown="1">

출처: <a href="https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-unpredictable-user-ids">https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-unpredictable-user-ids</a>

### 문제 설명
{: id="문제-설명"}

- 이 실습에는 사용자 계정 페이지에 수평 권한 상승 취약점이 있지만, GUID로 사용자를 식별한다.
- 실습을 해결하려면 <code>carlos</code>의 GUID를 찾은 다음, 그의 API 키를 정답으로 제출한다.
- 다음 자격 증명을 사용하여 자신의 계정에 로그인할 수 있다.
  - <code>wiener:peter</code>
  {: .notion-bulleted-list-item}
{: .notion-bulleted-list-item}

<div class="notion-blank"></div>

<div class="notion-blank"></div>

### 풀이
{: id="풀이"}

![Snapzy\_2026-12-17\_04-31-51\_076](/assets/img/notion/367eaafee12e80e9a7b1e6e4c488b2f2/Snapzy_2026-12-17_04-31-51_076.png){: w="599" h="130" }

carlos가 작성한 게시물에서 작성자 이름을 누르면 이동하는 URL에서 carlos의 GUID를 확인할 수 있다.

wiener 계정으로 로그인한 뒤 My Account 페이지를 보면 URL의 id 파라미터에 사용자 GUID가 들어 있다. 이 값을 확인한 carlos의 GUID로 바꾸면 carlos의 계정 페이지가 표시되고, API 키를 확인할 수 있다. 이 키를 정답으로 제출하면 실습이 완료된다.

![Snapzy\_2026-12-17\_04-32-44\_169](/assets/img/notion/367eaafee12e80e9a7b1e6e4c488b2f2/Snapzy_2026-12-17_04-32-44_169.png){: w="1463" h="671" }

<div class="notion-blank"></div>

</div>
