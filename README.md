<p align="center"><img src="docs/header.svg" width="100%" alt="A messy pile of vehicles.meta files drives through a small car wash and comes out as one clean vehicles.lua."></p>

# Auto-generate vehicles.lua for FiveM

You added sixty cars to your QBCore server. Congratulations. Now somebody has to type sixty lines into `vehicles.lua` before the dealer can sell even one of them.

Let that somebody be this script. It walks through your vehicles folder, reads every `vehicles.meta`, and writes a list you can paste into QBCore.

**In** goes this, somewhere in a folder called `[cars]/final_v2_REAL/data`:

```xml
<modelName>nightowl</modelName>
<vehicleMakeName>PEGASSI</vehicleMakeName>
<vehicleClass>VC_MOTORCYCLE</vehicleClass>
```

**Out** comes this:

```lua
{ model = 'nightowl', name = 'Nightowl', brand = 'Pegassi', price = 20000, category = 'motorcycles', type = 'bike', shop = 'pdm' },
```

## Use it

You need [Python 3.8 or newer](https://www.python.org/downloads/). There is nothing else to install.

```bat
git clone https://github.com/Korivash/Auto-Generate-FiveM-Vehicles.lua.git
cd Auto-Generate-FiveM-Vehicles.lua
python main.py "C:\FXServer\resources\[vehicles]"
```

On Linux it is the same with `python3` and a Linux path:

```bash
python3 main.py "/home/fivem/server-data/resources/[vehicles]"
```

Keep the quotes around the path. The result is a new `vehicles.lua` in the folder you are in. Your server files are only read, never changed.

Then:

1. Open `qb-core/shared/vehicles.lua` on your server and find the list that starts with `local Vehicles = {`.
2. Copy the vehicle lines from the new file into that list, before its closing `}`.
3. Fix the prices. Unless you want a bus and a hypercar to cost the same.
4. Restart the server.

Do not replace the whole QBCore file with the new one: below the list, QBCore has code it needs.

## Options

| Option | What it does | Default |
|---|---|---|
| `-o`, `--output` | Where the result goes | `vehicles.lua` |
| `--price` | Price for every vehicle | `20000` |
| `--shop` | Shop that sells them | `pdm` |

```bat
python main.py "C:\FXServer\resources\[bikes]" --price 8500 --shop pdm -o bikes.lua
```

## Where each value comes from

| In the list | From `vehicles.meta` |
|---|---|
| `model` | `modelName`, in lower case. This is the spawn code |
| `name` | The model with a capital letter. The real name of an addon car is usually in another file, so give the good ones a proper name by hand |
| `brand` | `vehicleMakeName`, or `Unknown` if the author left it empty (many do) |
| `category` | `vehicleClass`: `VC_SPORT_CLASSIC` becomes `sportsclassics`, and so on. A class it does not know becomes `super` |
| `type` | Follows from the category: `automobile`, `bike`, `boat`, `heli` or `plane` |

The categories are the ones QBCore uses in its own list. You can change them in `CATEGORY_MAP` at the top of `main.py`.

## Questions

**It says "No vehicles.meta files with vehicles found".**
Look into one of your car folders. If there are only `.yft` and `.ytd` files, or everything is in one `.rpf`, there is nothing to read. Also check the path and the quotes.

**It says "Skipped a second ...".**
Two resources add a vehicle with the same spawn code. The first one is in the list. You will want to remove one of them from the server anyway.

**The XML in this car pack is broken.**
That is normal, and it is why this script looks for the tags instead of being strict about XML.

**Does it work for ESX or Qbox?**
No, the output is for QBCore's list. ESX keeps vehicles in the database, and Qbox uses a different layout.

## Tests

```bat
python -m unittest discover -s tests
```

## License

[MIT](LICENSE)
