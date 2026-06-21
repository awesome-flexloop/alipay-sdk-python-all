#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantNdata(AlipayModel):
    data_content: Optional[str] = None
    device_id: Optional[str] = None
    smid: Optional[str] = None
