#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemPromoInfo import ItemPromoInfo
from alipay.aop.api.domain.QuotaInfoDTO import QuotaInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherConsultInfo(AlipayModel):
    active_time: Optional[str] = None
    asset_type: Optional[str] = None
    assets_code: Optional[str] = None
    ceiling_amount: Optional[str] = None
    expired_time: Optional[str] = None
    item_promo_info: Optional[ItemPromoInfo] = None
    optimal: Optional[str] = None
    promo_amount: Optional[str] = None
    promo_text: Optional[str] = None
    promo_type: Optional[str] = None
    quota_info_list: Optional[List[QuotaInfoDTO]] = None
    reduction_amount: Optional[str] = None
    reduction_ratio: Optional[str] = None
    specified_amount: Optional[str] = None
    threshold_amount: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_type: Optional[str] = None
