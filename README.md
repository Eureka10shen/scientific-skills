# Scientific Skills

Agent skills for computational research and scientific visualization.

## Skills

| Skill | Purpose |
| --- | --- |
| [scientific-code-style](skills/scientific-code-style/SKILL.md) | Write, refactor, and review scientific code with an emphasis on numerical correctness, scientific meaning, and reproducibility. |
| [scientific-plotting](skills/scientific-plotting/SKILL.md) | Create and review scientific figures, with Matplotlib styling, physical aspect ratios, and programmatic layout checks. |

## Installation

Use the [Skills CLI](https://skills.sh/) to install the skills for your coding agent. Node.js and npm are required.

Install both skills globally and choose your agent when prompted.

```bash
npx skills add Eureka10shen/scientific-skills --skill '*' -g
```

To install just one skill, specify its name.

```bash
npx skills add Eureka10shen/scientific-skills --skill scientific-code-style -g
npx skills add Eureka10shen/scientific-skills --skill scientific-plotting -g
```

For Codex, an alternative is to ask `$skill-installer` to install the desired skill from `https://github.com/Eureka10shen/scientific-skills/tree/main/skills/scientific-code-style` or `https://github.com/Eureka10shen/scientific-skills/tree/main/skills/scientific-plotting`.

## Plotting dependencies

The optional Matplotlib helper in `scientific-plotting` requires NumPy and Matplotlib in the Python environment used for plotting.

```bash
pip install numpy matplotlib
```

## License

[MIT](LICENSE)
