# 1. Branch

> 历史档案：截至 2021-05-20 的旧 Wiki，命令、性能数据和路线图不代表当前版本。
> 来源：[原文](https://raw.githubusercontent.com/wiki/apache/dubbo-go/sources/dubbo-go.wiki/notice-of-committing-codes.md.txt) · 提交 `ba45a827cde0` · [返回目录](https://github.com/apache/dubbo-go/wiki/Archive)

## 1. Branch
 
  >- The name of branches `SHOULD` be in the format of `feature/xxx`.
  >- You `SHOULD` checkout a new branch after a feature branch already being merged into upstream, `DO NOT` commit in the old branch.

## 2. Pull Request

### 2.1. Title Format

The pr head format is `<head> <subject>`. The title should be simpler to show your intent.

The title format of the pull request `MUST` follow the following rules:

  >- Start with `Doc:` for adding/formatting/improving docs.
  >- Start with `Mod:` for formatting codes or adding comment.
  >- Start with `Fix:` for fixing bug, and its ending should be ` #issue-id` if being relevant to some issue.
  >- Start with `Imp:` for improving performance.
  >- Start with `Ftr:` for adding a new feature.
  >- Start with `Add:` for adding struct function/member.
  >- Start with `Rft:` for refactoring codes.
  >- Start with `Tst:` for adding tests.
  >- Start with `Dep:` for adding depending libs.
  >- Start with `Rem:` for removing feature/struct/function/member/files.

## 3. Go programming rules

- 1 do not use a struct's outside its functions [#issue-101](https://github.com/apache/dubbo-go/issues/101);
- 2 do not use a Mutex/RWMutex:Lock() before invoke Mutex/RWMutex:Unlock() [#issue-101](https://github.com/apache/dubbo-go/issues/101);
