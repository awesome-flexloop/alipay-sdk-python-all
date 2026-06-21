#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOpenVoucherBizDataDTO(AlipayModel):
    encrypt_phone: Optional[str] = None
    pet_inst_id: Optional[str] = None
