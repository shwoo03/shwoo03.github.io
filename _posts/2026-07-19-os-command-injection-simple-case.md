---
title: "OS command injection, simple case"
date: 2026-07-19 01:07:00 +0900
categories: ["PortSwigger", "OS command injection"]
tags: []
render_with_liquid: false
notion_id: "3a1eaafe-e12e-80a8-abc8-c5e04e719a7a"
notion_url: "https://app.notion.com/p/OS-command-injection-simple-case-3a1eaafee12e80a8abc8c5e04e719a7a"
notion_last_edited: "2026-12-30T13:47:00.000Z"
---

<div class="notion-page" markdown="1">

출처: <a href="https://portswigger.net/web-security/os-command-injection/lab-simple">https://portswigger.net/web-security/os-command-injection/lab-simple</a>

### 문제 설명
{: id="문제-설명"}

이 실습의 상품 재고 확인 기능에는 OS 명령어 인젝션 취약점이 있다.

애플리케이션은 사용자가 제공한 상품 ID와 매장 ID가 포함된 셸 명령어를 실행하고, 명령어의 원시 출력을 응답에 반환한다.

실습을 해결하려면 <code>whoami</code> 명령어를 실행하여 현재 사용자의 이름을 확인하라.

<div class="notion-blank"></div>

<div class="notion-blank"></div>

### 문제 개요
{: id="문제-개요"}

재고 확인기능을 호출하면 다음과 같은 POST 요청이 나가고 문제 설명에 있던것 처럼 ID 값에 쉘 명령어를 넣어보면된다.

```php
1  &  whoami
```

![Snapzy\_2026-12-30\_22-47-31\_401](/assets/img/notion/3a1eaafee12e80a8abc8c5e04e719a7a/Snapzy_2026-12-30_22-47-31_401.png){: w="378" h="143" }

<code>peter-L92teS</code>

![Snapzy\_2026-12-30\_22-47-41\_545](/assets/img/notion/3a1eaafee12e80a8abc8c5e04e719a7a/Snapzy_2026-12-30_22-47-41_545.png){: w="2465" h="492" }

</div>
