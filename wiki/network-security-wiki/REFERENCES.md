# Official References & Learning Sources

> Ưu tiên chuẩn gốc (IETF RFC), NIST, CISA, OWASP và tài liệu vendor. Mốc tổng hợp: 21/11/2026. Nội dung diễn giải tiếng Việt, không sao chép nguyên văn nguồn.

## Protocol standards (IETF/RFC Editor)
1. **RFC 9293 — TCP**: https://www.rfc-editor.org/rfc/rfc9293
2. **RFC 768 — UDP**: https://www.rfc-editor.org/rfc/rfc768
3. **RFC 791 — IPv4**: https://www.rfc-editor.org/rfc/rfc791
4. **RFC 1918 — Address Allocation for Private Internets**: https://www.rfc-editor.org/rfc/rfc1918
5. **RFC 5737 — IPv4 Address Blocks Reserved for Documentation**: https://www.rfc-editor.org/rfc/rfc5737
6. **RFC 826 — ARP**: https://www.rfc-editor.org/rfc/rfc826
7. **RFC 1034/1035 — DNS**: https://www.rfc-editor.org/rfc/rfc1034 ; https://www.rfc-editor.org/rfc/rfc1035
8. **RFC 2131 — DHCP**: https://www.rfc-editor.org/rfc/rfc2131
9. **RFC 8446 — TLS 1.3**: https://www.rfc-editor.org/rfc/rfc8446
10. **RFC 9114 — HTTP/3**: https://www.rfc-editor.org/rfc/rfc9114
11. **RFC 9000 — QUIC**: https://www.rfc-editor.org/rfc/rfc9000
12. **RFC 3022 — Traditional NAT**: https://www.rfc-editor.org/rfc/rfc3022
13. **RFC 3021 — Using /31 Prefixes on IPv4 Point-to-Point Links**: https://www.rfc-editor.org/rfc/rfc3021

## Security architecture / policy
14. **NIST SP 800-41 Rev. 1 — Guidelines on Firewalls and Firewall Policy**: https://csrc.nist.gov/pubs/sp/800/41/r1/final
15. **NIST SP 800-207 — Zero Trust Architecture**: https://csrc.nist.gov/pubs/sp/800/207/final
16. **NIST SP 800-61 Rev. 3 — Incident Response Recommendations**: https://csrc.nist.gov/pubs/sp/800/61/r3/final
17. **NIST SP 800-52 Rev. 2 — TLS Configuration Guidelines**: https://csrc.nist.gov/pubs/sp/800/52/r2/final
18. **CISA — Network Segmentation**: https://www.cisa.gov/sites/default/files/publications/layering-network-security-segmentation_infographic_508_0.pdf
19. **CISA / partners — Network Infrastructure Security**: https://www.cyber.gov.au/advisory/enhanced-visibility-and-hardening-guidance-for-communications-infrastructure
20. **OWASP Network Segmentation Cheat Sheet**: https://cheatsheetseries.owasp.org/cheatsheets/Network_Segmentation_Cheat_Sheet.html

## Tools / vendor documentation
21. **Nmap Reference Guide**: https://nmap.org/book/man.html
22. **Wireshark User's Guide**: https://www.wireshark.org/docs/wsug_html_chunked/
23. **tcpdump man page**: https://www.tcpdump.org/manpages/tcpdump.1.html
24. **Wi-Fi Alliance WPA3 overview**: https://www.wi-fi.org/discover-wi-fi/security
25. **Microsoft Windows commands**: https://learn.microsoft.com/windows-server/administration/windows-commands/
26. **Red Hat firewalld**: https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/configuring_firewalls_and_packet_filters/

## Cross-reference by chapter
- 01 OSI/TCP: 1,2,9,10,11.
- 02 Addressing/subnet: 3,4,5,13.
- 03 Switching/routing/NAT/ARP: 6,12,18,19.
- 04 DNS/DHCP/ports: 7,8,25.
- 05 Firewall/DMZ/LB/proxy: 14,18,19,20.
- 06 WPA3/VPN: 24,15.
- 07 TLS/CIA/MFA: 9,15,17.
- 08 MITM/DDoS/IDS/IPS: 14,16,18,20.
- 09/10 Troubleshooting/labs: 21,22,23,25,26.
- 12/13 Enterprise architecture & operations: 14–20.

## Quality notes
Số cổng là defaults, không định danh chính xác traffic bất kể cấu hình. Nmap output, certificate names, NAT public IPs, network diagrams và firewall policies trong wiki là **minh họa**; chưa chạy packet captures hay deployment tests. Kiểm tra version chính thức, thiết bị cụ thể và local change policy trước khi áp dụng.
