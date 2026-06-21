#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SettleEntity import SettleEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeSettleReceivablesQueryModel(AlipayModel):
    biz_product: Optional[str] = None
    extend_params: Optional[str] = None
    merchant_info: Optional[SettleEntity] = None
    out_request_no: Optional[str] = None
    query_his_date: Optional[str] = None
    trade_no: Optional[str] = None
