#
# Collect statistics about definitions in csv and tsv files.
#
import pandas as pan
import sys

path_to_edamtsv = sys.argv[1]

# 1. Load data
print("# loading version: dev")
df = pan.read_csv(path_to_edamtsv, \
        # header=None, \
        sep=',')
        # sep='\t')

print(df.head())

# 1.1 get definition length in characters and sort
df['length_of_definition'] = df['http://www.geneontology.org/formats/oboInOwl#hasDefinition'].str.len()
df.sort_values(by='length_of_definition', inplace=True)
df.to_csv('sorted_edam_definitions.tsv', sep='\t')

dg=df['Preferred Label']
dg.to_csv('sorted_by_def_length_edam_terms.tsv', sep='\t', index=False)

# 2.1 counts characters
df_counts=df.value_counts(subset='length_of_definition').to_frame().reset_index()

df_counts.sort_values(by='length_of_definition',inplace=True)
df_counts['cumulative']=df_counts['count'].cumsum()
df_counts.to_csv('counts_of_definition_length_chars.tsv', sep='\t')

# 2.2 counts words
df['words_in_definition'] = df['http://www.geneontology.org/formats/oboInOwl#hasDefinition'].str.split().str.len()
df_counts=df.value_counts(subset='words_in_definition').to_frame().reset_index()

df_counts.sort_values(by='words_in_definition',inplace=True)
df_counts['cumulative']=df_counts['count'].cumsum()
df_counts.to_csv('counts_of_definition_length_words.tsv', sep='\t')
