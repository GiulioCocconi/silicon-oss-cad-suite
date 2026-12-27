from src.base import SourceLocation, Target

SourceLocation(
	name = 'yosys',
	vcs = 'git',
	location = 'https://github.com/YosysHQ/yosys',
	revision = 'tags/v0.70',
	license_file = 'COPYING',
	sublicenses = {
		"abc": "abc/copyright.txt",
        "bigint": "libs/bigint/COPYING.txt",
		"boost_regex": "libs/boost_regex/readme.txt",
		"cxxopts": "libs/cxxopts/LICENSE",
        "dlfcn-win32": "libs/dlfcn-win32/COPYING.txt",
        "flex": "libs/flex/COPYING.txt",
		"fmt": "libs/fmt/LICENSE",
        "libfst": "libs/fst/LICENSE.txt",
        "json11": "libs/json11/LICENSE.txt",
		"minisat": "libs/minisat/LICENSE",
        "sha1": "libs/sha1/COPYING.txt",
		"slang": "libs/slang/LICENSE",
		"symfpu": "libs/symfpu/LICENSE-BSD",
		"tomlplusplus": "libs/tomlplusplus/LICENSE",
		"sv-elab": "frontends/slang/lib/LICENSE",
	}
)

SourceLocation(
	name = 'ghdl-yosys-plugin',
	vcs = 'git',
	location = 'https://github.com/ghdl/ghdl-yosys-plugin',
	revision = 'origin/master',
	license_file = 'LICENSE',
)

SourceLocation(
    name='silicon',
    vcs='git',
    location='https://github.com/GiulioCocconi/SILICON',
    revision='origin/main',
    license_file='LICENSE.md',
)

Target(
	name = 'yosys',
	sources = [ 'yosys', 'silicon' ],
    patches = [ 'yosys-silicon.patch' ],
	critical = True,
)

Target(
	name = 'ghdl-yosys-plugin',
	sources = [ 'ghdl-yosys-plugin' ],
	dependencies = [ 'ghdl', 'yosys' ],
	arch = [ 'linux-x64', 'darwin-arm64' ],
)
