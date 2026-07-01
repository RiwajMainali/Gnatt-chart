import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Task data: (label, start_week, duration_weeks, phase)
tasks = [
    ("ID.AM-01 Hardware Inventory", 0, 3, 1),
    ("ID.AM-02 Software/Service Inventory", 0, 3, 1),
    ("ID.AM-04 Supplier Inventory", 1, 2, 1),
    ("ID.AM-05 Asset Prioritization", 1, 2, 1),
    ("PR.AA-01 Identity/Credential Mgmt", 1, 2, 1),
    ("Phase 1 Integration Test", 3, 0.5, 6),

    ("PR.AA-02 Identity Proofing", 3.5, 3, 2),
    ("PR.AA-03 Authentication", 3.5, 3, 2),
    ("PR.DS-01 Data-at-Rest Encryption", 3.5, 2, 2),
    ("PR.DS-02 Data-in-Transit Encryption", 3.5, 2, 2),
    ("PR.DS-10 Data-in-Use Protection", 4.5, 2, 2),
    ("PR.IR-01 Network Access Controls", 4.5, 2, 2),
    ("Phase 2 Integration Test", 6.5, 0.5, 6),

    ("PR.DS-11 Backups", 7, 2, 3),
    ("PR.IR-02 Environmental Resilience", 7, 2, 3),
    ("PR.IR-03 Resilience Mechanisms", 7, 2, 3),
    ("PR.IR-04 Capacity/Availability", 8, 1, 3),
    ("Phase 3 Integration Test", 9, 0.5, 6),

    ("ID.RA-01 Vulnerability ID", 9.5, 2, 4),
    ("ID.RA-02 Threat Intelligence", 9.5, 2, 4),
    ("DE.CM-01 Continuous Monitoring", 9.5, 2, 4),
    ("RS.CO-02 Incident Notification", 10.5, 1, 4),
    ("Phase 4 Integration Test", 11.5, 0.5, 6),

    ("Final Testing & Handoff", 12, 1.5, 5),
]

phase_colors = {
    1: "#4C72B0",
    2: "#55A868",
    3: "#C44E52",
    4: "#8172B2",
    5: "#CCB974",
    6: "#E8A33D",
}
phase_labels = {
    1: "Phase 1: Asset & Identity",
    2: "Phase 2: Access & Data Protection",
    3: "Phase 3: Resilience & Recovery",
    4: "Phase 4: Threat Intel, Detect & Respond",
    5: "Phase 5: Final Testing & Handoff",
    6: "Integration Test Checkpoints",
}

fig, ax = plt.subplots(figsize=(12, 8))

for i, (label, start, dur, phase) in enumerate(reversed(tasks)):
    ax.barh(i, dur, left=start, height=0.6, color=phase_colors[phase], edgecolor="black")
    ax.text(start + dur + 0.1, i, label, va="center", ha="left", fontsize=8)

ax.set_yticks([])
ax.set_xlabel("Week")
ax.set_xlim(0, 24)
ax.set_xticks(range(0, 15))
ax.set_title("Security Architecture Implementation Timeline", fontsize=13, fontweight="bold")
ax.grid(axis="x", linestyle="--", alpha=0.4)

handles = [mpatches.Patch(color=c, label=phase_labels[p]) for p, c in phase_colors.items()]
ax.legend(handles=handles, loc="lower right", fontsize=8, framealpha=0.9)

plt.tight_layout()
plt.savefig("./gantt_chart.png", dpi=200, bbox_inches="tight")
print("saved")