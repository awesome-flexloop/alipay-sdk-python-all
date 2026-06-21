#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryBizinfoApplyModel(AlipayModel):
    ability_code: Optional[str] = None
    bill_key: Optional[str] = None
    biz_inst: Optional[str] = None
    biz_type: Optional[str] = None
    out_apply_no: Optional[str] = None
    request_context: Optional[str] = None
