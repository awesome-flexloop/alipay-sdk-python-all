#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountClearingcenterPayoffModifyModel(AlipayModel):
    is_high_priority: Optional[str] = None
    pay_off_no: Optional[str] = None
