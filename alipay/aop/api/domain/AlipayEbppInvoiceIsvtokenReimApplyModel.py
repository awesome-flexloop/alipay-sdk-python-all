#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceIsvtokenReimApplyModel(AlipayModel):
    isv_app_code: Optional[str] = None
