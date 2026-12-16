---
title: "Unprotected admin functionality"
date: 2026-05-21 23:48:00 +0900
categories: ["PortSwigger", "Access control vulnerabilities"]
tags: []
render_with_liquid: false
notion_id: "367eaafe-e12e-803f-b7fe-ced823b44102"
notion_url: "https://app.notion.com/p/Unprotected-admin-functionality-367eaafee12e803fb7feced823b44102"
notion_last_edited: "2026-12-16T19:14:00.000Z"
---

<div class="notion-page" markdown="1">

출처: <a href="https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality">https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality</a>

### 문제 설명
{: id="문제-설명"}

- 이 실습에는 보호되지 않은 관리자 패널이 있다.
- 사용자 <code>carlos</code>를 삭제하여 실습을 해결한다.
{: .notion-bulleted-list-item}

<div class="notion-blank"></div>

<div class="notion-blank"></div>

### 풀이
{: id="풀이"}

![Snapzy\_2026-12-17\_04-02-53\_251](/assets/img/notion/367eaafee12e803fb7feced823b44102/Snapzy_2026-12-17_04-02-53_251.png){: w="728" h="101" }

robots.txt의 Disallow 항목에서 관리자 패널 경로를 확인할 수 있다. 해당 경로로 접속하면 로그인하지 않은 상태에서도 관리자 패널에 접근할 수 있다. 관리자 기능에 대한 접근 통제가 적용되지 않아 carlos 사용자를 삭제할 수 있다.

![image](/assets/img/notion/367eaafee12e803fb7feced823b44102/image.png){: w="1582" h="678" }

</div>
