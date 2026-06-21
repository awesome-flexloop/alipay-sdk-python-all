#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VirtualItemOrderExtInfo import VirtualItemOrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationTimescardOrderCreateModel(AlipayModel):
    extend_info: Optional[VirtualItemOrderExtInfo] = None
    isv_partner_id: Optional[str] = None
    item_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    scene_code: Optional[str] = None
    user_id: Optional[str] = None
