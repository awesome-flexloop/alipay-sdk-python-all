#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExaminationPayInfo(AlipayModel):
    amount_discount: Optional[str] = None
    pay_time: Optional[str] = None
