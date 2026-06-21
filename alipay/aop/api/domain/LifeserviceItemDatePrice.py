#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LifeserviceItemDatePrice(AlipayModel):
    end_date: Optional[str] = None
    end_time: Optional[str] = None
    end_time_type: Optional[str] = None
    original_price: Optional[str] = None
    sale_price: Optional[str] = None
    start_date: Optional[str] = None
    start_time: Optional[str] = None
