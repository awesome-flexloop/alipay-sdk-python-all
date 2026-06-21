#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QuotaControlMetric(AlipayModel):
    fee_item_code: Optional[str] = None
    fee_item_name: Optional[str] = None
    package_quota: Optional[str] = None
    unit_name: Optional[str] = None
