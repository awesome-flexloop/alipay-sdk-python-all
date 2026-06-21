#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AxfEnumValueItem import AxfEnumValueItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AxfItemAttrTemplate(AlipayModel):
    attr_desc: Optional[str] = None
    attr_key: Optional[str] = None
    attr_name: Optional[str] = None
    attr_type: Optional[str] = None
    category_code: Optional[str] = None
    enum_values: Optional[List[AxfEnumValueItem]] = None
    enumerable: Optional[str] = None
    input: Optional[str] = None
    multiple: Optional[str] = None
    required: Optional[str] = None
