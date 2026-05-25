import json
import matplotlib.pyplot as plt
import numpy as np
from collections import defaultdict

# Sample data from FenceBreach detection (replace with real log.json if generated)
data = {
    'frames': np.arange(0, 100),
    'total_detected': np.random.randint(2, 8, 100),
    'inside_count': np.random.randint(0, 6, 100),
    'moving_count': np.random.randint(0, 4, 100),
    'breaches': [{'frame': 25, 'id': 1, 'cls': 'sheep'}, {'frame': 65, 'id': 3, 'cls': 'cow'}],
    'inference_ms': np.random.uniform(400, 600, 100)
}

# Extract
frames = data['frames']
total = data['total_detected']
inside = data['inside_count']
moving = data['moving_count']
breaches = data['breaches']
inf_time = data['inference_ms']

print("Generating graphs for FenceBreach documentation...")

# 1. Counts over time
plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.plot(frames, total, label='Total Detected', alpha=0.8)
plt.plot(frames, inside, label='Inside Fence', alpha=0.8)
plt.plot(frames, moving, label='Moving', alpha=0.8)
plt.title('Object Counts Over Time')
plt.xlabel('Frame')
plt.ylabel('Count')
plt.legend()
plt.grid(True)

# 2. Breach timeline
plt.subplot(2, 2, 2)
breach_frames = [b['frame'] for b in breaches]
breach_ids = [b['id'] for b in breaches]
plt.stem(breach_frames, breach_ids, basefmt=" ")
plt.title('Breach Events')
plt.xlabel('Frame')
plt.ylabel('Track ID')
for i, b in enumerate(breaches):
    plt.annotate(b['cls'], (breach_frames[i], breach_ids[i]), xytext=(5, 5), textcoords='offset points')

# 3. Trajectories sample (simulate)
plt.subplot(2, 2, 3)
for id in range(1, 4):
    x = np.cumsum(np.random.normal(0, 10, 50)) + 100 * id
    y = np.cumsum(np.random.normal(0, 10, 50)) + 500
    inside_mask = np.random.choice([True, False], 50, p=[0.6, 0.4])
    color = 'green' if np.mean(inside_mask) > 0.5 else 'red'
    plt.plot(x, y, label=f'Track ID {id}', color=color, alpha=0.7)
plt.title('Sample Object Trajectories (X,Y)')
plt.xlabel('X pixel')
plt.ylabel('Y pixel')
plt.legend()
plt.grid(True)

# 4. Performance
plt.subplot(2, 2, 4)
plt.plot(frames, inf_time, alpha=0.8, color='purple')
plt.title('Inference Time per Frame')
plt.xlabel('Frame')
plt.ylabel('ms')
plt.grid(True)

plt.tight_layout()
plt.savefig('fence_analysis.png', dpi=150, bbox_inches='tight')
plt.show()

print("Graphs saved as 'fence_analysis.png'")
print(f"Breaches detected: {len(breaches)}")
print("To use real data, modify 'data' dict or load from log.json")
