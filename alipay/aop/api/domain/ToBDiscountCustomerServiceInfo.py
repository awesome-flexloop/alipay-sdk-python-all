#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ToBDiscountCustomerServiceInfo(AlipayModel):
    customer_service_link: Optional[str] = None
    customer_service_mobile: Optional[str] = None
