def load_sequences(filename):
    sequences = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if line:
                    parts = line.split('\t')
                    if len(parts) >= 3:
                        protein_name = parts[0]
                        organism = parts[1]
                        sequence = parts[2]
                        sequences.append((protein_name, organism, sequence))
    except FileNotFoundError:
        print(f"Ошибка: Файл {filename} не найден")
    return sequences


def decode_rle(encoded_sequence):
    decoded = ""
    i = 0
    while i < len(encoded_sequence):
        if encoded_sequence[i].isdigit():
            count = int(encoded_sequence[i])
            char = encoded_sequence[i + 1]
            decoded += char * count
            i += 2
        else:
            decoded += encoded_sequence[i]
            i += 1
    return decoded


def search_operation(sequences, search_pattern):
    results = []
    decoded_pattern = decode_rle(search_pattern)

    for protein_name, organism, sequence in sequences:
        if decoded_pattern in sequence:
            results.append((organism, protein_name))

    return results


def diff_operation(sequences, protein1, protein2):
    seq1 = None
    seq2 = None
    missing = []

    for protein_name, organism, sequence in sequences:
        if protein_name == protein1:
            seq1 = sequence
        if protein_name == protein2:
            seq2 = sequence

    if seq1 is None:
        missing.append(protein1)
    if seq2 is None:
        missing.append(protein2)

    if missing:
        return None, missing

    min_len = min(len(seq1), len(seq2))
    differences = 0

    for i in range(min_len):
        if seq1[i] != seq2[i]:
            differences += 1

    differences += abs(len(seq1) - len(seq2))

    return differences, missing


def mode_operation(sequences, target_protein):
    for protein_name, organism, sequence in sequences:
        if protein_name == target_protein:
            freq = {}
            for amino_acid in sequence:
                freq[amino_acid] = freq.get(amino_acid, 0) + 1

            max_count = max(freq.values())

            max_amino_acids = [aa for aa, count in freq.items() if count == max_count]

            max_amino_acids.sort()

            return max_amino_acids[0], max_count

    return None, target_protein


def process_commands(sequences_file, commands_file, output_file):
    sequences = load_sequences(sequences_file)

    with open(output_file, 'w', encoding='utf-8') as out:
        out.write("Имя студента\n")
        out.write("Генетический поиск\n")

        try:
            with open(commands_file, 'r', encoding='utf-8') as cmd_file:
                command_number = 1

                for line in cmd_file:
                    line = line.strip()
                    if not line:
                        continue

                    parts = line.split('\t')
                    operation = parts[0]

                    out.write(f"\n{command_number:03d}\n")
                    out.write("-" * 50 + "\n")

                    if operation == "search":
                        if len(parts) >= 2:
                            search_pattern = parts[1]
                            results = search_operation(sequences, search_pattern)

                            if results:
                                for organism, protein in results:
                                    out.write(f"{organism}\t{protein}\n")
                            else:
                                out.write("NOT FOUND\n")

                    elif operation == "diff":
                        if len(parts) >= 3:
                            protein1 = parts[1]
                            protein2 = parts[2]
                            differences, missing = diff_operation(sequences, protein1, protein2)

                            out.write("amino-acids difference:\n")
                            if missing:
                                out.write(f"MISSING: {', '.join(missing)}\n")
                            else:
                                out.write(f"{differences}\n")

                    elif operation == "mode":
                        if len(parts) >= 2:
                            target_protein = parts[1]
                            result, data = mode_operation(sequences, target_protein)

                            out.write("amino-acid occurs:\n")
                            if result is None:
                                out.write(f"MISSING: {data}\n")
                            else:
                                amino_acid, count = result, data
                                out.write(f"{amino_acid}\t{count}\n")

                    command_number += 1

        except FileNotFoundError:
            print(f"Ошибка: Файл {commands_file} не найден")


process_commands("sequences.txt", "commands.txt", "genedata.txt")
print("Обработка завершена. Результат записан в genedata.txt")