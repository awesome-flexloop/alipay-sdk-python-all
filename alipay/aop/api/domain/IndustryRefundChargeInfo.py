#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundSubFee import RefundSubFee
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryRefundChargeInfo(AlipayModel):
    charge_type: Optional[str] = None
    refund_charge_fee: Optional[str] = None
    refund_sub_fee_detail_list: Optional[List[RefundSubFee]] = None
    switch_fee_rate: Optional[str] = None
