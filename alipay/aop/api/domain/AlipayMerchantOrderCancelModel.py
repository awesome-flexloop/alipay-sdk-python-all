#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderCancelModel(AlipayModel):
    biz_scene: Optional[str] = None
    buyer: Optional[UserIdentity] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
