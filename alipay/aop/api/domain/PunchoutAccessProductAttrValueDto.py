#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PunchoutAccessProductAttrValueDto(AlipayModel):
    attr_desc: Optional[str] = None
    attr_en_name: Optional[str] = None
    attr_en_value_name_list: Optional[str] = None
    attr_name: Optional[str] = None
    attr_value_name_list: Optional[str] = None
    is_key: Optional[str] = None
