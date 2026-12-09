import codecs

def add_rule(filename):
    with codecs.open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    old = 'Offensive, derogatory or inappropriate content is not permitted.\"'
    # Find it in the declamation section (first occurrence)
    idx = content.find(old)
    if idx != -1:
        # Insert the new rule after the old one
        end_of_line = content.find('\n', idx)
        prefix = content[:end_of_line]
        suffix = content[end_of_line:]
        new_rule = '\n      \"The speech should be relevant to Indian Knowledge Systems (IKS).\"'
        content = prefix + ',' + new_rule + suffix
        # Remove the trailing comma that was before the closing bracket
        # The old line ended with ." so we need to make sure old line has comma
        # Actually old line didn't have comma since it was last item, let's fix
        content = content.replace(
            'is not permitted."\n      "The speech',
            'is not permitted.",\n      "The speech'
        )
        with codecs.open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        print('Added IKS rule to Declamation!')
    else:
        print('Could not find the target string.')

add_rule('src/pages/InterSchool.jsx')
