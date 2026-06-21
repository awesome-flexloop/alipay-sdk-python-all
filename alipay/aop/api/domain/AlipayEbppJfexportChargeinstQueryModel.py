#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppJfexportChargeinstQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    extend_field: Optional[str] = None
    page: Optional[str] = None
    page_query: Optional[str] = None
    page_size: Optional[str] = None
    sub_biz_type: Optional[str] = None
