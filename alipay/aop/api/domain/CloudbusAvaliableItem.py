#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudbusAvaliableItem(AlipayModel):
    city_code: Optional[str] = None
    end_date: Optional[str] = None
    max_size: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
    used_size: Optional[str] = None
