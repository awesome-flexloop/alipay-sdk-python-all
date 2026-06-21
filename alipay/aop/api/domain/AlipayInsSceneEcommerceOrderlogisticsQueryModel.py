#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEcommerceOrderlogisticsQueryModel(AlipayModel):
    buyer_id: Optional[str] = None
    order_id: Optional[str] = None
    partner_org_id: Optional[str] = None
