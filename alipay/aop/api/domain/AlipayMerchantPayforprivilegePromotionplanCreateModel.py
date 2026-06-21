#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PayForPrivilegePaidVoucherConfig import PayForPrivilegePaidVoucherConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantPayforprivilegePromotionplanCreateModel(AlipayModel):
    benefit: Optional[str] = None
    end_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    paid_voucher_list: Optional[List[PayForPrivilegePaidVoucherConfig]] = None
    principal: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
