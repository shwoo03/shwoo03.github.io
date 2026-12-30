---
title: "Web shell upload via Content-Type restriction bypass"
date: 2026-07-19 00:56:00 +0900
categories: ["PortSwigger", "File upload vulnerabilities"]
tags: []
render_with_liquid: false
notion_id: "3a1eaafe-e12e-80b5-91e5-ef2dbbeb5689"
notion_url: "https://app.notion.com/p/Web-shell-upload-via-Content-Type-restriction-bypass-3a1eaafee12e80b591e5ef2dbbeb5689"
notion_last_edited: "2026-12-30T13:37:00.000Z"
---

<div class="notion-page" markdown="1">

출처: <a href="https://portswigger.net/web-security/file-upload/lab-file-upload-web-shell-upload-via-content-type-restriction-bypass">https://portswigger.net/web-security/file-upload/lab-file-upload-web-shell-upload-via-content-type-restriction-bypass</a>

### 문제 설명
{: id="문제-설명"}

이 실습에는 취약한 이미지 업로드 기능이 있다. 이 기능은 사용자가 예상하지 않은 파일 유형을 업로드하지 못하도록 시도하지만, 이를 확인하기 위해 사용자가 제어할 수 있는 입력값을 검사하는 방식에 의존한다.

실습을 해결하려면 기본적인 PHP 웹 셸을 업로드하고 이를 사용하여 <code>/home/carlos/secret</code> 파일의 내용을 유출하라. 실습 배너에 제공된 버튼을 사용하여 이 비밀값을 제출하라.

다음 자격 증명을 사용하여 자신의 계정에 로그인할 수 있다. <code>wiener:peter</code>

<div class="notion-blank"></div>

<div class="notion-blank"></div>

### 문제 풀이
{: id="문제-풀이"}

처음에 php 확장자로 된 파일을 업로드하면 다음과 같은 응답이 온다.

![Snapzy\_2026-12-30\_22-29-28\_153](/assets/img/notion/3a1eaafee12e80b591e5ef2dbbeb5689/Snapzy_2026-12-30_22-29-28_153.png){: w="369" h="164" }

하지만 해당 문제 설명에 나온듯이 클라이언트가 보내는 요청의 Content-Type을 서버가 무조건 신뢰하기 때문에 해당 서버에서 허용하는 image/png 형식으로 바꿔서 전송하면 될것이다.

![Snapzy\_2026-12-30\_22-36-55\_942](/assets/img/notion/3a1eaafee12e80b591e5ef2dbbeb5689/Snapzy_2026-12-30_22-36-55_942.png){: w="376" h="345" }

전송하면 200 OK 가 뜨며 업로드가 성공적으로 됐다고 한다.

![Snapzy\_2026-12-30\_22-31-44\_120](/assets/img/notion/3a1eaafee12e80b591e5ef2dbbeb5689/Snapzy_2026-12-30_22-31-44_120.png){: w="972" h="196" }

해당 파일의 위치는 다음과 같으므로 접속해서 명령어를 실행해보자.

```plaintext
/files/avatars/webshell.php?cmd=cat%20/home/carlos/secret
```

![Snapzy\_2026-12-30\_22-37-13\_764](/assets/img/notion/3a1eaafee12e80b591e5ef2dbbeb5689/Snapzy_2026-12-30_22-37-13_764.png){: w="2120" h="167" }

<code>4c84vRVMNmzToVEkciSyPCpcAXqUV6gD</code>

![Snapzy\_2026-12-30\_22-37-31\_338](/assets/img/notion/3a1eaafee12e80b591e5ef2dbbeb5689/Snapzy_2026-12-30_22-37-31_338.png){: w="3091" h="519" }

<div class="notion-blank"></div>

</div>
