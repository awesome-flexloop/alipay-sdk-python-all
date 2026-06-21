#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtHrhealthEapAuthorityBatchqueryModel(AlipayModel):
    biz_emp_id: Optional[str] = None
    biz_id: Optional[str] = None
    data_key: Optional[str] = None
    source: Optional[str] = None
