#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromoActivityAttrRequest import PromoActivityAttrRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoActivityItemAttrRequest(AlipayModel):
    activity_attr_list: Optional[List[PromoActivityAttrRequest]] = None
    item_id: Optional[str] = None
    out_item_id: Optional[str] = None
