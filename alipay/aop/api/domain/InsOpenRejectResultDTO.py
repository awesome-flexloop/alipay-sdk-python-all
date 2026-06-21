#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOpenRejectResultDTO(AlipayModel):
    product_code: Optional[str] = None
    product_name: Optional[str] = None
    reject_reason_code: Optional[str] = None
    reject_reason_msg: Optional[str] = None
