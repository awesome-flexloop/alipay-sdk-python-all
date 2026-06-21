#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiDiscountBillQueryModel(AlipayModel):
    end_time: Optional[str] = None
    solution_id: Optional[str] = None
    start_time: Optional[str] = None
