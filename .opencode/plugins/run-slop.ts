import { Plugin } from "@opencode/plugin";

export default Plugin.define({
  id: "sloperator.run-slop",
  setup: async (ctx) => {
    await ctx.tool.transform((tools) => {
      tools.add({
        name: "run_slop",
        description: "Run a SlopLang file with Sloperator and return stdout, stderr, and exitCode.",
        input: {
          type: "object",
          properties: {
            path: {
              type: "string",
              minLength: 1,
              description: "Absolute or project-root-relative path to a .slop file.",
            },
          },
          required: ["path"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input) => {
          const { path } = input as { path: string };
          const proc = Bun.spawn(["uv", "run", "--no-active", "sloperator.py", path], {
            cwd: ctx.location.project.directory,
            stdout: "pipe",
            stderr: "pipe",
          });
          const [stdout, stderr, exitCode] = await Promise.all([
            new Response(proc.stdout).text(),
            new Response(proc.stderr).text(),
            proc.exited,
          ]);
          return { content: JSON.stringify({ stdout, stderr, exitCode }) };
        },
      });
    });
  },
});
