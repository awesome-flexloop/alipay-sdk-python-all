#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHdfServicerightConfirmModel(AlipayModel):
    biz_identity: Optional[str] = None
    business_order_id: Optional[str] = None
    open_partner_user_id: Optional[str] = None
    order_id: Optional[str] = None
    service_type: Optional[str] = None
