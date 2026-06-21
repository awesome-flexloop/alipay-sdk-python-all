#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiAuthOrderFreezeModel(AlipayModel):
    agreement_no: Optional[str] = None
    alipay_user_id: Optional[str] = None
    freeze_amount: Optional[str] = None
    order_title: Optional[str] = None
    out_request_no: Optional[str] = None
    seller_id: Optional[str] = None
