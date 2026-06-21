#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomsDeclareBuyerInfo import CustomsDeclareBuyerInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeCustomsDeclareModel(AlipayModel):
    amount: Optional[str] = None
    buyer_info: Optional[CustomsDeclareBuyerInfo] = None
    customs_place: Optional[str] = None
    declare_mode: Optional[str] = None
    deposit_trade_no: Optional[str] = None
    is_split: Optional[str] = None
    merchant_customs_code: Optional[str] = None
    merchant_customs_name: Optional[str] = None
    merchant_id: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    sub_out_biz_no: Optional[str] = None
    trade_no: Optional[str] = None
