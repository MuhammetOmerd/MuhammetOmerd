<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img alt="Muhammed Nur Hamduömer — secure handshake" src="assets/hero-light.svg" width="880">
  </picture>
</p>

<p align="center">
  <a href="mailto:muhammetomer0101@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white" alt="Email"></a>
  <a href="https://www.linkedin.com/in/muhammed-nur-hamdu%C3%B6mer-0476843a1/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://my-portfolio-site-sage-iota.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-000000?style=flat-square&logo=vercel&logoColor=white" alt="Portfolio"></a>
</p>

<p align="center"><em>I like systems where every claim is backed by a test, and every failure says what it is.</em></p>

---

## whoami

I'm a **2nd-year Computer Engineering student at İstanbul Sağlık ve Teknoloji Üniversitesi (İSTÜN)**.
Most of my time goes into two things: **secure systems software in C++** and **applied machine learning**.

Right now that means **NetGuard Core**, the secure messaging MVP my team is building for the
**Teknopark İstanbul HASAT 2026** entrepreneurship program. I care less about how many features
a project has and more about whether each one can be explained, tested and defended.

## secure systems

Encrypting data is the easy part. The hard part is everything around it: what happens when a
message arrives twice, when a connection drops before the acknowledgement, when a key file has the
wrong permissions, or when a frame claims to be 4 GB long.

So in NetGuard the rules are simple: **length is checked before memory is allocated, unverified
data is never delivered, and the sender always reports an honest outcome** —
`delivered`, `unresolved` or `failed`. Every one of those rules has a test.

## applied ML

On the other side I build small, complete ML products: take messy data, train a model that is good
enough, and put it behind an interface a non-technical person can actually use.

## projects

<table>
<tr>
<td width="50%" valign="top">

#### 🔐 NetGuard Core

Encrypted, acknowledged message and file transfer between computers on a local network.
AES-256-GCM with authenticated headers, optional **mutual TLS 1.3** with a private CA, ACKs with
bounded retries and at-most-once delivery, key rotation, and an encrypted message vault.
Tested with CTest, GCC + Clang `-Werror`, ASan/UBSan, libFuzzer and GitHub Actions CI.

*In progress:* Noise XX device sessions · Qt 6 desktop app · native Windows build.

`C++17` `OpenSSL 3` `TLS 1.3` `CMake` `Linux` · <sub>private repo — demo on request</sub>

</td>
<td width="50%" valign="top">

#### 🧠 NexHR

HR analytics web app: analyses employee data with machine learning, estimates attrition risk
and generates PDF reports.

`Python` `scikit-learn` `Supabase` `Streamlit` · <sub><a href="https://muhammetomer-nexhr.streamlit.app">live demo</a></sub>

</td>
</tr>
</table>

## stack

| | |
|---|---|
| **systems & security** | C++17 · CMake · OpenSSL 3 · TLS 1.3 · POSIX sockets · Linux · Bash · Qt 6 |
| **ML & data** | Python · scikit-learn · PostgreSQL / Supabase · Streamlit |
| **web** | JavaScript · React · HTML / CSS |
| **practice** | Git & pull requests · GitHub Actions · sanitizers & fuzzing · threat modelling · design docs |

## contributions

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MuhammetOmerd/MuhammetOmerd/output/github-snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/MuhammetOmerd/MuhammetOmerd/output/github-snake.svg">
    <img alt="contribution graph snake" src="https://raw.githubusercontent.com/MuhammetOmerd/MuhammetOmerd/output/github-snake.svg">
  </picture>
</p>

---

<p align="center">
  <a href="mailto:muhammetomer0101@gmail.com">Email</a> ·
  <a href="https://www.linkedin.com/in/muhammed-nur-hamdu%C3%B6mer-0476843a1/">LinkedIn</a> ·
  <a href="https://my-portfolio-site-sage-iota.vercel.app/">Portfolio</a> ·
  <a href="https://github.com/MuhammetOmerd">GitHub</a>
</p>
