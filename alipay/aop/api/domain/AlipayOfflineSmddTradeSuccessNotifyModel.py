#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CodeExtBean import CodeExtBean
from alipay.aop.api.domain.PayInfoBean import PayInfoBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineSmddTradeSuccessNotifyModel(AlipayModel):
    buyer_id: Optional[str] = None
    code_ext: Optional[CodeExtBean] = None
    order_id: Optional[str] = None
    pay_info: Optional[PayInfoBean] = None
    shop_id: Optional[str] = None
