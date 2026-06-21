#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipayMerchantInfo import AlipayMerchantInfo
from alipay.aop.api.domain.DeviceRelationPair import DeviceRelationPair
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantBriefInfo(AlipayModel):
    merchant_list: Optional[List[AlipayMerchantInfo]] = None
    out_merchant_no: Optional[str] = None
    sn_bind_pair_list: Optional[List[DeviceRelationPair]] = None
