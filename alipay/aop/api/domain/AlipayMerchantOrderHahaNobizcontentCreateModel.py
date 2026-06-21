#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderHahaNobizcontentCreateModel(AlipayModel):
    delete: Optional[str] = None
    input: Optional[str] = None
