#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMisetorderOrdernoBatchqueryModel(AlipayModel):
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    query_date: Optional[str] = None
    store_code: Optional[str] = None
