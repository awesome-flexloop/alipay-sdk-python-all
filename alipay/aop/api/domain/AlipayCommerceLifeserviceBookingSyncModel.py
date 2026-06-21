#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LifeServiceAttr import LifeServiceAttr
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceBookingSyncModel(AlipayModel):
    action: Optional[str] = None
    booking_attr: Optional[List[LifeServiceAttr]] = None
    booking_id: Optional[str] = None
    shop_id: Optional[str] = None
