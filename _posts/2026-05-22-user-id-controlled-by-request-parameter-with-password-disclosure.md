---
title: "User ID controlled by request parameter with password disclosure"
date: 2026-05-22 00:07:00 +0900
categories: ["PortSwigger", "Access control vulnerabilities"]
tags: []
render_with_liquid: false
notion_id: "367eaafe-e12e-805b-9e5e-f1b161399bb3"
notion_url: "https://app.notion.com/p/User-ID-controlled-by-request-parameter-with-password-disclosure-367eaafee12e805b9e5ef1b161399bb3"
notion_last_edited: "2026-12-16T19:43:00.000Z"
---

<div class="notion-page" markdown="1">

출처: <a href="https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-password-disclosure">https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-password-disclosure</a>

### 문제 설명
{: id="문제-설명"}

- 이 실습에는 현재 사용자의 기존 비밀번호가 마스킹된 입력에 미리 채워져 있는 사용자 계정 페이지가 있다.
- 실습을 해결하려면 관리자의 비밀번호를 가져온 다음, 이를 사용하여 사용자 <code>carlos</code>를 삭제한다.
- 다음 자격 증명을 사용하여 자신의 계정에 로그인할 수 있다.
  - <code>wiener:peter</code>
  {: .notion-bulleted-list-item}
{: .notion-bulleted-list-item}

<div class="notion-blank"></div>

<div class="notion-blank"></div>

### 문제 풀이
{: id="문제-풀이"}

![Snapzy\_2026-12-17\_04-39-37\_525](/assets/img/notion/367eaafee12e805b9e5ef1b161399bb3/Snapzy_2026-12-17_04-39-37_525.png){: w="772" h="442" }

My Account 페이지는 URL의 id 파라미터를 사용해 계정을 조회한다. 이 값을 administrator로 바꾸면 관리자 계정 페이지가 표시된다. 서버가 현재 로그인한 사용자에게 해당 계정 정보를 볼 권한이 있는지 제대로 확인하지 않기 때문이다.

![Snapzy\_2026-12-17\_04-40-38\_581](/assets/img/notion/367eaafee12e805b9e5ef1b161399bb3/Snapzy_2026-12-17_04-40-38_581.png){: w="743" h="1025" }

비밀번호는 화면에서 가려져 있지만, 서버가 보낸 HTML의 비밀번호 입력란에 실제 값이 포함되어 있다. 따라서 개발자 도구로 해당 입력 요소의 값을 확인할 수 있다. 확인한 비밀번호로 administrator 계정에 로그인한 뒤, 관리자 패널에서 carlos를 삭제하면 실습이 완료된다.

![image](/assets/img/notion/367eaafee12e805b9e5ef1b161399bb3/image.png){: w="1210" h="702" }

</div>
