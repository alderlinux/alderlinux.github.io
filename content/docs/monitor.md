---
title: Monitor
summary: See what’s keeping a computer busy, then look inside a grove to find the processes doing the work.
---

The computer is busy. Is it the browser or the build? In this example, **rust** is using half the machine’s processor time. That’s all six cores’ worth of time the grove can use, but it doesn’t mean the build is tied to six particular cores.

{{gallery monitor-build-light monitor-build-dark}}

These are [running GTK windows]({{repo}}/blob/784ced6ff1d901d03924437a8763c9ee505c5e93/docs/evidence/apps/monitor/README.md) with sample data. In a separate test on a development machine, Monitor read processor, memory, network and storage figures once a second. The named groves and their limits are simulated. [Testing with live groves]({{issues}}/438) is still ahead.

## Look inside the build

Open **Apps & groves** and expand **rust**. Eight copies of the compiler share one row. Together they’re using nearly half the machine’s processor time. You can search by name or sort by memory to see what’s taking up space.

{{gallery monitor-apps-light monitor-apps-dark}}

The network figures beside individual apps are examples, not live measurements. In this build, stopping a sample grove changes only the simulation.

## Where the minute went

The build starts and the chart climbs. At the right edge, the machine is **58% busy**. The rust grove accounts for 50 percentage points, other apps for six and the system for two.

{{gallery monitor-cpu-light monitor-cpu-dark}}

In this [Processor example]({{repo}}/blob/3a62e3c2ff058f81ba1208b4d05b4c0535363a2e/docs/evidence/apps/monitor/README.md#processor--358), the grove can run only on the first six cores. That’s why they have badges. A limit on processor time alone doesn’t earn a badge. If Monitor can’t reliably split the work between groups, it shows the total instead.

These are development builds with sample data, not screenshots of the [installed desktop](/download/).

## The design

Compare the three running pages with their mockups below. The other resource pages, longer histories and the Force quit dialog are designs, not features of this build.

{{gallery 14-monitor-overview 14c-monitor-apps 14d-monitor-processor 14b-monitor-overview-dark 14e-monitor-end-dark 14f-monitor-memory 14g-monitor-graphics-dark 14h-monitor-storage 14i-monitor-network 14j-monitor-power-dark 14k-monitor-startup 14l-monitor-search 14m-monitor-all-processes 14n-monitor-processor-hour 14o-monitor-memory-day-dark 14p-monitor-loading 14q-monitor-groves-down 14r-monitor-no-results-dark}}
