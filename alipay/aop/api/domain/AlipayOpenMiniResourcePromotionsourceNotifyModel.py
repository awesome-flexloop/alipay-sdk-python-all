#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniResourcePromotionsourceNotifyModel(AlipayModel):
    author_id: Optional[str] = None
    params: Optional[str] = None
    promotion_id: Optional[str] = None
    promotion_name: Optional[str] = None
    source: Optional[str] = None
