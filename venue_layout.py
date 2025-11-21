import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Create a figure and axis
fig, ax = plt.subplots(figsize=(6, 8))

# Define room dimensions
room_width = 10
room_height = 12

# Draw the room boundary (walls)
# Left, Right, Top
ax.plot([0, 0], [0, room_height], color='black', linewidth=2)
ax.plot([room_width, room_width], [0, room_height], color='black', linewidth=2)
ax.plot([0, room_width], [room_height, room_height], color='black', linewidth=2)

# Bottom wall with entrance gap
entrance_width = 3
ax.plot([0, (room_width - entrance_width)/2], [0, 0], color='black', linewidth=2)
ax.plot([(room_width + entrance_width)/2, room_width], [0, 0], color='black', linewidth=2)

# Add "Entrance" label and arrow
ax.text(room_width/2, -0.5, "Entrance", ha='center', va='center', fontsize=12, fontweight='bold')
ax.arrow(room_width/2, -1.3, 0, 0.7, head_width=0.4, head_length=0.4, fc='black', ec='black')

# Function to create a section block
def create_section(y_pos, height, label_id, label_text):
    # Draw rectangle
    rect = patches.Rectangle((1, y_pos), room_width - 2, height,
                             linewidth=1.5, edgecolor='black', facecolor='#f8f8f8')
    ax.add_patch(rect)
    # Add Label ID (e.g., [A])
    ax.text(1.5, y_pos + height/2, f"[{label_id}]",
            ha='left', va='center', fontsize=14, fontweight='bold')
    # Add Description
    ax.text(room_width/2, y_pos + height/2, label_text,
            ha='center', va='center', fontsize=11)

# Draw Sections based on the draft plan
# Top (Back of room)
create_section(9.5, 1.5, " A ", "Academic Journals / Textbooks")

# Middle Top
create_section(7.0, 1.5, " B ", "Novels / Biographies")

# Middle Bottom
create_section(4.5, 1.5, " C ", "Checkout Counter")

# Bottom (Front of room, near entrance)
create_section(1.0, 2.5, " D ", "Manga / Magazines")

# Set plot limits and aspect
ax.set_xlim(-1, room_width + 1)
ax.set_ylim(-2, room_height + 1)
ax.set_aspect('equal')

# Remove axes ticks
ax.axis('off')

# Add Title
ax.set_title("Venue Layout (Draft)", fontsize=14, pad=10)

# Save the plot
file_path = 'venue_layout_draft.png'
plt.tight_layout()
plt.savefig(file_path, dpi=300, bbox_inches='tight')

# Display the plot
plt.show()
