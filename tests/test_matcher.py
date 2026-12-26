"""Unit tests for Minecraft process detection logic."""

from __future__ import annotations

import importlib.machinery
import importlib.util
import pathlib
import sys
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parent.parent / "minecraft-touchpad-guard"
loader = importlib.machinery.SourceFileLoader("minecraft_touchpad_guard", str(SCRIPT))
spec = importlib.util.spec_from_loader("minecraft_touchpad_guard", loader)
assert spec is not None
mod = importlib.util.module_from_spec(spec)
sys.modules["minecraft_touchpad_guard"] = mod
loader.exec_module(mod)


class MatcherTest(unittest.TestCase):
    def test_parse_flags(self) -> None:
        flags = mod.parse_flags(["--assetsDir", "/tmp/a", "--version=1.21", "--flagOnly", "--gameDir", "/tmp/g"])
        self.assertEqual(flags["--assetsDir"], "/tmp/a")
        self.assertEqual(flags["--version"], "1.21")
        self.assertEqual(flags["--flagOnly"], "")
        self.assertEqual(flags["--gameDir"], "/tmp/g")

    def test_matches_vanilla_and_launchers(self) -> None:
        self.assertEqual(
            mod.match_minecraft_process("java", "java", ["java", "-Xmx4G", "net.minecraft.client.main.Main"]),
            "net.minecraft.client.main.Main",
        )
        self.assertEqual(
            mod.match_minecraft_process("java", "java", ["java", "net.fabricmc.loader.impl.launch.knot.KnotClient"]),
            "net.fabricmc.loader.impl.launch.knot.KnotClient",
        )
        self.assertEqual(
            mod.match_minecraft_process("java", "java", ["java", "org.prismlauncher.EntryPoint"]),
            "org.prismlauncher.EntryPoint",
        )
        self.assertEqual(
            mod.match_minecraft_process("mcpelauncher-client", "mcpelauncher-cl", ["mcpelauncher-client"]),
            "mcpelauncher-client",
        )

    def test_matches_generic_client_flags(self) -> None:
        argv = ["java", "-cp", "foo.jar", "custom.Main", "--assetsDir", "/a", "--gameDir", "/g", "--version", "1.21"]
        self.assertEqual(mod.match_minecraft_process("java", "java", argv), "mc-client-flags")

    def test_excludes_dedicated_servers_and_unrelated_java(self) -> None:
        self.assertIsNone(
            mod.match_minecraft_process("java", "java", ["java", "-jar", "server.jar", "nogui"])
        )
        self.assertIsNone(
            mod.match_minecraft_process("java", "java", ["java", "net.minecraft.server.Main"])
        )
        self.assertIsNone(
            mod.match_minecraft_process("java", "java", ["java", "net.fabricmc.loader.impl.launch.knot.KnotServer"])
        )
        self.assertIsNone(
            mod.match_minecraft_process("java", "java", ["java", "--launchTarget", "forgeserver"])
        )
        self.assertIsNone(
            mod.match_minecraft_process("java", "java", ["java", "org.apache.spark.deploy.SparkSubmit"])
        )
        self.assertIsNone(
            mod.match_minecraft_process("python3", "python3", ["python3", "app.py"])
        )

    def test_normalize_deleted_exe(self) -> None:
        self.assertEqual(mod.normalize_exe_name("/usr/lib/jvm/java (deleted)"), "java")


if __name__ == "__main__":
    unittest.main()
