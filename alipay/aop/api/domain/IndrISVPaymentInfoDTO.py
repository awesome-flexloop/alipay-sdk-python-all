#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IndrISVImageDTO import IndrISVImageDTO
from alipay.aop.api.domain.IndrMoneyDTO import IndrMoneyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndrISVPaymentInfoDTO(AlipayModel):
    amount: Optional[IndrMoneyDTO] = None
    beneficiary_account_id: Optional[str] = None
    beneficiary_id: Optional[str] = None
    certificate_list: Optional[IndrISVImageDTO] = None
    post_script: Optional[str] = None
