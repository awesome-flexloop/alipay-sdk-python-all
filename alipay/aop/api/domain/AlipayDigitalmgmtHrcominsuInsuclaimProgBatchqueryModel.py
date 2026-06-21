#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtHrcominsuInsuclaimProgBatchqueryModel(AlipayModel):
    current_page: Optional[str] = None
    data_key: Optional[str] = None
    is_submit: Optional[str] = None
    page_size: Optional[str] = None
