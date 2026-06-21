#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherAvailableGeographyAllShopInfo import VoucherAvailableGeographyAllShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableGeographyShopInfo(AlipayModel):
    available_geography_all_shop: Optional[VoucherAvailableGeographyAllShopInfo] = None
    available_real_shop_ids: Optional[str] = None
    available_shop_ids: Optional[str] = None
