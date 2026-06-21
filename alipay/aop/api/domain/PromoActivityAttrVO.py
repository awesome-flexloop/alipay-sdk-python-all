#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromoActivityAttrOptionVO import PromoActivityAttrOptionVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoActivityAttrVO(AlipayModel):
    attr_key: Optional[str] = None
    multi: Optional[str] = None
    name: Optional[str] = None
    options: Optional[List[PromoActivityAttrOptionVO]] = None
    required: Optional[str] = None
