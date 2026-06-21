#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskOperateResult(AlipayModel):
    error_message: Optional[str] = None
    need_warning: Optional[str] = None
    task_operate_result: Optional[str] = None
