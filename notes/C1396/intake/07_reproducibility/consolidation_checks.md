# Consolidation checks

- All eight original audit input hashes match (see `original_input_verification.txt`).
- Four corrected research manuscripts and the overview were rebuilt with two pdfLaTeX passes. The output pages (I: 14; II: 17; III: 16; IV: 19; overview: 3) were rendered and visually inspected in contact sheets.
- Packet V and the visual proof are preserved unchanged from the last delivered editions.
- All earlier certificate scripts and their historical execution outputs, the independent checker and the red-team replay logs are retained. This consolidation did not rerun the entire mathematical certificate suite or conduct a fresh literature audit.
- The new reproducibility runner provides hash verification, exact-check replay, optional experiments and PDF rebuild commands. Its hash verification mode was exercised in this consolidation.
- Packet III's standalone and archive-internal historical PDFs have different SHA-256 digests but the same page count and extracted text. Both are preserved.
