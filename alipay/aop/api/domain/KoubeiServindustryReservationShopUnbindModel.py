#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiServindustryReservationShopUnbindModel(AlipayModel):
    channel: Optional[str] = None
    industry: Optional[str] = None
    out_shop_id: Optional[str] = None
    request_id: Optional[str] = None
    shop_id: Optional[str] = None
