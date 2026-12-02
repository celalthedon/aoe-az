# Assessment data handling

Keep real student responses, identifiable records, private teacher annotations, and raw exam scans outside version control. Use storage approved by the university for real assessment records and limit access to authorized people. Supply credentials through the local environment or an approved secret store.

For authorized local work inside the checkout, put private assessment files under the ignored directory `data/private/`. Create it locally only when needed. Review staged files before committing to catch private material stored elsewhere.

Track schema definitions, documentation, and fully synthetic examples that contain no real assessment records or credentials. Use synthetic fixtures when adding tests for scoring and review.
