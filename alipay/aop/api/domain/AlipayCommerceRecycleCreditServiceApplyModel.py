#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleCreditServiceApplyModel(AlipayModel):
    binding_alipay_logon_id: Optional[str] = None
    rules: Optional[str] = None
    scene: Optional[str] = None
    service_category: Optional[str] = None
    submerchant: Optional[str] = None
