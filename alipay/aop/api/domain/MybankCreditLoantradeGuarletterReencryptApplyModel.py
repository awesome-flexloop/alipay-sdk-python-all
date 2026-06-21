#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeGuarletterReencryptApplyModel(AlipayModel):
    apply_user_public_key: Optional[str] = None
    guar_letter_order_no: Optional[str] = None
    request_id: Optional[str] = None
    scheme_ar_no: Optional[str] = None
