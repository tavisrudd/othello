{
  description = "Pinned toolchain for the symmetric-fifth Griffiths groups for almost all elliptic curves";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f system);
    in {
      devShells = forAllSystems (system:
        let pkgs = import nixpkgs { inherit system; };
        in {
          manuscript = pkgs.mkShell { packages = with pkgs; [ python3 texliveFull git coreutils pari singular diffutils ]; };
          detector = pkgs.mkShell { packages = with pkgs; [ (python3.withPackages (ps: [ ps.numpy ps.sympy ])) pari singular coreutils diffutils ]; };
          default = pkgs.mkShell { packages = with pkgs; [ python3 texliveFull git coreutils pari singular diffutils ]; };
        });
    };
}
