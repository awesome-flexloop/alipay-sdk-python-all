#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiStepTransferParticipant import MultiStepTransferParticipant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultiStepTransOrderDetailResponse(AlipayModel):
    amount: Optional[str] = None
    gmt_pay: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    order_seq: Optional[str] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_info: Optional[MultiStepTransferParticipant] = None
    payer_info: Optional[MultiStepTransferParticipant] = None
    remark: Optional[str] = None
    request_user_id: Optional[str] = None
    status: Optional[str] = None
