#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentServiceInfoDTO(AlipayModel):
    account_book_id: Optional[str] = None
    available_amount: Optional[str] = None
    service_no: Optional[str] = None
    status: Optional[str] = None
