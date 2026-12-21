# Website notes

- The source of truth is github.com/kalandramo/lantai.
- Distinguish implemented code from architecture documents and future plans.
- Keep commands, configuration keys, file paths, versions, and checksums identical to the source repository.
- Do not invent releases, package links, checksums, performance figures, users, or testimonials.
- Keep Chinese and English content aligned. Do not translate identifiers or command examples.
- The OINK module is pinned in go.mod; keep output and Goldmark settings in hugo.yml.
- assets/source/, content/spec/ (except its hand-written language entry pages), and data/source-manifest.json are generated from committed files in github.com/kalandramo/lantai by the sync workflow; do not edit generated pages by hand. Publish all spec/**/*.md, including idea/ and logs/, as a generated Chinese source view using the same section tree as docs/. The English entry links to the corresponding Chinese section.
- Public pages remain curated content. Check data/source-manifest.json before copying a command, configuration key, path, version, or release fact into a page.
