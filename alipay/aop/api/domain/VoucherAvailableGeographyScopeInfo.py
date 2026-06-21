#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherAvailableGeographyCityInfo import VoucherAvailableGeographyCityInfo
from alipay.aop.api.domain.VoucherAvailableGeographyShopInfo import VoucherAvailableGeographyShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableGeographyScopeInfo(AlipayModel):
    available_geography_city_info: Optional[VoucherAvailableGeographyCityInfo] = None
    available_geography_scope_type: Optional[str] = None
    available_geography_shop_info: Optional[VoucherAvailableGeographyShopInfo] = None
