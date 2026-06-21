#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoBasicBizinfoQueryModel(AlipayModel):
    biz_inst: Optional[str] = None
    biz_type: Optional[str] = None
    data_code: Optional[str] = None
    ext_info: Optional[str] = None
    request_context: Optional[str] = None
