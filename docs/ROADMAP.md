# FINESSA roadmap

**First deliverable: a local demo that can be cloned, started, and tested.** Keep Justice Gateway usable while building the FINESSA tutor as a distinct component. [The shared product specification](FINESSA_COLLABORATION.md) records longer-term ideas; it is not the release checklist.

| Order | Deliverable | Done when |
| --- | --- | --- |
| 1 | Reproducible Justice Gateway baseline | A fresh clone starts with sample data; health, the text assistant, and the case-workspace access check pass. GitHub Actions also builds the image and checks the running container. |
| 2 | One interactive FINESSA tutor demo | In a mobile browser, the owner-approved avatar listens and speaks, has visible listening/speaking states and synchronized mouth movement, and completes one guided business or non-wagering gaming tutorial. Use the approved likeness and voice only; do not substitute a generic character. Keep keyboard and text controls. |
| 3 | Full-body tutor and reusable SDK | The approved avatar can gesture in a full-body demo. A second reference app embeds the same tutor using a small SDK, with host-app permissions enforced by the server. |
| Separate Justice Gateway track | Legal research that still works without data service | Start with a federal and one state pack. In airplane mode, retrieve a cited primary-source record showing jurisdiction, source and version date, and verification status. Run the same checks for each state before marking it covered. No nationwide offline claim until every state pack passes. |

## Work that is not shipped

The [avatar identity draft](https://github.com/smithfinessa/finessa/pull/4), [identity verification draft](https://github.com/smithfinessa/finessa/pull/5), and [hybrid conversation draft](https://github.com/smithfinessa/finessa/pull/6) are review inputs. The [earlier local avatar experiment](https://github.com/smithfinessa/finessa/blob/0b6042bb07b3d4b3a3e14b969a871e8f3e95d071/services/avatar_stack.py) remains in Git history; it was not connected to the Flask application and should not be used as an identity check. [Issue #8](https://github.com/smithfinessa/finessa/issues/8) tracks collaboration; access and ownership still need confirmation.

Commercial pricing, app manufacturing, and additional product divisions stay in the design specification until the demos pass. Before accepting real case files or launching publicly, require the [public launch gates](legal/PUBLIC_LAUNCH_GATES.md) and validated authentication, data handling, and deployment controls.
