#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IsvMerchantSalesDetailRequest import IsvMerchantSalesDetailRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpIsvSalesSyncModel(AlipayModel):
    merchant_sales_detail: Optional[List[IsvMerchantSalesDetailRequest]] = None
