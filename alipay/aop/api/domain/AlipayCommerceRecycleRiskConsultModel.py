#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleRiskConsultModel(AlipayModel):
    address: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    service_category_code: Optional[str] = None
    user_id: Optional[str] = None
