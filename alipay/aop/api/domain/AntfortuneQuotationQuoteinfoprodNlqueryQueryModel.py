#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneQuotationQuoteinfoprodNlqueryQueryModel(AlipayModel):
    app_token: Optional[str] = None
    file_path: Optional[str] = None
    param: Optional[str] = None
    query: Optional[str] = None
    task_type: Optional[str] = None
