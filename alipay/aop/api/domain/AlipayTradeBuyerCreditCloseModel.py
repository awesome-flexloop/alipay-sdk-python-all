#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeBuyerCreditCloseModel(AlipayModel):
    buyer_credit_source: Optional[str] = None
    buyer_user_id: Optional[str] = None
    credit_scene: Optional[str] = None
    merchant_credit_source: Optional[str] = None
    merchant_user_id: Optional[str] = None
    out_reuquest_no: Optional[str] = None
