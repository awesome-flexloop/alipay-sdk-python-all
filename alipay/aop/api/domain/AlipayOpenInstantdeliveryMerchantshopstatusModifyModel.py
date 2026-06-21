#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantShopInfo import MerchantShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenInstantdeliveryMerchantshopstatusModifyModel(AlipayModel):
    merchant_shop_infos: Optional[List[MerchantShopInfo]] = None
    out_biz_no: Optional[str] = None
