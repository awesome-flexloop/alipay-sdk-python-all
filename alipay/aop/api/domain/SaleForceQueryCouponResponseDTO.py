#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SaleForceQueryCouponResponseDTO(AlipayModel):
    approval_status: Optional[str] = None
    id: Optional[str] = None
    process_url: Optional[str] = None
