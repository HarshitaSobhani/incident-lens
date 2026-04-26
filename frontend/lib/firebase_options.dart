// GENERATED: replace this file by running:
//   dart pub global activate flutterfire_cli
//   flutterfire configure --project=incident-lens
//
// This placeholder lets the project compile; fill in values or let the CLI
// overwrite the file.

import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart';

class DefaultFirebaseOptions {
  static FirebaseOptions get currentPlatform {
    if (kIsWeb) {
      return const FirebaseOptions(
        apiKey: 'REPLACE_ME',
        appId: 'REPLACE_ME',
        messagingSenderId: 'REPLACE_ME',
        projectId: 'incident-lens',
        authDomain: 'incident-lens.firebaseapp.com',
        storageBucket: 'incident-lens.appspot.com',
      );
    }
    throw UnsupportedError(
      'Only web is configured. Run `flutterfire configure` to add platforms.',
    );
  }
}
