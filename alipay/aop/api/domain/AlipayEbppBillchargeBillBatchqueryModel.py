#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BillKeyInfo import BillKeyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppBillchargeBillBatchqueryModel(AlipayModel):
    billkey_list: Optional[List[BillKeyInfo]] = None
    open_id: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
