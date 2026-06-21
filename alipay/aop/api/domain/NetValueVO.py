#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NetValueVO(AlipayModel):
    net_value: Optional[str] = None
    net_value_date: Optional[str] = None
    profit_seven_days: Optional[str] = None
    profit_ten_thousand: Optional[str] = None
