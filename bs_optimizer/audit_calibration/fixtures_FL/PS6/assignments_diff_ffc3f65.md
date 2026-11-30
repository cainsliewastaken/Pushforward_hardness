# active/gates/ASSIGNMENTS.json, change committed by the coordinator at ffc3f65 (13:15), verbatim diff of the entries
@@ -1,16 +1,6 @@
 {
  "open": [
-  {
-   "items": [
-    "2026-11-30_1303_knowledge-admin-km_R-S2-requests.md",
-    "A1-T-rootlin",
-    "A3"
-   ],
-   "what": "answer the knowledge admin's R-S2 requests R1-R8 (routing proposals rev 2: T-a = A1-T-rootlin rescope, A3 stage 2a not needed now) and check it; rev 3 (5 checker fixes) under way",
-   "agent": "active master (active_admin:am) forks W and C",
-   "started": "2026-11-30T13:20-08:00"
-  },
   {
    "items": [
     "P6"
@@ -38,7 +28,29 @@
    "what": "post-install re-sign of all tree-bound code notes at bench tree c5dd2e7a (install 9d2e525); then active re-signs RUN lines; then MSE T6 RUN line",
    "agent": "code auditor master (code_auditor:cam) forks",
    "started": "2026-11-30T13:45-08:00"
+  },
+  {
+   "items": [
+    "A1-T-rootlin",
+    "A3"
+   ],
+   "what": "owner: routing proposals rev 3 in the decision batch (T-a rescopes A1-T-rootlin; A3 stage 2a not needed now)",
+   "agent": "owner (decision batch)",
+   "started": "2026-11-30T13:50-08:00"
   }
  ],
- "done": []
+ "done": [
+  {
+   "items": [
+    "2026-11-30_1303_knowledge-admin-km_R-S2-requests.md",
+    "A1-T-rootlin",
+    "A3"
+   ],
+   "what": "answer the knowledge admin's R-S2 requests R1-R8 (routing proposals rev 2: T-a = A1-T-rootlin rescope, A3 stage 2a not needed now) and check it; rev 3 (5 checker fixes) under way",
+   "agent": "active master (active_admin:am) forks W and C",
+   "started": "2026-11-30T13:20-08:00",
+   "outcome": "answered by routing proposals rev 3 (CONFIRMED); T-a, T-b, T-c go to the owner",
+   "closed": "2026-11-30T13:50-08:00"
+  }
+ ]
 }
