#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CounterpartyInfo(AlipayModel):
    counter_amount_range: Optional[str] = None
    counter_count_range: Optional[str] = None
    counter_org_name: Optional[str] = None
    counter_reg_no: Optional[str] = None
    counter_uscc: Optional[str] = None
    transfer_direction: Optional[str] = None
