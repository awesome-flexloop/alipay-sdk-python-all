#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StepUnit(AlipayModel):
    deal_date: Optional[str] = None
    memo: Optional[str] = None
    operate: Optional[str] = None
    user: Optional[str] = None
    work_no: Optional[str] = None
