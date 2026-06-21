#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniRefundGoodsInfoDTO import MiniRefundGoodsInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderRefundModel(AlipayModel):
    installment_order_id: Optional[str] = None
    item_infos: Optional[List[MiniRefundGoodsInfoDTO]] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    out_refund_id: Optional[str] = None
    refund: Optional[str] = None
    refund_reason: Optional[str] = None
    user_id: Optional[str] = None
