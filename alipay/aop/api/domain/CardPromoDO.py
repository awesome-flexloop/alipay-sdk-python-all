#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardPromoDO(AlipayModel):
    card_id: Optional[str] = None
    card_level: Optional[str] = None
    limit: Optional[str] = None
    promo_icon: Optional[str] = None
    promo_title: Optional[str] = None
    received: Optional[str] = None
    target_mark_count: Optional[str] = None
