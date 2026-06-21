#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NexusPayProduct import NexusPayProduct
from alipay.aop.api.domain.Recurring import Recurring
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NexusPayPrice(AlipayModel):
    active: Optional[str] = None
    gmt_create: Optional[str] = None
    id: Optional[str] = None
    metadata: Optional[str] = None
    product: Optional[NexusPayProduct] = None
    product_id: Optional[str] = None
    recurring: Optional[Recurring] = None
    type: Optional[str] = None
    unit_amount: Optional[str] = None
