#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EbikeChargeQrcodeParam(AlipayModel):
    biz_no: Optional[str] = None
    ch_info: Optional[str] = None
    describe: Optional[str] = None
    ext_param: Optional[str] = None
    query_param: Optional[str] = None
    size: Optional[str] = None
    url_param: Optional[str] = None
