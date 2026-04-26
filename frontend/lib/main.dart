import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import 'firebase_options.dart';
import 'screens/dashboard_screen.dart';
import 'screens/incident_detail_screen.dart';
import 'screens/login_screen.dart';
import 'theme.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
  runApp(const IncidentLensApp());
}

class IncidentLensApp extends StatelessWidget {
  const IncidentLensApp({super.key});

  @override
  Widget build(BuildContext context) {
    final router = GoRouter(
      initialLocation: '/',
      routes: [
        GoRoute(path: '/', builder: (_, __) => const DashboardScreen()),
        GoRoute(path: '/login', builder: (_, __) => const LoginScreen()),
        GoRoute(
          path: '/incident/:id',
          builder: (_, state) =>
              IncidentDetailScreen(incidentId: state.pathParameters['id']!),
        ),
      ],
    );

    return MaterialApp.router(
      title: 'IncidentLens',
      theme: buildTheme(),
      debugShowCheckedModeBanner: false,
      routerConfig: router,
    );
  }
}
