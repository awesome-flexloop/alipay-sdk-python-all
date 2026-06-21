#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiAuthOrderUnfreezeModel(AlipayModel):
    agreement_no: Optional[str] = None
    alipay_user_id: Optional[str] = None
    need_terminated: Optional[str] = None
    open_id: Optional[str] = None
    order_title: Optional[str] = None
    out_request_no: Optional[str] = None
    seller_id: Optional[str] = None
    unfreeze_amount: Optional[str] = None
