#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceSearchDetailInfo(AlipayModel):
    city_code: Optional[str] = None
    out_data_id: Optional[str] = None
    score: Optional[str] = None
