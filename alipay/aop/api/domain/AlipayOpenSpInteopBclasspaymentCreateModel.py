#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BClassPaymentBankCardInfo import BClassPaymentBankCardInfo
from alipay.aop.api.domain.BClassPaymentContactInfo import BClassPaymentContactInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpInteopBclasspaymentCreateModel(AlipayModel):
    bank_card_info: Optional[BClassPaymentBankCardInfo] = None
    contact_info: Optional[BClassPaymentContactInfo] = None
    inteop_order_no: Optional[str] = None
    mcc_code: Optional[str] = None
    mini_app_id: Optional[str] = None
