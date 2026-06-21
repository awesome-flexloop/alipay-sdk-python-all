#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanCrowdQueryModel(AlipayModel):
    crowd_code: Optional[str] = None
    external_crowd_code: Optional[str] = None
