#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceKidsMsgSceneSendModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_data: Optional[str] = None
    biz_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    template_code: Optional[str] = None
    template_code_version: Optional[str] = None
