#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceWithholdTaskCreateModel(AlipayModel):
    agreement_no: Optional[str] = None
    deduct: Optional[str] = None
    end_time: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    uid: Optional[str] = None
