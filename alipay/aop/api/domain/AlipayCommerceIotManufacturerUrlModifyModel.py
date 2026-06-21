#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TagUrlModifyInfo import TagUrlModifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotManufacturerUrlModifyModel(AlipayModel):
    items: Optional[List[TagUrlModifyInfo]] = None
    out_biz_no: Optional[str] = None
