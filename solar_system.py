"""
Simple solar system animation using matplotlib.

The script displays the Sun at the center with a bright color and animates
Mercury, Venus, Earth, and Mars orbiting at different speeds.
"""

import math
from dataclasses import dataclass
from typing import List

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


@dataclass
class Planet:
    name: str
    color: str
    distance: float
    size: float
    angular_speed: float
    angle: float = 0.0

    def position(self) -> tuple[float, float]:
        x = self.distance * math.cos(self.angle)
        y = self.distance * math.sin(self.angle)
        return x, y

    def step(self) -> tuple[float, float]:
        self.angle = (self.angle + self.angular_speed) % (2 * math.pi)
        return self.position()


def create_planets() -> List[Planet]:
    return [
        Planet("Mercury", "#a3a3a3", distance=0.39, size=30, angular_speed=0.05),
        Planet("Venus", "#f3b47c", distance=0.72, size=40, angular_speed=0.035),
        Planet("Earth", "#5fa8d3", distance=1.0, size=45, angular_speed=0.03),
        Planet("Mars", "#d46a6a", distance=1.52, size=38, angular_speed=0.024),
    ]


def main() -> None:
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_aspect("equal")
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.axis("off")

    # Draw orbit paths for reference
    orbit_lines = []
    for planet in create_planets():
        orbit = plt.Circle((0, 0), planet.distance, color="gray", linestyle="--", linewidth=0.5, fill=False)
        ax.add_artist(orbit)
        orbit_lines.append(orbit)

    sun = ax.scatter([0], [0], color="#ffd700", s=400, edgecolors="white", linewidths=1.5, label="Sun", zorder=3)

    planets = create_planets()
    scatters = [ax.scatter([], [], color=p.color, s=p.size, label=p.name, zorder=4) for p in planets]

    def init():
        for scatter in scatters:
            scatter.set_offsets([])
        return scatters

    def update(_frame):
        artists = []
        for planet, scatter in zip(planets, scatters):
            x, y = planet.step()
            scatter.set_offsets([x, y])
            artists.append(scatter)
        return artists

    ani = FuncAnimation(fig, update, init_func=init, interval=50, blit=True)

    # Add legend outside plot area
    ax.legend(loc="upper right", bbox_to_anchor=(1.2, 1.2))

    plt.show()


if __name__ == "__main__":
    main()
