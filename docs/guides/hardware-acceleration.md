# Hardware acceleration

Local Scribe automatically uses the fastest hardware your computer has. There
is nothing to configure by hand, though you can override it.

## Windows and Linux PCs

Transcription runs through **CTranslate2**:

- With an **NVIDIA GPU** and its CUDA libraries, it uses the GPU (CUDA).
- Otherwise, it uses the **CPU**.

**Settings > This machine** shows exactly what was detected. If an NVIDIA GPU
is present but **cuBLAS 12** or **cuDNN 9** is missing, a warning offers
**Install GPU support** (about 700 MB). Restart Local Scribe afterwards. You
need NVIDIA driver **527** or newer. If a library is still missing when
transcription starts, Local Scribe falls back to the CPU automatically.

## Apple Silicon Macs

On M-series Macs, Local Scribe runs Whisper on the **GPU through Apple's MLX**
framework. The GPU shares the Mac's **unified memory** with the CPU, so there's
no separate graphics-memory limit, and it's typically several times faster
than the CPU.

- Choose models labelled **(Apple GPU)**. The **4-bit** versions use much
  less memory with little loss in accuracy.
- The recommendation is sized to your Mac's memory. For example, on 16 GB it
  recommends Large v3 Turbo (Apple GPU, 4-bit).

Intel Macs use the CPU.

## Choosing the device yourself

**Settings > Engine > Device** can be **auto** (recommended), **cpu**,
**mlx**, or a specific **cuda:N**. **Compute type** sets the precision (for
example `int8`, `float16`). **Use the transcription recommendation** fills in
the suggested values; click **Save settings** to apply them.

## Is it using my GPU?

- The status pill shows the state, and its popover lists **Device** and
  **Precision**.
- While transcribing, the console's **Speed** meter shows the real-time factor.
  The higher, the faster.

**Transcription is slow?** If the pill reports CPU on an NVIDIA PC, open
Settings: the hardware card explains why the GPU is unavailable.
