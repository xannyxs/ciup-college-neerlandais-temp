{
  pkgs ? import <nixpkgs> { },
}:

pkgs.mkShell {
  buildInputs = with pkgs; [
    python313
    python313Packages.pandas
    python313Packages.matplotlib
    python313Packages.numpy
    python313Packages.seaborn
    python313Packages.jupyterlab
    python313Packages.ipykernel
    python313Packages.requests
  ];

  shellHook = ''
    echo "Climate Analysis Environment Ready!"
    echo "Run: jupyter lab"
  '';
}
