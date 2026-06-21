#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryMerchantInfoDTO(AlipayModel):
    deduct_out: Optional[str] = None
    deduct_out_type: Optional[str] = None
    merchant_pid: Optional[str] = None
    mrchant_pid: Optional[str] = None
