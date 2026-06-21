#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperationExtDataModel(AlipayModel):
    prize_amount: Optional[str] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
    promo_error_code: Optional[str] = None
