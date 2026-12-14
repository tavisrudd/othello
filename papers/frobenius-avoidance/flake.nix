{
  description = "Pinned toolchain for Frobenius ratios in conjugate-orthogonal Weil representations";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f system);
    in {
      devShells = forAllSystems (system:
        let pkgs = import nixpkgs { inherit system; };
        in {
          manuscript = pkgs.mkShell { packages = with pkgs; [ python3 texliveFull git coreutils diffutils ]; };
          default = pkgs.mkShell { packages = with pkgs; [ python3 texliveFull git coreutils diffutils ]; };
        });
    };
}
