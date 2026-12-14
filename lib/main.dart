import 'package:flutter/material.dart';
import 'core/app_state.dart';
import 'ui/screens/login_screen.dart';
import 'ui/screens/home_shell.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(const HEMApp());
}

class HEMApp extends StatefulWidget {
  const HEMApp({super.key});
  @override
  State<HEMApp> createState() => _HEMAppState();
}

class _HEMAppState extends State<HEMApp> {
  final AppState appState = AppState();

  @override
  void initState() {
    super.initState();
    appState.init();
  }

  @override
  Widget build(BuildContext context) {
    return AnimatedBuilder(
      animation: appState,
      builder: (context, _) {
        return MaterialApp(
          title: 'HEM',
          debugShowCheckedModeBanner: false,
          theme: ThemeData(
            colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF123A63)),
            useMaterial3: true,
          ),
          home: !appState.ready
              ? const Scaffold(body: Center(child: CircularProgressIndicator()))
              : appState.currentUser == null
                  ? LoginScreen(appState: appState)
                  : HomeShell(appState: appState),
        );
      },
    );
  }
}
