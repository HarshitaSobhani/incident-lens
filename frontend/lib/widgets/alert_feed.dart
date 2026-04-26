import 'package:flutter/material.dart';

import '../models/incident.dart';
import '../services/firestore_service.dart';
import 'incident_card.dart';

class AlertFeed extends StatelessWidget {
  final FirestoreService service;
  const AlertFeed({super.key, required this.service});

  @override
  Widget build(BuildContext context) {
    return Container(
      decoration: BoxDecoration(
        color: const Color(0xFF0F141B),
        border: Border(left: BorderSide(color: Colors.white.withOpacity(0.06))),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(16, 20, 16, 12),
            child: Row(
              children: [
                const Icon(Icons.notifications_active, size: 18),
                const SizedBox(width: 8),
                const Text(
                  'Live Alerts',
                  style:
                      TextStyle(fontWeight: FontWeight.w700, fontSize: 15),
                ),
                const Spacer(),
                StreamBuilder<List<Incident>>(
                  stream: service.streamActiveIncidents(),
                  builder: (_, snap) {
                    final active =
                        snap.data?.where((i) => i.isActive).length ?? 0;
                    return Text(
                      '$active active',
                      style: TextStyle(
                        color: Colors.white.withOpacity(0.55),
                        fontSize: 12,
                      ),
                    );
                  },
                ),
              ],
            ),
          ),
          const Divider(height: 1),
          Expanded(
            child: StreamBuilder<List<Incident>>(
              stream: service.streamActiveIncidents(),
              builder: (context, snap) {
                if (!snap.hasData) {
                  return const Center(child: CircularProgressIndicator());
                }
                final incidents = snap.data!;
                if (incidents.isEmpty) {
                  return Center(
                    child: Text(
                      'No incidents detected.\nAll feeds clear.',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        color: Colors.white.withOpacity(0.45),
                      ),
                    ),
                  );
                }
                return ListView.builder(
                  padding: const EdgeInsets.all(12),
                  itemCount: incidents.length,
                  itemBuilder: (_, i) => IncidentCard(incident: incidents[i]),
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}
