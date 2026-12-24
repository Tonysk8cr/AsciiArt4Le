import sys
from pathlib import Path

import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from App import density, draw, main


def test_draw_maps_black_and_white():
    image = Image.new("L", (4, 4), 255)
    image.paste(0, (0, 0, 2, 4))
    assert draw(image, width=4) == "\n".join([density[0] * 2 + density[-1] * 2] * 2)


def test_saves_inverted_art(tmp_path):
    source, output = tmp_path / "in.png", tmp_path / "out.txt"
    Image.new("L", (4, 4), 255).save(source)
    main([str(source), "--width", "4", "--invert", "--output", str(output)])
    assert output.read_text(encoding="utf-8") == (density[0] * 4 + "\n") * 2


@pytest.mark.parametrize("flags", [[], ["--invert"]])
def test_transparent_areas_are_blank(tmp_path, capsys, flags):
    source = tmp_path / "in.png"
    Image.new("RGBA", (4, 4), (0, 0, 0, 0)).save(source)
    main([str(source), "--width", "4", *flags])
    assert capsys.readouterr().out == "    \n" * 2


def test_rejects_bad_input_and_keeps_the_image(tmp_path):
    source, text = tmp_path / "in.png", tmp_path / "notes.txt"
    Image.new("L", (4, 4)).save(source)
    text.write_text("not an image")
    before = source.read_bytes()
    for args in (["missing.png"], [str(text)], [str(source), "--width", "0"],
                 [str(source), "--output", str(source)]):
        with pytest.raises(SystemExit):
            main(args)
    assert source.read_bytes() == before
