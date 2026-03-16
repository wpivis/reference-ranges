# Creating RRNLs for Vega

Using this program, you can easily create your own reference range number lines.

* RRNL visualizations are created using the `numberline_to_vega.py` program. When running it, make sure that the file for creating your RRNL is in the same directory as this program, and that the files `classes.py` and `setters.py` are there as well.
  - make sure that your JSON file for creating your RRNL is valid in the RRNL domain-specific language. Look at one of the included examples, like `plateletcount.json`, to see how these files are formatted.
* When you run the program, you will be prompted to put in the name of a file. Type the name of a file in the directory that you wish to convert to a Vega object.
* The generated `vega.json` file will be a valid Vega object that will generate a RRNL based on the inputted file. You can insert the Vega object into [the Vega Editor](https://vega.github.io/editor) to view and export the RRNL.
  - You can also view the RRNL embedded in an HTML file using the generated `vega.html` file.
  - If your file is an array of multiple objects in the RRNL domain-specific language, then a separate JSON file will be created for each object, titled `vega1.json`, `vega2.json`, etc. Every RRNL in the file will be included in `vega.html`.
* If you are familiar with Vega, you can edit the outputted Vega object to make any changes to your RRNL that aren't possible with this program.

## Adding Gradients

If you wish to add a gradient to your RRNL, you can do so using `d3.html`.

* Paste the output from `numberline_to_vega.py` into the Vega Editor and click "Export" at the top of the page.
* Click "Download" under "Export to SVG".
* Add the downloaded SVG file to the same directory as `d3.html`.
* In `d3.html`, change the path nme in the line `const svg = await d3.xml("/rrnl/visualization.svg");` to the path to your SVG file.
* Open `d3.html` locally to view your RRNL.