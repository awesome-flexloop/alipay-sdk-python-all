#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoActivityItemPageVO(AlipayModel):
    discount_id: Optional[str] = None
    is_online: Optional[str] = None
    item_id: Optional[str] = None
    out_item_id: Optional[str] = None
    title: Optional[str] = None
