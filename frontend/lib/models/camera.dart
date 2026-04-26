import 'package:cloud_firestore/cloud_firestore.dart';

class Camera {
  final String id;
  final String label;
  final String location;
  final String? zone;
  final bool isActive;

  Camera({
    required this.id,
    required this.label,
    required this.location,
    this.zone,
    required this.isActive,
  });

  factory Camera.fromDoc(DocumentSnapshot doc) {
    final data = doc.data() as Map<String, dynamic>;
    return Camera(
      id: doc.id,
      label: data['label'] ?? 'Unnamed',
      location: data['location'] ?? '',
      zone: data['zone'],
      isActive: data['is_active'] ?? true,
    );
  }
}
