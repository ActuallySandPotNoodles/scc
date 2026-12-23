dll = """https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/Blokes.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/diginum.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/mintedit.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_25_0.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_27_25.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/ic_renders.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_27_48.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/SandName(1).png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_27_58.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_27_12.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/Screenshot_20260928_213028.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_25_32.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/Frame 103.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/sandle (christmas).png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/ic_speaker.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/ic_heart.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_26_24.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/Screenshot_20260928_212937.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/apps_tr.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/sandkey.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/sandchroma.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/sanddice.png
https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/Lemonde.jpg""".splitlines()

print(f'mkdir -p ~/.cache/scc', end="; ")
for i in range(len(dll)):
    l = len(dll)
    print(f'wget "{dll[i]}"', end="; ")
    print(f'echo "{round((i/l)*100)}"', end="; ")

