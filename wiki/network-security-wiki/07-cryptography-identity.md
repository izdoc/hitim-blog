# 07 — CIA Triad, HTTPS/TLS, PKI, MFA, Least Privilege

## CIA Triad
| Property | Bảo vệ | Tấn công điển hình | Control |
|---|---|---|---|
| Confidentiality | Không tiết lộ trái phép | Sniffing, data leak | TLS, encryption, access control |
| Integrity | Không thay đổi trái phép | Packet/data tampering | MAC/HMAC, signatures, hashes with authenticity validation |
| Availability | Có thể dùng khi cần | DoS/DDoS, outages | HA, backup, rate limit, capacity |

**Attacker alters data in transit** → Integrity. **Web server unreachable during flood** → Availability. **Encrypt database so only authorized read** → Confidentiality. Encryption alone không thay thế database authorization; TDE bảo vệ at-rest nhưng user có quyền SELECT vẫn đọc được data.

## HTTP vs HTTPS
- HTTP plaintext thông thường: TCP 80.
- HTTPS: HTTP protected with TLS, thường TCP 443; HTTP/3 uses QUIC over UDP 443.
- TLS provides confidentiality, authentication (thường server), data integrity.
- SSL cũ không còn được khuyến nghị; dùng TLS 1.2/1.3 theo policy.

## TLS Handshake và Certificate
TLS Server trình **X.509 Digital Certificate** để client xác minh server identity. Validation bao gồm:
1. Chain to trusted root CA, issuer signatures.
2. Certificate validity dates.
3. Hostname matches Subject Alternative Name (SAN).
4. Appropriate key usage/algorithm, revocation checks as supported.
5. Proof of private key possession in protocol handshake.

**TLS 1.3 nuance:** handshake messages như Certificate được encrypted bằng handshake traffic keys, còn application data encrypted sau khi hoàn tất handshake. Đừng mô tả tất cả handshake đều plaintext.

**MITM mitigation:** Enforce TLS + validate certificates; không bỏ qua certificate warnings, không vô hiệu hóa validation trong client software.

## Cryptography distinctions
- **Encryption:** có thể decrypt với key.
- **Hash:** one-way digest; không phải encryption và không tự cung cấp authenticity.
- **HMAC:** integrity + authenticity với shared secret.
- **Digital Signature:** asymmetric authenticity/integrity, hỗ trợ non-repudiation trong bối cảnh quản lý khóa/identity phù hợp.
- **PKI:** CA, certificate lifecycle, private key storage, renewal/rotation.

## MFA và Authentication Factors
| Factor | English | Ví dụ |
|---|---|---|
| Knowledge | Something you know | Password, PIN |
| Possession | Something you have | TOTP authenticator, FIDO2 security key |
| Inherence | Something you are | Fingerprint, Face |

OTP từ Authenticator App → **Something you have**, không phải Something you know chỉ vì người dùng phải gõ mã. TOTP có rủi ro real-time phishing; phishing-resistant authentication như FIDO2/WebAuthn là lựa chọn mạnh hơn cho accounts nhạy cảm.

## Least Privilege / Zero Trust
- **Least Privilege:** users, devices và service accounts chỉ được minimum required access.
- **RBAC:** quyền theo role; review khi chuyển vị trí/nghỉ việc.
- **Default Deny:** không cấp quyền nếu thiếu allow rõ ràng.
- **Zero Trust:** never grant access solely because the source is "inside LAN"; verify identity, device posture, policy and context.

## Practical controls
SQL Server: TLS in transit, backup encryption, permissions least privilege, TDE at rest, Always Encrypted cho sensitive columns theo nhu cầu. API: TLS, authentication/authorization, secrets management, audit logs. Không log password, token hoặc plaintext PII.
