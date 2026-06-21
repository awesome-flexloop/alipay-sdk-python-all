#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecommendLayeredItemResponse(AlipayModel):
    discount_phone_perform_level_tag: Optional[str] = None
    face: Optional[str] = None
    item_id: Optional[str] = None
    price: Optional[str] = None
