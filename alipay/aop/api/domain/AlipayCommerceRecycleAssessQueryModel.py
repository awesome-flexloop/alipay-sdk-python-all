#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecycleAddressInfo import RecycleAddressInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleAssessQueryModel(AlipayModel):
    address_info: Optional[RecycleAddressInfo] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
    recycle_approach: Optional[str] = None
    relation_id_list: Optional[str] = None
    user_id: Optional[str] = None
