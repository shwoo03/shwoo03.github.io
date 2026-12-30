---
title: "Basic SSRF against the local server"
date: 2026-07-17 16:15:00 +0900
categories: ["PortSwigger", "Server-side request forgery (SSRF)"]
tags: []
render_with_liquid: false
notion_id: "3a0eaafe-e12e-80c7-9439-d208770d51c2"
notion_url: "https://app.notion.com/p/Basic-SSRF-against-the-local-server-3a0eaafee12e80c79439d208770d51c2"
notion_last_edited: "2026-12-30T13:03:00.000Z"
---

<div class="notion-page" markdown="1">

출처: <a href="https://portswigger.net/web-security/ssrf/lab-basic-ssrf-against-localhost">https://portswigger.net/web-security/ssrf/lab-basic-ssrf-against-localhost</a>

### 문제 설명
{: id="문제-설명"}

이 실습에는 내부 시스템에서 데이터를 가져오는 재고 확인 기능이 있다.

실습을 해결하려면 재고 확인 URL을 변경하여 <code>http://localhost/admin</code>의 관리 인터페이스에 접근하고 사용자 <code>carlos</code>를 삭제해야 한다.

<div class="notion-blank"></div>

<div class="notion-blank"></div>

### 문제 풀이
{: id="문제-풀이"}

![Snapzy\_2026-12-30\_21-58-47\_752](/assets/img/notion/3a0eaafee12e80c79439d208770d51c2/Snapzy_2026-12-30_21-58-47_752.png){: w="1115" h="553" }

stockApi 값을 http://localhost/admin으로 변경하면 서버가 자기 자신의 관리 페이지로 요청을 보낸다. 이 실습에서는 로컬에서 온 요청을 신뢰하므로 관리자 인증 없이 관리 페이지에 접근할 수 있다.

![Snapzy\_2026-12-30\_21-59-38\_953](/assets/img/notion/3a0eaafee12e80c79439d208770d51c2/Snapzy_2026-12-30_21-59-38_953.png){: w="364" h="256" }

```plaintext
stockApi=http%3a%2f%2flocalhost%2fadmin%2fdelete%3fusername%3dcarlos
```

해당 경로를 호출하면 lab이 완료된다.

![Snapzy\_2026-12-30\_22-03-35\_794](/assets/img/notion/3a0eaafee12e80c79439d208770d51c2/Snapzy_2026-12-30_22-03-35_794.png){: w="2924" h="615" }

</div>
