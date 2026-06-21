#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SpuAttributeInfoVO import SpuAttributeInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpuInfoVO(AlipayModel):
    bind_attrs: Optional[List[SpuAttributeInfoVO]] = None
    category_id: Optional[str] = None
    key_attrs: Optional[List[SpuAttributeInfoVO]] = None
    pic_urls: Optional[str] = None
    spu_id: Optional[str] = None
    spu_name: Optional[str] = None
    status: Optional[str] = None
