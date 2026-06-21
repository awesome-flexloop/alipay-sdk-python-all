#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasSecondmerchantMaintainQuerystatusModel(AlipayModel):
    payment_method: Optional[str] = None
    secondary_merchant_id: Optional[str] = None
    store_id: Optional[str] = None
