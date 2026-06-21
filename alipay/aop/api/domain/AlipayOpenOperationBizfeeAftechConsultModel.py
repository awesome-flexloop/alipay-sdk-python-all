#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationBizfeeAftechConsultModel(AlipayModel):
    app_name: Optional[str] = None
    biz_no: Optional[str] = None
    customer: Optional[str] = None
    event_codes: Optional[str] = None
    gmt_charge: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    properties: Optional[str] = None
    tnt_inst_id: Optional[str] = None
