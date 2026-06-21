#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayYebLqdDataResult(AlipayModel):
    predict_purchase_amt: Optional[str] = None
    predict_redeem_amt: Optional[str] = None
    target_date: Optional[str] = None
