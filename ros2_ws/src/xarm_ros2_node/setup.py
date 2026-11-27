from xml.etree import ElementTree

from setuptools import setup

package = ElementTree.parse("package.xml").getroot()
name = package.findtext("name")
maintainer = package.find("maintainer")

metadata = {
    "name": name,
    "version": package.findtext("version"),
    "packages": [name],
    "data_files": [
        ("share/ament_index/resource_index/packages", ["resource/" + name]),
        ("share/" + name, ["package.xml"]),
    ],
    "install_requires": ["setuptools", "xarm-toolkit[mock]"],
    "maintainer": maintainer.text,
    "maintainer_email": maintainer.attrib["email"],
    "description": package.findtext("description"),
    "license": package.findtext("license"),
    "entry_points": {
        "console_scripts": [
            "click_publisher = xarm_ros2_node.click_publisher:main",
            "xarm_node = xarm_ros2_node.xarm_node:main",
        ],
    },
}
setup(**metadata)
