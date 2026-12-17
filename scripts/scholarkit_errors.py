# -*- coding: utf-8 -*-
"""ScholarKit 脚本共用的异常类型。

本模块不访问数据库或网络。所有脚本在捕获到输入、解码或超时错误后，
用 ScholarKitError 重新抛出，避免把底层异常直接暴露给调用方。
"""


class ScholarKitError(Exception):
    """脚本层统一异常。

    @param message 可直接展示给调用方的错误说明
    @param cause 被包装的原始异常；没有时为 None
    @return 不返回
    @raises 不主动抛出；构造失败时沿用 Exception 的行为
    """

    def __init__(self, message, cause=None):
        self.cause = cause
        if cause is None:
            super().__init__(message)
        else:
            super().__init__("{0}；原因：{1}".format(message, cause))
