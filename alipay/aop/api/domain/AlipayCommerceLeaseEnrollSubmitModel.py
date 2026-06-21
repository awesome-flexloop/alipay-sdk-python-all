#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LeaseSkuSubmitDTO import LeaseSkuSubmitDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLeaseEnrollSubmitModel(AlipayModel):
    plan_id: Optional[str] = None
    sku_submit_list: Optional[List[LeaseSkuSubmitDTO]] = None
