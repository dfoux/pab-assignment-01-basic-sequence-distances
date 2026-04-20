import sys

phylip_file = sys.argv[1]

with (open(phylip_file) as file):
    header = file.readline().strip()
    if header == "":
        print("It seems that this file is empty. Please choose a different file!")

    elif not header.strip().split()[0].isdigit() and not header.strip().split()[1].isdigit():
        print("Incorrect format. This program is intended only for Phylip files. "
              "The header is different than what the program is expecting!")

    else:
        num_seqs = int(header.split()[0])
        sequence_length = int(header.split()[1])

        sequences_dictionary = {}
        bases = set("ACGT-")

        count_lines_index = 0

        for line in file:

            if line.strip() == "":
                continue

            raw_seq_field = line[10:]
            clean_seq_field = "".join(raw_seq_field.split())

            if clean_seq_field != "" and all(base in bases for base in clean_seq_field):

                seq_names = line[:10].strip()
                seq_nucleotides = clean_seq_field
                sequences_dictionary[seq_names] = seq_nucleotides

            else:

                parts = line.split()
                seq_names = parts[0]
                seq_nucleotides = "".join(parts[1:])
                sequences_dictionary[seq_names] = seq_nucleotides

            count_lines_index += 1

            if count_lines_index == num_seqs:
                break

        keys_list = list(sequences_dictionary.keys())

        index_da_chave_a_manipular = 0

        for line in file:
            if line.strip() == "":
                continue

            seq_fragment = "".join(line.strip().split())
            chave_atual = keys_list[index_da_chave_a_manipular]
            sequences_dictionary[chave_atual] += seq_fragment

            index_da_chave_a_manipular = index_da_chave_a_manipular + 1

            if index_da_chave_a_manipular == num_seqs:
                index_da_chave_a_manipular = 0
            print(sequences_dictionary)

        sequence_names = list(sequences_dictionary.keys())
        seqs = list(sequences_dictionary.values())
#        print(sequences_dictionary)

        matrix = []
        for sequence in sequence_names:
            matrix.append([0.0] * num_seqs)

        for sequence_a_to_compute_p_distance in range(num_seqs):
            for sequence_b_to_compute_p_distance in range(sequence_a_to_compute_p_distance+1, num_seqs):
                amount_of_differences = 0
                for base_position in range(len(seqs[sequence_a_to_compute_p_distance])):
                    sequence_a_base = seqs[sequence_a_to_compute_p_distance][base_position]
                    sequence_b_base = seqs[sequence_b_to_compute_p_distance][base_position]
                    if sequence_a_base != sequence_b_base:
                        amount_of_differences += 1

                p_distance = round((amount_of_differences / sequence_length), 2)
                matrix[sequence_a_to_compute_p_distance][sequence_b_to_compute_p_distance] = ""
                matrix[sequence_b_to_compute_p_distance][sequence_a_to_compute_p_distance] = p_distance

        for index_of_sequence_row in range(num_seqs):
            linha = [sequence_names[index_of_sequence_row]]

            for index_of_sequence_column in range(num_seqs):
                coluna = str(matrix[index_of_sequence_row][index_of_sequence_column])
                linha.append(coluna)
