#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MerchantActivityVoucherInfo import MerchantActivityVoucherInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantOnlineActivityOpenModel(AlipayModel):
    activity_id: Optional[str] = None
    camp_id: Optional[str] = None
    count_limit: Optional[str] = None
    count_limit_per_day: Optional[str] = None
    count_limit_per_user: Optional[str] = None
    count_limit_per_user_per_day: Optional[str] = None
    crowd: Optional[str] = None
    deduct_amount: Optional[str] = None
    external_unique_id: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    item_ids: Optional[str] = None
    memo: Optional[str] = None
    min_cost: Optional[str] = None
    obtain_manually: Optional[str] = None
    voucher_info: Optional[MerchantActivityVoucherInfo] = None
