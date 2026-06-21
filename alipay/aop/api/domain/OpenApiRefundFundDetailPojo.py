#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiRefundFundDetailPojo(AlipayModel):
    funds: Optional[str] = None
    trans_in: Optional[str] = None
    trans_in_type: Optional[str] = None
    type: Optional[str] = None
