#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreateMaterialsInfo(AlipayModel):
    desk_no: Optional[str] = None
    num: Optional[str] = None
    production_ext_info: Optional[str] = None
    qr_code_url: Optional[str] = None
