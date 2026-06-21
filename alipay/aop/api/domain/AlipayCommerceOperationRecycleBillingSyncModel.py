#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleFundsInfo import RecycleFundsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationRecycleBillingSyncModel(AlipayModel):
    funds_details: Optional[List[RecycleFundsInfo]] = None
    order_source: Optional[str] = None
    out_biz_recycle_id: Optional[str] = None
