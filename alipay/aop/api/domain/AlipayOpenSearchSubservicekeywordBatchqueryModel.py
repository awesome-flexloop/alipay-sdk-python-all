#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSearchSubservicekeywordBatchqueryModel(AlipayModel):
    page_number: Optional[str] = None
    page_size: Optional[str] = None
    status: Optional[str] = None
    target_appid: Optional[str] = None
