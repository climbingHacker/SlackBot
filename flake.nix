{
  description = "Mikas Slackbot";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";
  };

  outputs =
    { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = nixpkgs.legacyPackages.${system};
      pythonEnv = with pkgs; [
        (python314.withPackages (
          ps: with ps; [
            slack-bolt
            python-dotenv
            truststore
          ]
        ))
      ];

      slackbot-pkg = pkgs.writeShellApplication {
        name = "slackbot";
        runtimeInputs = pythonEnv;
        text = ''
          export PYTHONPATH="./''${PYTHONPATH:+:$PYTHONPATH}"
          exec python3 ${./main.py} "$@"
        '';
      };

    in
    {
      devShells.${system} = rec {
        python = pkgs.mkShell {
          packages = pythonEnv ++ [
            pkgs.uv
            pkgs.python314Packages.pipx
          ];
        };
        default = python;
      };

      apps.${system} = rec {
        slackbot = {
          type = "app";
          program = "${slackbot-pkg}/bin/slackbot";
        };
        default = slackbot;
      };
    };
}
