#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LsItemCustomAttrItem import LsItemCustomAttrItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LsItemCustomAttr(AlipayModel):
    attrs: Optional[List[LsItemCustomAttrItem]] = None
    group_name: Optional[str] = None
