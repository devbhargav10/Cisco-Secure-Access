# Operating Model for the Learning Repository

## Change workflow
1. Identify whether the change belongs in a phase module, cross-cutting reference, architecture example or course aid.
2. Keep phase content in `phases/`; do not duplicate full lessons in root documentation.
3. Update navigation links when adding or renaming a top-level reference.
4. Add diagrams as Mermaid source so they remain editable.
5. Verify all relative links and folder paths.
6. Label assumptions and separate learning from lab/tenant evidence.
7. Review for secrets, customer data and unsupported product claims before committing.

## Content review checklist
- Is the statement supported by a source or clearly labelled as a design recommendation?
- Is the exact traffic or data path explained?
- Are identity, device, destination, policy and evidence considered?
- Are failure modes and troubleshooting steps included?
- Are product UI names and limits current?
- Are diagrams consistent with the written flow?
- Does the document avoid implying a production deployment that has not happened?
