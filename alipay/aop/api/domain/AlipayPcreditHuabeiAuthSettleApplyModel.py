#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExtraParams import ExtraParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiAuthSettleApplyModel(AlipayModel):
    action_type: Optional[str] = None
    agreement_no: Optional[str] = None
    alipay_user_id: Optional[str] = None
    extend_params: Optional[ExtraParams] = None
    need_terminated: Optional[str] = None
    open_id: Optional[str] = None
    out_request_no: Optional[str] = None
    pay_amount: Optional[str] = None
    seller_id: Optional[str] = None
