#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcActivityInfo(AlipayModel):
    activity_id: Optional[str] = None
    end_date: Optional[str] = None
    promotion_describe: Optional[str] = None
    promotion_discount: Optional[str] = None
    promotion_duration: Optional[str] = None
    promotion_type: Optional[str] = None
    start_date: Optional[str] = None
