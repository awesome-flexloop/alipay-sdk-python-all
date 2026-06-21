#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantBaseEnterOpenModel import MerchantBaseEnterOpenModel
from alipay.aop.api.domain.SubMerchantCommonEnterOpenModel import SubMerchantCommonEnterOpenModel
from alipay.aop.api.domain.SubMerchantEnterOpenModel import SubMerchantEnterOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceMerchantlistEnterApplyModel(AlipayModel):
    merchant_base: Optional[MerchantBaseEnterOpenModel] = None
    sub_merchant_common_info: Optional[SubMerchantCommonEnterOpenModel] = None
    sub_merchant_list: Optional[List[SubMerchantEnterOpenModel]] = None
