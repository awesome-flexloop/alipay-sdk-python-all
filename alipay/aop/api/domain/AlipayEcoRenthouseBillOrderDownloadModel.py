#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoRenthouseBillOrderDownloadModel(AlipayModel):
    bill_date: Optional[str] = None
    merchant_no: Optional[str] = None
