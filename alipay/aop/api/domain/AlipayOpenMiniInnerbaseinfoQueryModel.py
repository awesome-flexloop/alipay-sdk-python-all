#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerbaseinfoQueryModel(AlipayModel):
    app_sub_type: Optional[str] = None
    inst_code: Optional[str] = None
    mini_app_id: Optional[str] = None
    mini_app_name: Optional[str] = None
