#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationBrandsolutionMerchantactivityRecoverModel(AlipayModel):
    activity_id: Optional[str] = None
    merchant_ids: Optional[str] = None
