#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherRefundDetailInfo import VoucherRefundDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityOrdervoucherRefundModel(AlipayModel):
    activity_id: Optional[str] = None
    biz_dt: Optional[str] = None
    merchant_access_mode: Optional[str] = None
    out_biz_no: Optional[str] = None
    total_fee: Optional[str] = None
    voucher_code: Optional[str] = None
    voucher_refund_detail_info: Optional[VoucherRefundDetailInfo] = None
