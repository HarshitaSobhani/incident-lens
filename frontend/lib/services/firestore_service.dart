import 'package:cloud_firestore/cloud_firestore.dart';

import '../models/camera.dart';
import '../models/incident.dart';

class FirestoreService {
  final _db = FirebaseFirestore.instance;

  Stream<List<Incident>> streamActiveIncidents({int limit = 50}) {
    return _db
        .collection('incidents')
        .orderBy('created_at', descending: true)
        .limit(limit)
        .snapshots()
        .map((snap) => snap.docs.map(Incident.fromDoc).toList());
  }

  Stream<Incident> streamIncident(String id) {
    return _db
        .collection('incidents')
        .doc(id)
        .snapshots()
        .map(Incident.fromDoc);
  }

  Stream<List<Camera>> streamCameras() {
    return _db.collection('cameras').snapshots().map(
          (snap) => snap.docs.map(Camera.fromDoc).toList(),
        );
  }

  Future<void> acknowledge(String incidentId, String actor) async {
    await _db.collection('incidents').doc(incidentId).update({
      'status': 'acknowledged',
      'acknowledged_by': actor,
      'acknowledged_at': FieldValue.serverTimestamp(),
    });
  }

  Future<void> resolve(String incidentId) async {
    await _db
        .collection('incidents')
        .doc(incidentId)
        .update({'status': 'resolved'});
  }
}
