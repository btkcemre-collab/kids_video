import bpy, os, math, pathlib, sys
args=sys.argv[sys.argv.index('--')+1:]
part=int(args[0]); parts=8
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.device='CPU'
s.cycles.samples=16
s.cycles.use_denoising=True
s.render.resolution_percentage=100
s.render.use_sequencer=False
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.image_settings.compression=30
s.render.filepath=str(pathlib.Path('output').resolve())+'/frame_'
pathlib.Path('output').mkdir(exist_ok=True)
total=s.frame_end-s.frame_start+1
first=s.frame_start+part*math.ceil(total/parts)
last=min(s.frame_end,first+math.ceil(total/parts)-1)
if part==0:
    for sound in bpy.data.sounds:
        if sound.packed_file:
            pathlib.Path('output/narration.mp3').write_bytes(sound.packed_file.data)
            break
    else:
        raise RuntimeError('Packed narration missing')
for frame in range(first,last+1):
    s.frame_set(frame)
    markers=[m for m in s.timeline_markers if m.camera and m.frame<=frame]
    if markers:
        s.camera=max(markers,key=lambda m:m.frame).camera
    s.render.filepath=str(pathlib.Path('output').resolve())+f'/frame_{frame:05d}.png'
    print(f'RENDER {frame} CAMERA {s.camera.name}',flush=True)
    bpy.ops.render.render(write_still=True)
