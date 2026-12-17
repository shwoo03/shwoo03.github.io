---
title: "2FA simple bypass"
date: 2026-07-17 15:56:00 +0900
categories: ["PortSwigger", "Authentication"]
tags: []
render_with_liquid: false
notion_id: "3a0eaafe-e12e-8046-a2e8-e25eecee366d"
notion_url: "https://app.notion.com/p/2FA-simple-bypass-3a0eaafee12e8046a2e8e25eecee366d"
notion_last_edited: "2026-12-17T17:50:00.000Z"
---

<div class="notion-page" markdown="1">

출처: <a href="https://portswigger.net/web-security/authentication/multi-factor/lab-2fa-simple-bypass">https://portswigger.net/web-security/authentication/multi-factor/lab-2fa-simple-bypass</a>

### 문제 설명 
{: id="문제-설명"}

이 실습의 2단계 인증은 우회할 수 있다. 유효한 사용자 이름과 비밀번호는 이미 확보했지만, 사용자의 2FA 인증 코드에는 접근할 수 없다. 실습을 해결하려면 Carlos의 계정 페이지에 접근해야 한다.

- 자신의 자격 증명: <code>wiener:peter</code>
- 피해자의 자격 증명: <code>carlos:montoya</code>
{: .notion-bulleted-list-item}

<div class="notion-blank"></div>

<div class="notion-blank"></div>

### 문제 풀이 
{: id="문제-풀이"}

![Snapzy\_2026-12-18\_02-46-28\_661](/assets/img/notion/3a0eaafee12e8046a2e8e25eecee366d/Snapzy_2026-12-18_02-46-28_661.png){: w="898" h="441" }

사용자 이름과 비밀번호를 입력하면 2차 인증 화면으로 이동한다. 그러나 2차 인증을 완료하지 않은 상태에서도 계정 페이지에 접근할 수 있었다.

![Snapzy\_2026-12-18\_02-46-39\_237](/assets/img/notion/3a0eaafee12e8046a2e8e25eecee366d/Snapzy_2026-12-18_02-46-39_237.png){: w="1231" h="639" }

따라서 해당 취약점을 똑같이 Carlos 에게 적용하면 된다. 

![Snapzy\_2026-12-18\_02-47-40\_234](/assets/img/notion/3a0eaafee12e8046a2e8e25eecee366d/Snapzy_2026-12-18_02-47-40_234.png){: w="1226" h="495" }

</div>
