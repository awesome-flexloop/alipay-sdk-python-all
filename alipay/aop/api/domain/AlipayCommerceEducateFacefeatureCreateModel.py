#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateFacefeatureCreateModel(AlipayModel):
    biz_code: Optional[str] = None
    inst_id: Optional[str] = None
    isv_name: Optional[str] = None
    unique_id: Optional[str] = None
