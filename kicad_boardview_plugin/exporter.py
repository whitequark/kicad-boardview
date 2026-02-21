def export_boardview(board, output_file):
    
    footprints = board.GetFootprints()

    with open(output_file, "w") as f:
        for footprint in footprints:

            ref = footprint.GetReference()

            for pad in footprint.Pads():

                pad_name = pad.GetName()
                pos = pad.GetPosition()

                x = pos.x / 1000000
                y = pos.y / 1000000

                net = pad.GetNetname()

                f.write(f"{ref} {pad_name} {x} {y} {net}\n")