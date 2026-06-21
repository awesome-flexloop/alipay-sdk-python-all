#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoucherFailShopInfo import VoucherFailShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableGeographyAllShopResultInfo(AlipayModel):
    fail_exclude_shop_infos: Optional[List[VoucherFailShopInfo]] = None
    success_exclude_shop_ids: Optional[str] = None
