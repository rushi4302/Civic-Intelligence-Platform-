import 'package:flutter_test/flutter_test.dart';

import 'package:frontend/main.dart';

void main() {
  testWidgets('app shows platform title', (WidgetTester tester) async {
    await tester.pumpWidget(const CivicIntelligenceApp());

    expect(find.text('Civic Intelligence Platform'), findsOneWidget);
  });
}
