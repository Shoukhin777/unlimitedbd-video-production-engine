# UnlimitedBD Video Production Engine

Created and owned by Shoukhin.

Assemble a numbered sequence of trusted PNG frames and optional local WAV narration into a bounded MP4 using an explicitly selected FFmpeg binary.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Inspect the example job. For actual assembly use python tool.py example.json --ffmpeg FFMPEG_EXECUTABLE --frames FRAME_DIRECTORY --output NEW_VIDEO.mp4 [--audio NARRATION.wav]. Only use trusted local media. No original assets are included.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Frame count, fps and even output dimensions; trusted frame directory, optional audio file and new output path.

Output: MP4 encode job plan or actual encoded file.

Limitations: No synthetic video creation by itself, remote media, arbitrary FFmpeg arguments or GPU selection. External FFmpeg build and codec licenses apply. Trusted local media only; max 600 frames and 1920x1080.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Ffmpeg #VideoProduction #Animation #Rendering #Media #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
