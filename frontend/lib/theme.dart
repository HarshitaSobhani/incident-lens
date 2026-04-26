import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';

/// Dark control-room theme. High contrast for quick incident scanning.
ThemeData buildTheme() {
  const base = ColorScheme.dark(
    primary: Color(0xFF4F9CF9),
    onPrimary: Colors.white,
    secondary: Color(0xFFFFB020),
    surface: Color(0xFF0F141B),
    onSurface: Color(0xFFE8ECF1),
    error: Color(0xFFE5484D),
  );

  return ThemeData(
    useMaterial3: true,
    colorScheme: base,
    scaffoldBackgroundColor: const Color(0xFF0B0F14),
    textTheme: GoogleFonts.interTextTheme(ThemeData.dark().textTheme),
    cardTheme: CardTheme(
      color: const Color(0xFF141A22),
      elevation: 0,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(12),
        side: BorderSide(color: Colors.white.withOpacity(0.06)),
      ),
    ),
    appBarTheme: const AppBarTheme(
      backgroundColor: Color(0xFF0B0F14),
      elevation: 0,
      centerTitle: false,
    ),
    dividerColor: Colors.white.withOpacity(0.06),
  );
}

/// Severity color tokens for incident UI.
class SeverityColors {
  static const critical = Color(0xFFE5484D);
  static const high = Color(0xFFFF9F1C);
  static const medium = Color(0xFFFFD166);
  static const low = Color(0xFF4F9CF9);

  static Color of(String severity) {
    switch (severity) {
      case 'critical':
        return critical;
      case 'high':
        return high;
      case 'medium':
        return medium;
      default:
        return low;
    }
  }
}
