#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandApprecommendAccountCreateModel(AlipayModel):
    acc_no: Optional[str] = None
    app_no: Optional[str] = None
