from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

# 🖼️ Load textures
grass_texture = load_texture('grass.jpeg')
stone_texture = load_texture('stone.png')
dirt_texture = load_texture('dirt.png')
wood_texture = load_texture('wood.jpeg')
plank_texture = load_texture('plank.jpeg')
cobblestone_texture = load_texture('cobblestone.jpeg')
block_types = {
    1: grass_texture,
    2: stone_texture,
    3: dirt_texture,
    4: wood_texture,
    5: plank_texture,
    6: cobblestone_texture
}

selected_block = 1  # Default block type

# 🧱 Voxel class
class Voxel(Button):
    def __init__(self, position=(0,0,0), texture=grass_texture):
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            origin_y=0.5,
            texture=texture,
            color=color.white,
            scale=1
        )

# 🌍 Generate flat terrain
for x in range(30):
    for z in range(30):
        Voxel(position=(x, 0, z), texture=grass_texture)

# 🕹️ Player controller
player = FirstPersonController()
player.gravity = 0.5
player.jump_height = 1
player.cursor.visible = True

# 🕊️ Flying settings
is_flying = False
fly_speed = 7

# 🎮 Hotbar UI
hotbar = Entity(parent=camera.ui, y=-0.45, x=-0.15, scale=(0.5, 0.1), model='quad', color=color.rgba(0, 0 , 0, 0))

slots = []
for i in range(6):
    slot = Entity(parent=hotbar, model='quad', texture=list(block_types.values())[i],
                  x=-0.2 + i * 0.2, scale=(0.1, 0.3), color=color.white)
    slots.append(slot)

highlight = Entity(parent=hotbar, model='quad', color=color.azure, scale=(0.05, 0.20), x=slots[selected_block-1].x)

# 🖱️ Input handling
def input(key):
    global selected_block, is_flying

    # 🔢 Switch block type
    if key in ['1', '2', '3', '4', '5', '6']:
        selected_block = int(key)
        highlight.x = slots[selected_block-1].x

    # 🪓 Destroy block
    if key == 'left mouse down':
        if mouse.hovered_entity:
            destroy(mouse.hovered_entity)

    # 🧱 Place block
    elif key == 'right mouse down':
        if mouse.hovered_entity:
            hit_pos = mouse.hovered_entity.position + mouse.normal
            Voxel(position=hit_pos, texture=block_types[selected_block])

    # 🕊️ Toggle flying
    if key == 'f':
        is_flying = not is_flying
        if is_flying:
            player.gravity = 0
            player.jump_height = 0
            player.speed = fly_speed
        else:
            player.gravity = 0.5
            player.jump_height = 1
            player.speed = 5

# ✈️ Flying movement
def update():
    if is_flying:
        if held_keys['space']:
            player.y += time.dt * fly_speed
        if held_keys['left control']:
            player.y -= time.dt * fly_speed

# 🚀 Run the app
app.run()