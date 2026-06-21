#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EinvTrade(AlipayModel):
    bill_no: Optional[str] = None
    bill_time: Optional[str] = None
    city_name: Optional[str] = None
    detail_json: Optional[str] = None
    download_url: Optional[str] = None
    extend_map: Optional[str] = None
    merchant_name: Optional[str] = None
    out_json: Optional[str] = None
    payee_name: Optional[str] = None
    payment_amount: Optional[str] = None
    payment_time: Optional[str] = None
    souce: Optional[str] = None
    trade_type: Optional[str] = None
