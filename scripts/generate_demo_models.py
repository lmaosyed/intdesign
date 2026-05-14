from __future__ import annotations

import json
import math
import struct
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "frontend" / "public" / "models"


def cube_geometry() -> tuple[bytes, bytes]:
    positions = [
        -0.5, -0.5, -0.5,
        0.5, -0.5, -0.5,
        0.5, 0.5, -0.5,
        -0.5, 0.5, -0.5,
        -0.5, -0.5, 0.5,
        0.5, -0.5, 0.5,
        0.5, 0.5, 0.5,
        -0.5, 0.5, 0.5,
    ]
    indices = [
        0, 1, 2, 0, 2, 3,
        4, 6, 5, 4, 7, 6,
        4, 5, 1, 4, 1, 0,
        7, 3, 2, 7, 2, 6,
        5, 6, 2, 5, 2, 1,
        4, 0, 3, 4, 3, 7,
    ]
    position_bytes = struct.pack("<" + "f" * len(positions), *positions)
    index_bytes = struct.pack("<" + "H" * len(indices), *indices)
    return position_bytes, index_bytes


def pad4(payload: bytes, fill: bytes) -> bytes:
    remainder = len(payload) % 4
    if remainder == 0:
        return payload
    return payload + fill * (4 - remainder)


def material(name: str, color: tuple[float, float, float, float]) -> dict:
    return {
        "name": name,
        "pbrMetallicRoughness": {
            "baseColorFactor": list(color),
            "metallicFactor": 0.0,
            "roughnessFactor": 1.0,
        },
        "extensions": {
            "KHR_materials_unlit": {}
        },
    }


def node(name: str, mesh: int, scale: tuple[float, float, float], translation: tuple[float, float, float]) -> dict:
    return {
        "name": name,
        "mesh": mesh,
        "scale": list(scale),
        "translation": list(translation),
    }


def build_glb(nodes: list[dict], materials: list[dict]) -> bytes:
    position_bytes, index_bytes = cube_geometry()
    position_bytes = pad4(position_bytes, b"\x00")
    index_offset = len(position_bytes)
    index_bytes = pad4(index_bytes, b"\x00")
    binary = position_bytes + index_bytes

    meshes = [
        {
            "primitives": [
                {
                    "attributes": {"POSITION": 0},
                    "indices": 1,
                    "material": material_index,
                }
            ]
        }
        for material_index in range(len(materials))
    ]

    gltf = {
        "asset": {"version": "2.0", "generator": "RoomViz beta model generator"},
        "extensionsUsed": ["KHR_materials_unlit"],
        "scene": 0,
        "scenes": [{"nodes": list(range(len(nodes)))}],
        "nodes": nodes,
        "meshes": meshes,
        "materials": materials,
        "buffers": [{"byteLength": len(binary)}],
        "bufferViews": [
            {"buffer": 0, "byteOffset": 0, "byteLength": len(position_bytes), "target": 34962},
            {"buffer": 0, "byteOffset": index_offset, "byteLength": len(index_bytes), "target": 34963},
        ],
        "accessors": [
            {
                "bufferView": 0,
                "componentType": 5126,
                "count": 8,
                "type": "VEC3",
                "min": [-0.5, -0.5, -0.5],
                "max": [0.5, 0.5, 0.5],
            },
            {
                "bufferView": 1,
                "componentType": 5123,
                "count": 36,
                "type": "SCALAR",
                "min": [0],
                "max": [7],
            },
        ],
    }

    json_bytes = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
    json_bytes = pad4(json_bytes, b" ")
    binary = pad4(binary, b"\x00")

    total_length = 12 + 8 + len(json_bytes) + 8 + len(binary)
    return b"".join(
        [
            struct.pack("<4sII", b"glTF", 2, total_length),
            struct.pack("<I4s", len(json_bytes), b"JSON"),
            json_bytes,
            struct.pack("<I4s", len(binary), b"BIN\x00"),
            binary,
        ]
    )


def write_model(name: str, nodes: list[dict], materials: list[dict]) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    payload = build_glb(nodes, materials)
    (OUTPUT_DIR / f"{name}.glb").write_bytes(payload)


def main() -> None:
    upholstery = material("upholstery", (0.78, 0.62, 0.40, 1.0))
    wood = material("wood", (0.45, 0.30, 0.20, 1.0))
    dark = material("dark", (0.14, 0.12, 0.11, 1.0))
    linen = material("linen", (0.90, 0.86, 0.80, 1.0))

    write_model(
        "sofa",
        [
            node("seat", 0, (1.90, 0.42, 0.90), (0.0, 0.34, 0.0)),
            node("back", 1, (1.90, 0.68, 0.22), (0.0, 0.90, -0.34)),
            node("left_arm", 1, (0.20, 0.54, 0.90), (-0.85, 0.56, 0.0)),
            node("right_arm", 1, (0.20, 0.54, 0.90), (0.85, 0.56, 0.0)),
            node("leg_fl", 2, (0.08, 0.30, 0.08), (-0.80, 0.02, 0.36)),
            node("leg_fr", 2, (0.08, 0.30, 0.08), (0.80, 0.02, 0.36)),
            node("leg_bl", 2, (0.08, 0.30, 0.08), (-0.80, 0.02, -0.36)),
            node("leg_br", 2, (0.08, 0.30, 0.08), (0.80, 0.02, -0.36)),
        ],
        [upholstery, linen, dark],
    )

    write_model(
        "bed",
        [
            node("frame", 1, (2.04, 0.28, 1.62), (0.0, 0.16, 0.0)),
            node("mattress", 3, (1.92, 0.24, 1.48), (0.0, 0.42, 0.0)),
            node("headboard", 0, (1.94, 0.86, 0.12), (0.0, 0.86, -0.74)),
            node("pillow_left", 3, (0.52, 0.12, 0.24), (-0.42, 0.60, -0.42)),
            node("pillow_right", 3, (0.52, 0.12, 0.24), (0.42, 0.60, -0.42)),
            node("leg_fl", 2, (0.08, 0.20, 0.08), (-0.92, 0.02, 0.70)),
            node("leg_fr", 2, (0.08, 0.20, 0.08), (0.92, 0.02, 0.70)),
        ],
        [upholstery, wood, dark, linen],
    )

    write_model(
        "dining_table",
        [
            node("top", 0, (1.48, 0.08, 0.90), (0.0, 0.82, 0.0)),
            node("leg_fl", 1, (0.09, 0.82, 0.09), (-0.64, 0.36, 0.34)),
            node("leg_fr", 1, (0.09, 0.82, 0.09), (0.64, 0.36, 0.34)),
            node("leg_bl", 1, (0.09, 0.82, 0.09), (-0.64, 0.36, -0.34)),
            node("leg_br", 1, (0.09, 0.82, 0.09), (0.64, 0.36, -0.34)),
        ],
        [wood, dark],
    )

    write_model(
        "wardrobe",
        [
            node("body", 1, (1.48, 2.18, 0.58), (0.0, 1.10, 0.0)),
            node("left_door", 3, (0.70, 2.02, 0.03), (-0.38, 1.10, 0.30)),
            node("right_door", 0, (0.70, 2.02, 0.03), (0.38, 1.10, 0.30)),
            node("handle_left", 2, (0.04, 0.34, 0.03), (-0.04, 1.10, 0.33)),
            node("handle_right", 2, (0.04, 0.34, 0.03), (0.06, 1.10, 0.33)),
        ],
        [wood, dark, linen, upholstery],
    )

    write_model(
        "chair",
        [
            node("seat", 0, (0.60, 0.12, 0.58), (0.0, 0.54, 0.0)),
            node("back", 3, (0.60, 0.72, 0.12), (0.0, 0.94, -0.24)),
            node("leg_fl", 1, (0.07, 0.54, 0.07), (-0.22, 0.20, 0.22)),
            node("leg_fr", 1, (0.07, 0.54, 0.07), (0.22, 0.20, 0.22)),
            node("leg_bl", 1, (0.07, 0.54, 0.07), (-0.22, 0.20, -0.22)),
            node("leg_br", 1, (0.07, 0.54, 0.07), (0.22, 0.20, -0.22)),
        ],
        [upholstery, dark, wood, linen],
    )

    print("Generated beta AR models in", OUTPUT_DIR)


if __name__ == "__main__":
    main()
