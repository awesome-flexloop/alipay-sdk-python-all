#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EduOrderExtendParams import EduOrderExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateOrderCreateModel(AlipayModel):
    body: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    extend_params: Optional[EduOrderExtendParams] = None
    out_trade_no: Optional[str] = None
    product_code: Optional[str] = None
    school_no: Optional[str] = None
    school_pid: Optional[str] = None
    subject: Optional[str] = None
    time_expire: Optional[str] = None
    timeout_express: Optional[str] = None
    total_amount: Optional[str] = None
