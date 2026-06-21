#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepAePrepayWriteOffDetailDTO(AlipayModel):
    is_clearance: Optional[str] = None
    order_num: Optional[str] = None
    sub_order_num: Optional[str] = None
