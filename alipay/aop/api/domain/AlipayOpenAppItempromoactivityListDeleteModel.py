#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromoActivityItemRequest import PromoActivityItemRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppItempromoactivityListDeleteModel(AlipayModel):
    item_list: Optional[List[PromoActivityItemRequest]] = None
    promotion_type: Optional[str] = None
