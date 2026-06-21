#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BizExtInfo import BizExtInfo
from alipay.aop.api.domain.BizOrderInfo import BizOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppChannelConsultModel(AlipayModel):
    amount: Optional[str] = None
    biz_identity: Optional[str] = None
    biz_order_list: Optional[List[BizOrderInfo]] = None
    biz_scene: Optional[str] = None
    ext_params: Optional[BizExtInfo] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
