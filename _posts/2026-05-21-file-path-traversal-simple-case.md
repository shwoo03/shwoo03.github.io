---
title: "File path traversal, simple case"
date: 2026-05-21 23:45:00 +0900
categories: ["PortSwigger", "Path Traversal"]
tags: []
render_with_liquid: false
notion_id: "367eaafe-e12e-80fd-ac5b-deda59e3ab12"
notion_url: "https://app.notion.com/p/File-path-traversal-simple-case-367eaafee12e80fdac5bdeda59e3ab12"
notion_last_edited: "2026-12-16T19:14:00.000Z"
---

<div class="notion-page" markdown="1">

<strong>출처:</strong> <a href="https://portswigger.net/web-security/file-path-traversal/lab-simple">PortSwigger — File path traversal, simple case</a>

### 문제 설명
{: id="문제-설명"}

- 이 실습에는 상품 이미지 표시 기능에 경로 탐색 취약점이 포함되어 있다.
- 실습을 해결하려면 <code>/etc/passwd</code> 파일의 내용을 가져온다.
{: .notion-bulleted-list-item}

<div class="notion-blank"></div>

<div class="notion-blank"></div>

### 풀이
{: id="풀이"}

![image](/assets/img/notion/367eaafee12e80fdac5bdeda59e3ab12/image.png){: w="698" h="210" }

아무 게시물에 들어가서 사진을 들고오는 코드를 보면 /image?filename= 형식을 사용하는 것을 알 수 있다.

![Snapzy\_2026-12-17\_03-44-40\_217](/assets/img/notion/367eaafee12e80fdac5bdeda59e3ab12/Snapzy_2026-12-17_03-44-40_217.png){: w="1112" h="806" }

![Snapzy\_2026-12-17\_03-49-52\_152](/assets/img/notion/367eaafee12e80fdac5bdeda59e3ab12/Snapzy_2026-12-17_03-49-52_152.png){: w="1112" h="1066" }

path traversal 취약점을 활용하여 etc/passwd 를 읽을 수 있다.

<div class="notion-blank"></div>

</div>
