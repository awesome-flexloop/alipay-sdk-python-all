#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubscriptionPackageDetailDTO(AlipayModel):
    package_amount: Optional[str] = None
    package_id: Optional[str] = None
    package_type: Optional[str] = None
    package_unit: Optional[str] = None
    package_value: Optional[str] = None
