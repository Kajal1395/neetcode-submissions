class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        unique_emails = set()

        for email in emails:
            local, domain = email.split("@")

            # Remove everything after +
            local = local.split("+")[0]

            # Remove dots
            local = local.replace(".", "")

            # Reconstruct email
            unique_emails.add(local + "@" + domain)

        return len(unique_emails)
