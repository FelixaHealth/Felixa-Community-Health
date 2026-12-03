# Phantom and the master

The master is Hermit's owner dashboard. For Phantom it handles onboarding, payments and delivery of access, and nothing else.

**Phantom never sends results to the master.** No messages, names, scores, flags, charts or counts from an analysis leave the Phantom server except to Claude for reading (with the person's tick). The master holds who the customer is, what they bought and whether it is paid, nothing about what they analysed.

Status: the master side (customer onboarding, payments, delivery) does not exist yet in the Hermit repository: its master only handles contributors and invites today. Until it is built, Phantom runs on its own with the one shared password.
