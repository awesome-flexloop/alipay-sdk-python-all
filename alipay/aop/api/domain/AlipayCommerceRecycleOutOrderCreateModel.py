#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecycleAddressInfo import RecycleAddressInfo
from alipay.aop.api.domain.RecycleOutAssessInfo import RecycleOutAssessInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleOutOrderCreateModel(AlipayModel):
    address_info: Optional[RecycleAddressInfo] = None
    assess_info: Optional[RecycleOutAssessInfo] = None
    biz_scene: Optional[str] = None
    from_source: Optional[str] = None
    memo: Optional[str] = None
    open_id: Optional[str] = None
    order_channel: Optional[str] = None
    user_id: Optional[str] = None
