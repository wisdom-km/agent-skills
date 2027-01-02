# E11 版本号与 CHANGELOG

强制：M-13 · 原型不适用，曳光弹 SHOULD，长期 MUST（还要写明怎么退回上一版）（级别以 `project-essentials` 的 MANDATORY.md 为准）。时机：发布前。

类比：药盒上的批号。出了问题，先知道是哪一批。

为什么：bug 报告第一件要问的就是「哪个版本」。没有版本号，用户说的问题和你手里的代码对不上。

## 最低版

1. 用语义化版本号 `MAJOR.MINOR.PATCH`：不兼容的改动升 MAJOR；兼容的新功能升 MINOR；兼容的 bug 修复升 PATCH（[Semantic Versioning 2.0.0](https://semver.org/)）。第一次给别人用之前，可以用 `0.x.y`。
2. 版本号只写在一个地方（例如 `package.json`、`pyproject.toml`、扩展的 manifest），其他地方从这里读。
3. 应用里能看到版本号（关于页面、`--version`、设置页），日志里带 `version` 字段（见 `debug-with-logs` 的 LOGS.md）。
4. 每次发布写一条 CHANGELOG，模板见 [CHANGELOG.md](../templates/CHANGELOG.md)。原则：写给人看，不是给机器看；每个版本一条；同类改动放在一起；最新的在最上面；写上发布日期（[Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/)）。
5. 发布时打 tag，用带说明的 annotated tag：`git tag -a v0.4.2 -m "v0.4.2"`。它会记录创建时间、打 tag 的人和说明（[git tag](https://git-scm.com/docs/git-tag)）。

## 长期：写明怎么退回上一版

在 README 或发布说明里写清：出了问题，用哪条命令或哪几步回到上一个 tag 的版本；有数据迁移时，先怎么回退迁移。每次发布前确认这几步还能用。保留已发布的版本，是 NIST SSDF 的实践之一（PS.3，[SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final)）。

## 检查

- 机器：发布脚本检查版本号格式，并检查 CHANGELOG 里有这个版本的条目。
- 人：发布前确认 CHANGELOG 写了用户能看懂的改动，而不是提交记录的复制。

## 分发产物的可追溯性

核对已验证源码树、合并结果、标签、构建参数、目标平台和签名身份。对嵌套资源检查实际内容与预期差异，尤其共享依赖是否参与缓存失效。预期变化未进入产物就停止分发，重建后重新核对。版本号字符串不能代替安装后的行为检查。

首次分发前明确长期签名和恢复责任。升级前用合成副本验证旧包到新包的数据兼容性，区分代码降级和数据回退。体积变化注明架构、资源和压缩条件。仅在有发布授权时上传。下载实际分发文件并与已验证文件比摘要，记录运行验证和未测平台。
