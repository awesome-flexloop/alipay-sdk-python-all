#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditGuaranteeTradedrivePayModel(AlipayModel):
    biz_date: Optional[str] = None
    order_encash_amt: Optional[str] = None
    order_encash_ccy: Optional[str] = None
    out_biz_no: Optional[str] = None
    seller_login_id: Optional[str] = None
    site: Optional[str] = None
