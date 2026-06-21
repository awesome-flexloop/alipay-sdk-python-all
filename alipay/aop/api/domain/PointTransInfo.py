#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PointTransInfo(AlipayModel):
    op_time: Optional[str] = None
    point: Optional[str] = None
    remark: Optional[str] = None
    trans_no: Optional[str] = None
    trans_type: Optional[str] = None
