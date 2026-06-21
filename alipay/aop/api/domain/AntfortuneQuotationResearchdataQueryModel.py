#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneQuotationResearchdataQueryModel(AlipayModel):
    end_date: Optional[str] = None
    ext: Optional[str] = None
    fields: Optional[str] = None
    opt: Optional[str] = None
    request_id: Optional[str] = None
    start_date: Optional[str] = None
    symbols: Optional[str] = None
    table: Optional[str] = None
    target_system: Optional[str] = None
