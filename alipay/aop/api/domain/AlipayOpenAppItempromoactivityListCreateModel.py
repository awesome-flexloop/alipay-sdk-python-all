#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromoActivityItemAttrRequest import PromoActivityItemAttrRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppItempromoactivityListCreateModel(AlipayModel):
    item_attr_list: Optional[List[PromoActivityItemAttrRequest]] = None
    promotion_type: Optional[str] = None
