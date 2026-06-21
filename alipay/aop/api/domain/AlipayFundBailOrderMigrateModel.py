#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundBailOrderMigrateModel(AlipayModel):
    agreement_no: Optional[str] = None
    extra_param: Optional[str] = None
    out_request_no: Optional[str] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
