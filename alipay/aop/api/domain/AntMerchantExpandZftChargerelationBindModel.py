#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandZftChargerelationBindModel(AlipayModel):
    license_auth_letter_image: Optional[str] = None
    smid: Optional[str] = None
    target_smid: Optional[str] = None
