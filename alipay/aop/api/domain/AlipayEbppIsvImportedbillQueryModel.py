#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIsvImportedbillQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    charge_inst: Optional[str] = None
    end_date: Optional[str] = None
    org_code: Optional[str] = None
    start_date: Optional[str] = None
    sub_biz_type: Optional[str] = None
