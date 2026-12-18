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
print(df.columns)

df=df[df['Obsolete'].eq(False)]
dg=df[['Preferred Label', 'Definitions', 'Synonyms']]
dg.to_csv('labels_definition_edam_terms__notobsolete.tsv', sep='\t', index=False)

