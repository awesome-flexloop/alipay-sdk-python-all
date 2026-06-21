#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentAgreementInfoDTO(AlipayModel):
    agreement_no: Optional[str] = None
    deduct_agreement_no: Optional[str] = None
    personal_product_code: Optional[str] = None
    rent_user_id: Optional[str] = None
    rent_user_open_id: Optional[str] = None
    status: Optional[str] = None
