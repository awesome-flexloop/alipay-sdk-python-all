#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BkPosGoodsInfo import BkPosGoodsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeOrderCreateModel(AlipayModel):
    currency_code: Optional[str] = None
    ev_code: Optional[str] = None
    goods_info: Optional[List[BkPosGoodsInfo]] = None
    out_trade_no: Optional[str] = None
    partner_id: Optional[str] = None
    pay_date: Optional[str] = None
    pay_type: Optional[str] = None
    pd_code: Optional[str] = None
    recon_related_no: Optional[str] = None
    remark: Optional[str] = None
    seller_id: Optional[str] = None
    total_amount: Optional[str] = None
