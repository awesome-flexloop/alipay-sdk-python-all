#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CodeExtBean import CodeExtBean
from alipay.aop.api.domain.RefundInfoBean import RefundInfoBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineSmddOrderRefundModel(AlipayModel):
    buyer_id: Optional[str] = None
    code_ext: Optional[CodeExtBean] = None
    order_id: Optional[str] = None
    refund_info: Optional[RefundInfoBean] = None
    shop_id: Optional[str] = None
