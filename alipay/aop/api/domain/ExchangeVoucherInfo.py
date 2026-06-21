#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherDeductThresholdInfo import VoucherDeductThresholdInfo
from alipay.aop.api.domain.VoucherExchangeGoodsInfo import VoucherExchangeGoodsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExchangeVoucherInfo(AlipayModel):
    amount: Optional[str] = None
    biz_type: Optional[str] = None
    exchange_goods_info: Optional[VoucherExchangeGoodsInfo] = None
    floor_amount: Optional[str] = None
    voucher_deduct_threshold_info: Optional[VoucherDeductThresholdInfo] = None
