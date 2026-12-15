{
  description = "Pinned toolchain for the symmetric-fifth Griffiths groups for all but finitely many rational j-invariants";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f system);
    in {
      devShells = forAllSystems (system:
        let pkgs = import nixpkgs { inherit system; };
        in {
          visual = pkgs.mkShell { packages = with pkgs; [ python3 texliveFull poppler-utils ]; };
          manuscript = pkgs.mkShell { packages = with pkgs; [ python3 texliveFull git coreutils diffutils pari gap singular ]; };
          default = pkgs.mkShell { packages = with pkgs; [ python3 texliveFull git coreutils diffutils pari gap singular ]; };
        });
    };
}
