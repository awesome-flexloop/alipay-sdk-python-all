#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeBuyerCreditApplyModel(AlipayModel):
    buyer_credit_source: Optional[str] = None
    buyer_user_id: Optional[str] = None
    credit_period: Optional[str] = None
    credit_scene: Optional[str] = None
    grant_credit_quota: Optional[str] = None
    merchant_credit_source: Optional[str] = None
    merchant_user_id: Optional[str] = None
    operation_type: Optional[str] = None
    out_request_no: Optional[str] = None
    previous_credit_quota: Optional[str] = None
