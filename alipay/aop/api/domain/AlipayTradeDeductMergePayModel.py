#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgreementParams import AgreementParams
from alipay.aop.api.domain.OrderDetail import OrderDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeDeductMergePayModel(AlipayModel):
    agreement_params: Optional[AgreementParams] = None
    auth_code: Optional[str] = None
    order_details: Optional[List[OrderDetail]] = None
    out_merge_no: Optional[str] = None
    scene: Optional[str] = None
    time_expire: Optional[str] = None
    timeout_express: Optional[str] = None
