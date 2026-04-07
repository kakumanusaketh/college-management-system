import pathlib, py_compile, sys
errors=[]
for p in pathlib.Path('backend').rglob('*.py'):
    try:
        py_compile.compile(str(p), doraise=True)
    except Exception as e:
        errors.append(f'{p}: {e}')
if errors:
    print('ERRORS')
    for x in errors:
        print(x)
    sys.exit(1)
print('ok')
