#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BoxDetail import BoxDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandBoxDetail(AlipayModel):
    detail: Optional[BoxDetail] = None
    key: Optional[str] = None
