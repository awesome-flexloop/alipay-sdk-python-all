#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenBatchExpireVoucher import OpenBatchExpireVoucher
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingVoucherBatchExpireModel(AlipayModel):
    biz_from: Optional[str] = None
    extend_info: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    user_id: Optional[str] = None
    vouchers: Optional[List[OpenBatchExpireVoucher]] = None
