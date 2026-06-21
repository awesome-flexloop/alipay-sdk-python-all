#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoContentBizVO(AlipayModel):
    content: Optional[str] = None
    meta_id: Optional[str] = None
    type: Optional[str] = None
