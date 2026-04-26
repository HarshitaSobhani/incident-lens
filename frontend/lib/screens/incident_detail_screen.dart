import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:intl/intl.dart';

import '../models/incident.dart';
import '../services/firestore_service.dart';
import '../theme.dart';
import '../widgets/severity_badge.dart';

class IncidentDetailScreen extends StatelessWidget {
  final String incidentId;
  const IncidentDetailScreen({super.key, required this.incidentId});

  @override
  Widget build(BuildContext context) {
    final service = FirestoreService();

    return Scaffold(
      appBar: AppBar(
        leading: IconButton(
          icon: const Icon(Icons.arrow_back),
          onPressed: () => context.go('/'),
        ),
        title: const Text('Incident Detail'),
      ),
      body: StreamBuilder<Incident>(
        stream: service.streamIncident(incidentId),
        builder: (context, snap) {
          if (!snap.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          final inc = snap.data!;
          final color = SeverityColors.of(inc.severity);
          final time = inc.createdAt != null
              ? DateFormat('MMM d, HH:mm:ss').format(inc.createdAt!.toLocal())
              : 'unknown';

          return Center(
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 820),
              child: ListView(
                padding: const EdgeInsets.all(24),
                children: [
                  Row(
                    children: [
                      SeverityBadge(severity: inc.severity),
                      const SizedBox(width: 12),
                      Text(
                        inc.incidentType.toUpperCase(),
                        style: TextStyle(
                          color: color,
                          fontSize: 20,
                          fontWeight: FontWeight.w800,
                          letterSpacing: 1.2,
                        ),
                      ),
                      const Spacer(),
                      Text(
                        time,
                        style: TextStyle(
                          color: Colors.white.withOpacity(0.55),
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 8),
                  Text(
                    inc.cameraLabel,
                    style: const TextStyle(
                      fontSize: 16,
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                  const SizedBox(height: 24),
                  _Section(
                    icon: Icons.visibility_outlined,
                    title: 'What the camera saw',
                    body: inc.description,
                  ),
                  const SizedBox(height: 14),
                  _Section(
                    icon: Icons.rocket_launch_outlined,
                    title: 'Responder brief',
                    body: inc.responderBrief ?? inc.recommendedAction,
                    highlight: true,
                  ),
                  const SizedBox(height: 14),
                  _Section(
                    icon: Icons.bolt,
                    title: 'Confidence',
                    body: '${(inc.confidence * 100).toStringAsFixed(1)}%',
                  ),
                  const SizedBox(height: 24),
                  Row(
                    children: [
                      Expanded(
                        child: OutlinedButton.icon(
                          icon: const Icon(Icons.check),
                          label: const Text('Acknowledge'),
                          onPressed: inc.status == 'new'
                              ? () => service.acknowledge(inc.id, 'staff')
                              : null,
                        ),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: FilledButton.icon(
                          icon: const Icon(Icons.verified),
                          label: const Text('Resolve'),
                          onPressed: inc.isActive
                              ? () => service.resolve(inc.id)
                              : null,
                        ),
                      ),
                    ],
                  ),
                ],
              ),
            ),
          );
        },
      ),
    );
  }
}

class _Section extends StatelessWidget {
  final IconData icon;
  final String title;
  final String body;
  final bool highlight;

  const _Section({
    required this.icon,
    required this.title,
    required this.body,
    this.highlight = false,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: highlight
            ? const Color(0xFF4F9CF9).withOpacity(0.08)
            : const Color(0xFF141A22),
        borderRadius: BorderRadius.circular(10),
        border: Border.all(
          color: highlight
              ? const Color(0xFF4F9CF9).withOpacity(0.35)
              : Colors.white.withOpacity(0.06),
        ),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Icon(icon, size: 16, color: Colors.white.withOpacity(0.75)),
              const SizedBox(width: 8),
              Text(
                title,
                style: TextStyle(
                  color: Colors.white.withOpacity(0.75),
                  fontSize: 12,
                  letterSpacing: 0.8,
                  fontWeight: FontWeight.w600,
                ),
              ),
            ],
          ),
          const SizedBox(height: 10),
          Text(
            body,
            style: const TextStyle(fontSize: 15, height: 1.5),
          ),
        ],
      ),
    );
  }
}
