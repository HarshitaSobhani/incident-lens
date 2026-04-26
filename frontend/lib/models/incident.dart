import 'package:cloud_firestore/cloud_firestore.dart';

class Incident {
  final String id;
  final String cameraId;
  final String cameraLabel;
  final String incidentType;
  final String severity;
  final double confidence;
  final String description;
  final String recommendedAction;
  final String status;
  final String? responderBrief;
  final DateTime? createdAt;

  Incident({
    required this.id,
    required this.cameraId,
    required this.cameraLabel,
    required this.incidentType,
    required this.severity,
    required this.confidence,
    required this.description,
    required this.recommendedAction,
    required this.status,
    this.responderBrief,
    this.createdAt,
  });

  factory Incident.fromDoc(DocumentSnapshot doc) {
    final data = doc.data() as Map<String, dynamic>;
    final ts = data['created_at'];
    return Incident(
      id: doc.id,
      cameraId: data['camera_id'] ?? '',
      cameraLabel: data['camera_label'] ?? 'Unknown',
      incidentType: data['incident_type'] ?? 'none',
      severity: data['severity'] ?? 'low',
      confidence: (data['confidence'] ?? 0).toDouble(),
      description: data['description'] ?? '',
      recommendedAction: data['recommended_action'] ?? '',
      status: data['status'] ?? 'new',
      responderBrief: data['responder_brief'],
      createdAt: ts is Timestamp ? ts.toDate() : null,
    );
  }

  bool get isActive => status == 'new' || status == 'acknowledged';
}
