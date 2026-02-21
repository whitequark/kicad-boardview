# KiCad to Boardview exporter

The _KiCad to Boardview exporter_ reads KiCad PCB layout files and writes _Boardview_ files. _Boardview_ is a set of file formats used in the industry for communicating important data about PCB in post-production stage, such as component, pin, and test point placement.

The _Boardview_ file formats do not typically have a specification or even a name. The _KiCad to Boardview_ exporter writes ".brd" files with ASCII _Boardview_ data. These files can be opened with MIT-licensed [OpenBoardView][].

[openboardview]: https://openboardview.org/

## Prerequisites

_KiCad to Boardview exporter_ uses the [pcbnew plugin interface][pcbplugin]. It requires KiCad 6 or later. It requires Python with KiCad libraries installed in the Python search path.

[pcbplugin]: https://dev-docs.kicad.org/en/apis-and-binding/pcbnew/

## Usage CLI

Run the exporter as follows:

    ./pcbnew2boardview.py example/example.kicad_pcb example/example.brd

This will read the PCB layout from `example/example.kicad_pcb` and write it to `example/example.brd`.


### Installation

1. Download or clone this repository.
2. Copy the plugin folder into your KiCad plugins directory:

```
Documents/KiCad/9.0/scripting/plugins
```

3. Restart KiCad.

### Usage in KiCad

1. Open your PCB in KiCad.
2. Navigate to:

```
PCB Editor → Tools → External Plugins → Export Boardview
```

3. The plugin will generate a `.brd` boardview file next to your `.kicad_pcb` file.

---

## Examples

The _Boardview_ file for [Glasgow][] visualized with OpenBoardView looks like this, with the I2C SDA net selected:

![](example/boardview.png)

For comparison, the PCB layout looks like this:

![](example/layout.png)

[glasgow]: https://github.com/whitequark/Glasgow

## Caveats

  * If the pin numbering on KiCad modules does not start with pin 1 and continue consecutively until last pin with an integer name, the pin numbering on the boardview will be wrong.
  * Similarly to the previous caveat, the format does not allow to represent pin names such as `PAD` (on QFN packages) or `A0` (on BGA packages) correctly. These will be assigned arbitrary (but consistent) numbers instead.
  * There is an unknown field in the ".brd" files, written as `0`. It is ignored by OpenBoardView, but might actually mean something.

## License

_KiCad to Boardview exporter_ is distributed under the terms of 0-clause BSD license.

See [LICENSE-0BSD](LICENSE-0BSD.txt) for details.
