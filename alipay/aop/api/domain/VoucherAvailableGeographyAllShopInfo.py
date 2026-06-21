#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableGeographyAllShopInfo(AlipayModel):
    available_brand_id: Optional[str] = None
    exclude_shop_ids: Optional[str] = None
    merchant_ids: Optional[str] = None
