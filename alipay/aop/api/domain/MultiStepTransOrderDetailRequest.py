#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiStepTransferParticipant import MultiStepTransferParticipant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultiStepTransOrderDetailRequest(AlipayModel):
    business_params: Optional[str] = None
    order_seq: Optional[str] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    passback_params: Optional[str] = None
    payee_info: Optional[MultiStepTransferParticipant] = None
    payer_info: Optional[MultiStepTransferParticipant] = None
    remark: Optional[str] = None
    trans_amount: Optional[str] = None
