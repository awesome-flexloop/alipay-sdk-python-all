#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentCreditExtInfoDTO import RentCreditExtInfoDTO
from alipay.aop.api.domain.RentDoSignInfoDTO import RentDoSignInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderSignModel(AlipayModel):
    credit_ext_info: Optional[RentCreditExtInfoDTO] = None
    need_face_validate_flag: Optional[str] = None
    order_id: Optional[str] = None
    rent_sign_info: Optional[RentDoSignInfoDTO] = None
