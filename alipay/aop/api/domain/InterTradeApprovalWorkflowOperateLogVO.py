#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InterTradeApprovalWorkflowOperateLogVO(AlipayModel):
    biz_type: Optional[str] = None
    operate_memo: Optional[str] = None
    operate_type_name: Optional[str] = None
    operator: Optional[str] = None
    operator_time: Optional[str] = None
