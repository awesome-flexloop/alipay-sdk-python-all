#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MerchantLimit import MerchantLimit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundEnterprisepayTraderuleSetModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    member_id: Optional[str] = None
    merchant_limit: Optional[MerchantLimit] = None
    operation_type: Optional[str] = None
    product_code: Optional[str] = None
