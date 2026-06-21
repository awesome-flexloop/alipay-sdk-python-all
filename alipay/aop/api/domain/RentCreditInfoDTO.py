#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCreditInfoDTO(AlipayModel):
    category_id: Optional[str] = None
    zm_service_id: Optional[str] = None
