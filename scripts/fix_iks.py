import codecs

def fix_rule(filename):
    with codecs.open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove the separate IKS rule we added earlier
    content = content.replace(
        ',\n      \"The speech should be relevant to Indian Knowledge Systems (IKS).\"',
        ''
    )
    content = content.replace(
        ',\r\n      \"The speech should be relevant to Indian Knowledge Systems (IKS).\"',
        ''
    )

    # Append "and relevant to IKS" to the existing theme/topic rule
    content = content.replace(
        'The speech should be relevant to the given theme/topic.',
        'The speech should be relevant to the given theme/topic and relevant to IKS.'
    )

    with codecs.open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print('Fixed! Now says: relevant to the given theme/topic and relevant to IKS.')

fix_rule('src/pages/InterSchool.jsx')
