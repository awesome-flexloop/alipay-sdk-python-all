#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RepaymentBusinessParams import RepaymentBusinessParams
from alipay.aop.api.domain.RepaymentParticipant import RepaymentParticipant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundFlexiblestaffingRepaymentTransferModel(AlipayModel):
    biz_scene: Optional[str] = None
    business_params: Optional[RepaymentBusinessParams] = None
    loan_agreement_no: Optional[str] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_info: Optional[RepaymentParticipant] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
    trans_amount: Optional[str] = None
