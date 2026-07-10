import 'package:flutter/material.dart';

void main() {
  runApp(const CivicIntelligenceApp());
}

class CivicIntelligenceApp extends StatelessWidget {
  const CivicIntelligenceApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Civic Intelligence Platform',
      debugShowCheckedModeBanner: false,
      home: const Scaffold(
        body: Center(
          child: Text('Civic Intelligence Platform'),
        ),
      ),
    );
  }
}
