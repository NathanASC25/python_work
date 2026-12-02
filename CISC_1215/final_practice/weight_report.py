try:

  input_file = open("./weight_data.txt", "r")

  output_file = open("./weekly_weight_report.txt", "w")

  name = None

  starting_weight = None

  ending_weight = None

  for line in input_file:

    if name is None:

      name = line.strip("\n")

    elif starting_weight is None:

      starting_weight = (float) (line.strip("\n"))

    elif ending_weight is None:

      ending_weight = (float) (line.strip("\n"))

    if name is not None and starting_weight is not None and ending_weight is not None:

        print(f"Name: {name}\nStarting Weight: {starting_weight:.2f}\nEnding Weight: {ending_weight:.2f}\n")

        name = None

        starting_weight = None

        ending_weight = None

  input_file.close()

except FileNotFoundError:

  print("\nFile not found.\n");
