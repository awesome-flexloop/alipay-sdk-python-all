#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMultiAuditModifyModel(AlipayModel):
    memo: Optional[str] = None
    operate_result: Optional[str] = None
    operate_type: Optional[str] = None
    task_id: Optional[str] = None
