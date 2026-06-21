#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarCarmodelBatchqueryModel(AlipayModel):
    brand_id: Optional[str] = None
    company_id: Optional[str] = None
    query_type: Optional[str] = None
    serie_id: Optional[str] = None
