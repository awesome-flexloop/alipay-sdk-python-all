#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoucherAvailableGeographyAllShopResultInfo import VoucherAvailableGeographyAllShopResultInfo
from alipay.aop.api.domain.VoucherFailShopInfo import VoucherFailShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableGeographyShopResultInfo(AlipayModel):
    available_geography_all_shop_result_info: Optional[VoucherAvailableGeographyAllShopResultInfo] = None
    fail_available_real_shop_infos: Optional[List[VoucherFailShopInfo]] = None
    fail_available_shop_infos: Optional[List[VoucherFailShopInfo]] = None
    success_available_real_shop_ids: Optional[str] = None
    success_available_shop_ids: Optional[str] = None
