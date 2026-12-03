# Testing checklist

- [ ] Create a valid student (201)
- [ ] Reject an invalid email (422)
- [ ] Reject a phone number that is not exactly 10 digits (422)
- [ ] Reject a year outside 1–4 (422)
- [ ] Reject a duplicate email (409 or documented equivalent)
- [ ] List all students (200)
- [ ] Retrieve an existing student (200)
- [ ] Return 404 for a missing student
- [ ] Update an existing student (200)
- [ ] Delete an existing student (204)
- [ ] Verify statistics (200)
