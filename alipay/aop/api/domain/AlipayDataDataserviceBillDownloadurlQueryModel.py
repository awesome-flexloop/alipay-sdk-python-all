#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceBillDownloadurlQueryModel(AlipayModel):
    bill_date: Optional[str] = None
    bill_type: Optional[str] = None
    smid: Optional[str] = None
