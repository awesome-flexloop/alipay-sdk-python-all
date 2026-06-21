#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MerchantActivityModifyVoucherInfo import MerchantActivityModifyVoucherInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingCampaignItemMerchantactivityModifyModel(AlipayModel):
    activity_id: Optional[str] = None
    external_callback_url: Optional[str] = None
    gmt_end: Optional[str] = None
    item_ids: Optional[str] = None
    memo: Optional[str] = None
    voucher_info: Optional[MerchantActivityModifyVoucherInfo] = None
