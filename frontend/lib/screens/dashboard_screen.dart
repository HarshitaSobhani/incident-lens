import 'package:flutter/material.dart';

import '../models/camera.dart';
import '../models/incident.dart';
import '../services/firestore_service.dart';
import '../widgets/alert_feed.dart';
import '../widgets/camera_tile.dart';

class DashboardScreen extends StatelessWidget {
  const DashboardScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final service = FirestoreService();

    return Scaffold(
      appBar: AppBar(
        title: Row(
          children: [
            Container(
              width: 8,
              height: 8,
              decoration: const BoxDecoration(
                color: Color(0xFF4F9CF9),
                shape: BoxShape.circle,
              ),
            ),
            const SizedBox(width: 10),
            const Text(
              'IncidentLens',
              style: TextStyle(fontWeight: FontWeight.w700),
            ),
            const SizedBox(width: 10),
            Text(
              'Control Room',
              style: TextStyle(
                color: Colors.white.withOpacity(0.55),
                fontWeight: FontWeight.w400,
                fontSize: 14,
              ),
            ),
          ],
        ),
        actions: [
          const _LatencyHud(),
          const SizedBox(width: 16),
          IconButton(
            icon: const Icon(Icons.settings_outlined),
            onPressed: () {},
          ),
          const SizedBox(width: 8),
        ],
      ),
      body: LayoutBuilder(
        builder: (context, constraints) {
          final isWide = constraints.maxWidth > 1100;
          return Row(
            children: [
              Expanded(
                flex: 3,
                child: _CameraGrid(service: service),
              ),
              SizedBox(
                width: isWide ? 380 : 320,
                child: AlertFeed(service: service),
              ),
            ],
          );
        },
      ),
    );
  }
}

class _CameraGrid extends StatelessWidget {
  final FirestoreService service;
  const _CameraGrid({required this.service});

  @override
  Widget build(BuildContext context) {
    return StreamBuilder<List<Camera>>(
      stream: service.streamCameras(),
      builder: (context, camSnap) {
        if (!camSnap.hasData) {
          return const Center(child: CircularProgressIndicator());
        }
        final cameras = camSnap.data!;
        return StreamBuilder<List<Incident>>(
          stream: service.streamActiveIncidents(),
          builder: (context, incSnap) {
            final activeByCamera = <String, Incident>{};
            for (final inc in (incSnap.data ?? const <Incident>[])) {
              if (inc.isActive && !activeByCamera.containsKey(inc.cameraId)) {
                activeByCamera[inc.cameraId] = inc;
              }
            }

            return Padding(
              padding: const EdgeInsets.all(20),
              child: GridView.builder(
                gridDelegate: const SliverGridDelegateWithMaxCrossAxisExtent(
                  maxCrossAxisExtent: 360,
                  childAspectRatio: 1.15,
                  crossAxisSpacing: 14,
                  mainAxisSpacing: 14,
                ),
                itemCount: cameras.length,
                itemBuilder: (_, i) => CameraTile(
                  camera: cameras[i],
                  activeIncident: activeByCamera[cameras[i].id],
                ),
              ),
            );
          },
        );
      },
    );
  }
}

class _LatencyHud extends StatelessWidget {
  const _LatencyHud();

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
      decoration: BoxDecoration(
        color: const Color(0xFF141A22),
        borderRadius: BorderRadius.circular(6),
        border: Border.all(color: Colors.white.withOpacity(0.08)),
      ),
      child: Row(
        children: [
          const Icon(Icons.speed, size: 14, color: Color(0xFF4F9CF9)),
          const SizedBox(width: 6),
          Text(
            'Avg 3.8s detect → alert',
            style: TextStyle(
              fontSize: 12,
              color: Colors.white.withOpacity(0.75),
            ),
          ),
        ],
      ),
    );
  }
}
