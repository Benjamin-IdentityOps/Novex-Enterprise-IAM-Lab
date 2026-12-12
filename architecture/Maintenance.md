# Architecture maintenance and recovery

Use diagrams.net to edit a Draw.io file as individual cards, lanes and connectors. For a coordinated visual and documentation update, implement the same change in source/models.py and regenerate. The data model is canonical. A regeneration overwrites generated files.

1. Check the latest accepted infrastructure and instructor records. Update the technology, stage, verification date and relationship status only where supported. Keep learner assessments separate.
2. Run the following from the gallery directory with existing Python and Node. Chrome exports through a temporary private profile.
   
   ```powershell
   python -B source/build.py
   node source/export.mjs
   ```
3. Validate all local links and XML, then review desktop and mobile screenshots, seven PDF pages and the Markdown index. Check actual diagram card widths for any new longer labels.
4. Stage a new, dated local copy and compute checksums. To restore, copy files to an empty staging directory and use the same commands to reproduce generated formats. Compare readable content, navigation and exported geometry. Review working material before sharing.

The status legend is shared across all views. Green marks deployment evidence, purple proposed workflows, yellow partial verification, red observed remediation gates, gray deferred work, and blue remains available for supported guided-training completion.
