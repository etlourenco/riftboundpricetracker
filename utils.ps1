

function venv-setup {
    python -m venv .venv
    .venv/scripts/activate
    pip install -r requirements.txt
    deactivate
}


if (-not [string]::IsNullOrEmpty($args[0])) {
    $function, $arguments = $args
    & $function $arguments
}

