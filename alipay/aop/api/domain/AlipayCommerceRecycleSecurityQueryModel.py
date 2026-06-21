#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleSecurityQueryModel(AlipayModel):
    apdidtoken: Optional[str] = None
    biz_scene: Optional[str] = None
    cert_no: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    start_time: Optional[str] = None
    user_id: Optional[str] = None
