#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerMtopsyncModifyModel(AlipayModel):
    alipay_app_id: Optional[str] = None
    app_origin: Optional[str] = None
    mtop_app_key: Optional[str] = None
    operation_type: Optional[str] = None
