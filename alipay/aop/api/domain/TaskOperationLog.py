#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskOperationLog(AlipayModel):
    gmt_opration: Optional[str] = None
    operation_desc: Optional[str] = None
    operation_memo: Optional[str] = None
    operation_type: Optional[str] = None
    operator_id: Optional[str] = None
    operator_nick: Optional[str] = None
