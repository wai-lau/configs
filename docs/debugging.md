# Finding the cause of a slow or crashing machine

Read this before chasing lag, a hang, a crash or anything a restart "fixes".
Learned from a Windows PC that kept slowing down (2026-12-16).

## How to look

1. **Ask what is piling up.** If a restart fixes it and it creeps back, something grows with
   uptime. List what can grow (handles, threads, kernel memory by tag, open clients, queue
   lengths) and count it twice, some minutes apart, before anything else.
2. **Test a suspect before blaming it.** Pause it, measure, resume it, measure again. Do this
   before any reinstall, rollback or restart. Start with tests that take minutes and can be undone.
3. **Then measure the cost per run.** Run the suspect 20 to 60 times and divide the growth by
   the runs. That turns "seems related" into a number, and clears the innocent ones too.
4. **What makes it worse may not be the cause.** A heavy job can expose a pile-up that something
   tiny and frequent created. Look at what runs most often, not only at what uses the most.
5. **"Can't see inside it" is not an answer.** A closed driver still leaves counters, traces,
   crash dumps and, often, open source for a close relative.
6. **Suspect the tools that watch.** Monitoring polls all day, so a small leak per call adds up.
7. **Same symptom, maybe two faults.** Check for a crash before assuming the old problem is
   back, and read the crash dump: it usually names the module.

## Before calling it fixed

- Growth that goes back down when a program closes is use, not a leak. Watch it open and close.
- Measure again after the fix, under the same load, for longer than the problem took to show.
- Keep apart what was measured and what is inferred. A restart clears many things at once, so
  a good hour after one proves little.
- Write down each suspect ruled out, with its numbers, so nobody tests it again.
- Save watch scripts and logs somewhere a crash or reboot does not wipe.

## The case behind this

| | Measured |
|---|---|
| Cause | WSL's Linux `nvidia-smi` leaves about 26 objects in the Windows driver per run |
| Count | 1.4 million after 22 hours, from a few small programs polling the GPU |
| Effect | Windows kernel at 90 to 130% of a core, against about 15 to 25 after the fix |
| Fix | Call `/mnt/c/Windows/System32/nvidia-smi.exe` (0 to 2 objects per run), then restart |
| Wrongly blamed | The driver version, video encoding, two background jobs |
| Not proven | That the objects caused the lag: the restart cleared other things too |

The blue screens in the same days were a separate fault: the crash dumps named the Wi-Fi driver.
