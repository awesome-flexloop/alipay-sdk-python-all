#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicareInfoVO(AlipayModel):
    mi_personal_amount: Optional[str] = None
    mi_personal_amt: Optional[str] = None
    mi_pool_amount: Optional[str] = None
    mi_pool_amt: Optional[str] = None
    mi_self_amount: Optional[str] = None
    mi_self_amt: Optional[str] = None
