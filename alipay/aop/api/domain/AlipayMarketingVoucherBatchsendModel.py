#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenBatchVoucher import OpenBatchVoucher
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingVoucherBatchsendModel(AlipayModel):
    async: Optional[str] = None
    biz_from: Optional[str] = None
    memo: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    template_id: Optional[str] = None
    to_claim: Optional[str] = None
    user_id: Optional[str] = None
    vouchers: Optional[List[OpenBatchVoucher]] = None
