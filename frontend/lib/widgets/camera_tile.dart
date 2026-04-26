import 'package:flutter/material.dart';

import '../models/camera.dart';
import '../models/incident.dart';
import '../theme.dart';

class CameraTile extends StatelessWidget {
  final Camera camera;
  final Incident? activeIncident;

  const CameraTile({super.key, required this.camera, this.activeIncident});

  @override
  Widget build(BuildContext context) {
    final hasAlert = activeIncident != null;
    final alertColor = hasAlert
        ? SeverityColors.of(activeIncident!.severity)
        : Colors.transparent;

    return Card(
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(12),
        side: BorderSide(
          color: hasAlert ? alertColor : Colors.white.withOpacity(0.06),
          width: hasAlert ? 2 : 1,
        ),
      ),
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            AspectRatio(
              aspectRatio: 16 / 9,
              child: Container(
                decoration: BoxDecoration(
                  color: Colors.black,
                  borderRadius: BorderRadius.circular(8),
                ),
                alignment: Alignment.center,
                child: hasAlert
                    ? Icon(Icons.warning_amber_rounded,
                        color: alertColor, size: 40)
                    : Icon(Icons.videocam,
                        color: Colors.white.withOpacity(0.35), size: 32),
              ),
            ),
            const SizedBox(height: 10),
            Text(
              camera.label,
              style: const TextStyle(fontWeight: FontWeight.w600),
              maxLines: 1,
              overflow: TextOverflow.ellipsis,
            ),
            const SizedBox(height: 2),
            Text(
              camera.location,
              style: TextStyle(
                fontSize: 12,
                color: Colors.white.withOpacity(0.55),
              ),
            ),
            if (hasAlert) ...[
              const SizedBox(height: 8),
              Text(
                activeIncident!.incidentType.toUpperCase(),
                style: TextStyle(
                  color: alertColor,
                  fontWeight: FontWeight.w700,
                  fontSize: 12,
                  letterSpacing: 1.0,
                ),
              ),
            ],
          ],
        ),
      ),
    );
  }
}
