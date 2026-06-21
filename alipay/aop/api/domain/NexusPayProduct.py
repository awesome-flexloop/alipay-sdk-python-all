#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NexusSimplePrice import NexusSimplePrice
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NexusPayProduct(AlipayModel):
    active: Optional[str] = None
    default_price: Optional[NexusSimplePrice] = None
    default_price_id: Optional[str] = None
    description: Optional[str] = None
    gmt_create: Optional[str] = None
    id: Optional[str] = None
    metadata: Optional[str] = None
    name: Optional[str] = None
