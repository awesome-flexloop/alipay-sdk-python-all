#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceOpeneventAppdataBatchqueryModel(AlipayModel):
    biz_code: Optional[str] = None
    date: Optional[str] = None
    date_type: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    panel_type: Optional[str] = None
