"""Small semantic checks: no inferred routes; actual pyosmium parsing; distance units."""
import tempfile
import unittest
from pathlib import Path
from build_transport import classify, distance, Extract, Routes


class TransportTests(unittest.TestCase):
    def test_explicit_modes_only(self):
        self.assertIsNone(classify({'route': 'bus'}))
        self.assertIsNone(classify({'public_transport': 'platform'}))
        self.assertIsNone(classify({'amenity': 'hospital'}))
        self.assertIsNone(classify({'public_transport': 'station', 'bus': 'yes'}))
        self.assertIsNone(classify({'railway': 'station', 'disused': 'yes'}))
        self.assertEqual(classify({'public_transport': 'platform', 'bus': 'yes'}), 'bus')
        self.assertEqual(classify({'public_transport': 'station', 'light_rail': 'yes'}), 'rail')
        self.assertEqual(classify({'amenity': 'bus_station', 'share_taxi': 'yes'}), 'jeepney')

    def test_extract_keeps_stops_not_route_geometry(self):
        xml = '''<osm version="0.6">
        <node id="1" lat="14" lon="121"><tag k="highway" v="bus_stop"/></node>
        <node id="2" lat="14.001" lon="121"/>
        <node id="3" lat="14.002" lon="121"/>
        <way id="4"><nd ref="1"/><nd ref="3"/></way>
        <relation id="5"><member type="node" ref="2" role="stop"/>
        <member type="way" ref="4" role=""/><tag k="type" v="route"/>
        <tag k="route" v="share_taxi"/></relation></osm>'''
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[3] / 'work/transport') as tmp:
            p = Path(tmp) / 'fixture.osm'
            p.write_text(xml)
            routes = Routes(); routes.apply_file(str(p))
            handler = Extract(routes.stops); handler.apply_file(str(p), locations=True)
            self.assertEqual(set(handler.points), {'n1', 'n2'})
            self.assertEqual(handler.points['n2']['properties']['type'], 'jeepney')

    def test_distance_is_meters(self):
        self.assertEqual(distance([121, 14], [121, 14]), 0)
        self.assertLess(distance([121, 14], [121, 14.013]), 1500)
        self.assertGreater(distance([121, 14], [121, 14.014]), 1500)


if __name__ == '__main__':
    unittest.main()
