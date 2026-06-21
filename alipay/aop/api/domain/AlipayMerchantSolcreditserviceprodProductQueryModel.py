#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantSolcreditserviceprodProductQueryModel(AlipayModel):
    out_product_no: Optional[str] = None
    product_no: Optional[str] = None
    smid: Optional[str] = None
