#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberCardOperator(AlipayModel):
    ext_op_id: Optional[str] = None
    op_id: Optional[str] = None
    op_type: Optional[str] = None
