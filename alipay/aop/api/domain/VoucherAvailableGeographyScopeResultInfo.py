#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherAvailableGeographyShopResultInfo import VoucherAvailableGeographyShopResultInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableGeographyScopeResultInfo(AlipayModel):
    available_geography_shop_result_info: Optional[VoucherAvailableGeographyShopResultInfo] = None
