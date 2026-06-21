#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EbikeChargeQrcodeParam import EbikeChargeQrcodeParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIndustryQrcodeCreateModel(AlipayModel):
    detail_list: Optional[List[EbikeChargeQrcodeParam]] = None
    qr_code_type: Optional[str] = None
    use_short_url: Optional[str] = None
