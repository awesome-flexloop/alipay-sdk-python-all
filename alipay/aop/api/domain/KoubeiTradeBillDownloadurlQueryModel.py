#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeBillDownloadurlQueryModel(AlipayModel):
    bill_date: Optional[str] = None
    bill_type: Optional[str] = None
    date_type: Optional[str] = None
    file_type: Optional[str] = None
