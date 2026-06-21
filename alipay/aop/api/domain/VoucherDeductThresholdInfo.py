#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherExpressInfo import VoucherExpressInfo
from alipay.aop.api.domain.VoucherGoodsQuantitySpecificationInfo import VoucherGoodsQuantitySpecificationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherDeductThresholdInfo(AlipayModel):
    customer_define_voucher_threshold_desc: Optional[str] = None
    voucher_express_info: Optional[VoucherExpressInfo] = None
    voucher_goods_quantity_specification_info: Optional[VoucherGoodsQuantitySpecificationInfo] = None
