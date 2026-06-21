#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppJfInstcodeQueryModel(AlipayModel):
    ad_code: Optional[str] = None
    biz_type: Optional[str] = None
    channel: Optional[str] = None
    service_code: Optional[str] = None
    sub_biz_type: Optional[str] = None
