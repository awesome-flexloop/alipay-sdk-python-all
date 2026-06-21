#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IndrPoboManualOperationApplyRequestDTO import IndrPoboManualOperationApplyRequestDTO
from alipay.aop.api.domain.TuitionISVPoboBeneficiaryInfo import TuitionISVPoboBeneficiaryInfo
from alipay.aop.api.domain.TuitionISVPoboBuyerInfo import TuitionISVPoboBuyerInfo
from alipay.aop.api.domain.TuitionISVPoboPaymentInfo import TuitionISVPoboPaymentInfo
from alipay.aop.api.domain.TuitionISVPoboPaymentResult import TuitionISVPoboPaymentResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenPoboNotifyModel(AlipayModel):
    beneficiary_info: Optional[TuitionISVPoboBeneficiaryInfo] = None
    buyer_info: Optional[TuitionISVPoboBuyerInfo] = None
    manual_operation_apply: Optional[IndrPoboManualOperationApplyRequestDTO] = None
    order_id: Optional[str] = None
    payment_info: Optional[TuitionISVPoboPaymentInfo] = None
    payment_result: Optional[TuitionISVPoboPaymentResult] = None
