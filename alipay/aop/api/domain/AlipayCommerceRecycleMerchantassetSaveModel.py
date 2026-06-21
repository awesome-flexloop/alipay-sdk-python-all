#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleMerchantassetSaveModel(AlipayModel):
    fund_account: Optional[str] = None
    out_biz_no: Optional[str] = None
    seller_id_list: Optional[str] = None
    subsidy_ratio: Optional[str] = None
