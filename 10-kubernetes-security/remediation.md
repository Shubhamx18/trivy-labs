# Remediation checklist

| Risk | Change | Reason |
|---|---|---|
| Privileged container | Disable privileged mode | Reduce access to host resources |
| Root execution | Use UID 10001 and runAsNonRoot | Reduce process privileges |
| Privilege escalation | Disable escalation | Prevent gaining extra privileges |
| Linux capabilities | Drop ALL | Minimize kernel privileges |
| Writable root filesystem | Enable readOnlyRootFilesystem | Limit filesystem modifications |
| Unrestricted resources | Set requests and limits | Improve scheduling and resource isolation |
| Default API credentials | Disable token automount | Avoid unnecessary API access |
| Unrestricted syscalls | RuntimeDefault seccomp | Apply runtime syscall restrictions |

Review remaining findings rather than suppressing them. Image tags are not immutable; production deployments should use verified digests. A configuration scan does not prove runtime security or absence of image CVEs.
