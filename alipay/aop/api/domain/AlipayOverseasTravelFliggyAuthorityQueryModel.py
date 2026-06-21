#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelFliggyAuthorityQueryModel(AlipayModel):
    global_shop_id: Optional[str] = None
    operator_id: Optional[str] = None
    operator_type: Optional[str] = None
    owner_id: Optional[str] = None
    store_id: Optional[str] = None
