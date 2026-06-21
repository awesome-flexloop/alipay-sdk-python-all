#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantPriceRelInfo import MerchantPriceRelInfo
from alipay.aop.api.domain.SettleInMerchantLicense import SettleInMerchantLicense
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardOpenCreateModel(AlipayModel):
    card_types: Optional[str] = None
    merchant_name: Optional[str] = None
    need_auth: Optional[str] = None
    pid: Optional[str] = None
    price_infos: Optional[List[MerchantPriceRelInfo]] = None
    settle_in_merchant_license: Optional[SettleInMerchantLicense] = None
