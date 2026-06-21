#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundCouponQrcodeMerchantBatchcreateModel(AlipayModel):
    biz_product: Optional[str] = None
    code_count: Optional[str] = None
    code_group_count: Optional[str] = None
    out_biz_no: Optional[str] = None
