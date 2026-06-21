#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentDeductInfoDTO(AlipayModel):
    agreement_no: Optional[str] = None
    service_name: Optional[str] = None
    sign_scene: Optional[str] = None
